"""
AutoAd Intelligence - KPI Queries
Data Source: AWS Athena
Database: autoad_intell
View: bmw_ads_latest
"""

# ==========================================================
# COMMON DATA PREPARATION
# ==========================================================

BASE = r"""
WITH normalized AS (
    SELECT
        ad_archive_id,
        page_name,
        ad_text,
        headline,

        COALESCE(
            NULLIF(TRIM(format), ''),
            'Unknown'
        ) AS format,

        ARRAY_DISTINCT(
            FILTER(
                TRANSFORM(
                    COALESCE(
                        platforms,
                        CAST(ARRAY[] AS ARRAY(VARCHAR))
                    ),
                    p -> LOWER(TRIM(p))
                ),
                p -> p IS NOT NULL AND p <> ''
            )
        ) AS platforms,

        is_active,
        days_active,
        started_at,
        last_shown_at,
        scraped_at,
        landing_url,

        COALESCE(
            NULLIF(TRIM(cta_text), ''),
            'Unknown'
        ) AS cta,

        LOWER(
            CONCAT(
                COALESCE(ad_text, ''),
                ' ',
                COALESCE(headline, '')
            )
        ) AS copy,

        LOWER(
            COALESCE(
                SPLIT_PART(landing_url, '?', 1),
                ''
            )
        ) AS url_path,

        LOWER(
            TRIM(
                REGEXP_EXTRACT(
                    ad_text,
                    '(?i)anzeige\s*\|\s*([^|]+?)\s*\|\s*teil\s*\d+',
                    1
                )
            )
        ) AS campaign

    FROM autoad_intell.bmw_ads_latest
),

tagged AS (
    SELECT *,

        CASE
            WHEN CONTAINS(platforms, 'facebook')
                AND CONTAINS(platforms, 'instagram')
                THEN 'Facebook + Instagram'

            WHEN CONTAINS(platforms, 'facebook')
                THEN 'Facebook (no Instagram)'

            WHEN CONTAINS(platforms, 'instagram')
                THEN 'Instagram (no Facebook)'

            WHEN CARDINALITY(platforms) = 0
                THEN 'Unknown'

            ELSE 'Other'
        END AS platform_group,

        COALESCE(
            UPPER(
                REGEXP_EXTRACT(
                    CONCAT(copy, ' ', url_path),
                    '(?<![a-z0-9])(?:bmw\s*|bmw-)?(i[3457]|ix[123]?|x[1-7]|m[2-8]|[1-8]er)(?![a-z0-9])',
                    1
                )
            ),
            'Unknown'
        ) AS product,

        FILTER(
            ARRAY[
                IF(
                    REGEXP_LIKE(
                        CONCAT(copy, ' ', url_path),
                        'elektr|electric|\bbev\b|reichweite|charging|\bi[3457]\b|#bmwi[3457]\b|\bix[123]?\b|neue\s*klasse'
                    ),
                    'Electric',
                    NULL
                ),

                IF(
                    REGEXP_LIKE(
                        copy,
                        'luxus|luxury|exklusiv|premium|elegan|komfort|individual'
                    ),
                    'Luxury',
                    NULL
                ),

                IF(
                    REGEXP_LIKE(
                        copy,
                        'fahrdynamik|performance|sport|\bps\b|beschleunig|\bm[2-8]\b|leistung'
                    ),
                    'Performance',
                    NULL
                ),

                IF(
                    REGEXP_LIKE(
                        copy,
                        'technolog|assistenz|assistent|\bki\b|\bai\b|digital|software|display|innovation'
                    ),
                    'Technology',
                    NULL
                ),

                IF(
                    REGEXP_LIKE(
                        CONCAT(copy, ' ', LOWER(cta)),
                        'leasing|finanzier|angebot|\brate\b|mtl|monatlich|rabatt|bonus|unverbindlich'
                    ),
                    'Offer',
                    NULL
                )
            ],
            t -> t IS NOT NULL
        ) AS matched_themes,

        CASE
            WHEN REGEXP_LIKE(
                LOWER(cta),
                'test drive|probefahrt|book|termin'
            )
            THEN 'Booking / test drive'

            WHEN REGEXP_LIKE(
                LOWER(cta),
                'shop|buy|kaufen|order|bestellen'
            )
            THEN 'Purchase'

            WHEN REGEXP_LIKE(
                LOWER(cta),
                'contact|kontakt|anfragen|sign up|register'
            )
            THEN 'Lead generation'

            WHEN REGEXP_LIKE(
                LOWER(cta),
                'learn|mehr|discover|entdecken|explore'
            )
            THEN 'Explore / learn'

            ELSE 'Other / unknown'

        END AS cta_intent

    FROM normalized
),

related AS (
    SELECT *,

        IF(
            CARDINALITY(matched_themes) = 0,
            ARRAY['Unclassified'],
            matched_themes
        ) AS themes,

        CASE
            WHEN campaign IS NULL THEN 0
            ELSE COUNT(*) OVER (
                PARTITION BY page_name, campaign
            ) - 1
        END AS related_creatives

    FROM tagged
),

scored AS (
    SELECT *,

        CASE
            WHEN days_active IS NULL
                OR days_active < 0
                OR is_active IS NULL
                OR CARDINALITY(platforms) = 0

            THEN NULL

            ELSE ROUND(

                50.0 * LEAST(days_active, 180) / 180.0

                + IF(is_active, 25.0, 0.0)

                + 15.0 *
                  LEAST(CARDINALITY(platforms), 2) / 2.0

                + 10.0 *
                  LEAST(related_creatives, 4) / 4.0,

                1

            )

        END AS persistence_score

    FROM related
),

theme_rows AS (
    SELECT s.*, theme
    FROM scored s
    CROSS JOIN UNNEST(themes) AS t(theme)
)
"""


# ==========================================================
# KPI QUERIES
# ==========================================================

KPI_QUERIES = {

    # ------------------------------------------------------
    # KPI 1: CAMPAIGN PRIORITY
    # ------------------------------------------------------

    "campaign_priority": BASE + """

    SELECT
        COUNT(*) AS total_ads,

        COUNT_IF(is_active) AS active_ads,

        ROUND(
            100.0 * COUNT_IF(is_active)
            / NULLIF(COUNT(*), 0),
            2
        ) AS active_rate_pct,

        ROUND(
            AVG(days_active), 2
        ) AS avg_duration,

        MAX(days_active) AS longest_duration,

        COUNT_IF(
            platform_group = 'Facebook + Instagram'
        ) AS cross_platform_ads,

        COUNT_IF(
            is_active
            AND platform_group = 'Facebook + Instagram'
        ) AS active_cross_platform_ads,

        ROUND(
            AVG(persistence_score), 1
        ) AS avg_persistence_score

    FROM scored
    """,


    # ------------------------------------------------------
    # KPI 2: PLATFORM SPLIT
    # ------------------------------------------------------

    "platform_split": BASE + """

    SELECT
        platform_group,

        COUNT(*) AS ads,

        ROUND(
            100.0 * COUNT(*)
            / SUM(COUNT(*)) OVER (),
            1
        ) AS share_pct,

        ROUND(
            AVG(days_active), 1
        ) AS avg_duration

    FROM scored

    GROUP BY platform_group

    ORDER BY ads DESC, platform_group
    """,


    # ------------------------------------------------------
    # KPI 3: CREATIVE FORMAT MIX
    # ------------------------------------------------------

    "format_mix": BASE + """

    SELECT
        format,

        COUNT(*) AS ads,

        COUNT_IF(is_active) AS active_ads,

        ROUND(
            100.0 * COUNT(*)
            / SUM(COUNT(*)) OVER (),
            1
        ) AS share_pct,

        ROUND(
            AVG(days_active), 1
        ) AS avg_duration,

        ROUND(
            AVG(persistence_score), 1
        ) AS avg_persistence_score

    FROM scored

    GROUP BY format

    ORDER BY ads DESC, format
    """,


    # ------------------------------------------------------
    # KPI 4: CALL TO ACTION AND CUSTOMER INTENT
    # ------------------------------------------------------

    "cta_mix": BASE + """

    SELECT
        cta,
        cta_intent,

        COUNT(*) AS ads,

        ROUND(
            100.0 * COUNT(*)
            / SUM(COUNT(*)) OVER (),
            1
        ) AS share_pct,

        ROUND(
            AVG(days_active), 1
        ) AS avg_duration

    FROM scored

    GROUP BY cta, cta_intent

    ORDER BY ads DESC, cta
    """,


    # ------------------------------------------------------
    # KPI 5: THEME SHARE AND PERSISTENCE
    # ------------------------------------------------------

    "theme_share": BASE + """

    SELECT
        theme,

        COUNT(*) AS ads,

        COUNT_IF(is_active) AS active_ads,

        ROUND(
            100.0 * COUNT(*)
            / NULLIF(
                (SELECT COUNT(*) FROM scored),
                0
            ),
            1
        ) AS share_pct,

        ROUND(
            AVG(days_active), 1
        ) AS avg_duration,

        ROUND(
            AVG(persistence_score), 1
        ) AS avg_persistence_score

    FROM theme_rows

    GROUP BY theme

    ORDER BY ads DESC, theme
    """,


    # ------------------------------------------------------
    # KPI 6: CAMPAIGN LAUNCH TIMING
    # ------------------------------------------------------

    "launch_timing": BASE + """

    SELECT
        CAST(
            DATE_TRUNC('month', started_at)
            AS DATE
        ) AS launch_month,

        COUNT(*) AS ads_started

    FROM scored

    WHERE started_at IS NOT NULL

    GROUP BY 1

    ORDER BY 1
    """,


    # ------------------------------------------------------
    # KPI 7: CAMPAIGN SERIES ANALYSIS
    # ------------------------------------------------------

    "campaign_series": BASE + """

    SELECT
        campaign,

        COUNT(*) AS creatives,

        COUNT_IF(is_active) AS active_creatives,

        MIN(started_at) AS first_start,

        MAX(days_active) AS longest_duration,

        ROUND(
            AVG(persistence_score), 1
        ) AS avg_persistence_score

    FROM scored

    WHERE campaign IS NOT NULL

    GROUP BY campaign

    ORDER BY creatives DESC, campaign
    """,


    # ------------------------------------------------------
    # KPI 8: PRODUCT FOCUS AND CONCENTRATION
    # ------------------------------------------------------

    "product_focus": BASE + """

    SELECT
        product,

        COUNT(*) AS ads,

        COUNT_IF(is_active) AS active_ads,

        ROUND(
            100.0 * COUNT(*)
            / SUM(COUNT(*)) OVER (),
            1
        ) AS share_pct,

        ROUND(
            AVG(days_active), 1
        ) AS avg_duration

    FROM scored

    GROUP BY product

    ORDER BY ads DESC, product
    """,


    # ------------------------------------------------------
    # KPI 9: CREATIVE PERSISTENCE
    # Product + Theme + Format
    # ------------------------------------------------------

    "creative_persistence": BASE + """

    SELECT
        product,
        theme,
        format,

        COUNT(*) AS ads,

        COUNT_IF(is_active) AS active_ads,

        ROUND(
            AVG(days_active), 1
        ) AS avg_duration,

        MAX(days_active) AS longest_duration,

        ROUND(
            AVG(persistence_score), 1
        ) AS avg_persistence_score

    FROM theme_rows

    GROUP BY product, theme, format

    ORDER BY
        avg_duration DESC NULLS LAST,
        ads DESC,
        product,
        theme,
        format
    """,


    # ------------------------------------------------------
    # KPI 10: PLATFORM AND CONTENT STRATEGY
    # ------------------------------------------------------

    "platform_content": BASE + """

    SELECT
        platform_group,
        theme,
        format,

        COUNT(*) AS ads,

        ROUND(
            AVG(days_active), 1
        ) AS avg_duration

    FROM theme_rows

    GROUP BY
        platform_group,
        theme,
        format

    ORDER BY
        ads DESC,
        platform_group,
        theme,
        format
    """,


    # ------------------------------------------------------
    # KPI 11: ADVERTISEMENT EXPLORER
    # ------------------------------------------------------

    "ad_explorer": BASE + """

    SELECT
        ad_archive_id,
        page_name,
        headline,
        ad_text,
        format,

        ARRAY_JOIN(
            platforms, ', '
        ) AS platforms,

        platform_group,
        cta,
        cta_intent,
        started_at,
        last_shown_at,
        scraped_at,
        days_active,
        is_active,
        product,

        ARRAY_JOIN(
            themes, ', '
        ) AS themes,

        campaign,
        related_creatives,
        persistence_score,
        landing_url

    FROM scored

    ORDER BY
        is_active DESC NULLS LAST,
        days_active DESC NULLS LAST,
        ad_archive_id
    """
}


# ==========================================================
# QUERY RETRIEVAL FUNCTION
# ==========================================================

def get_query(name: str) -> str:
    """
    Return a named Athena SQL query.
    Unknown query names raise KeyError.
    """
    return KPI_QUERIES[name]