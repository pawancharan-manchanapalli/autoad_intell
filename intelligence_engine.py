"""
AutoAd Intelligence - Intelligence Engine
Converts Athena KPI results into business insights.
"""

import pandas as pd
from athena_service import fetch_all_kpis


def generate_insights(results):
    insights = []

    # 1. Campaign overview
    overview = results["campaign_priority"]

    if not overview.empty:
        row = overview.iloc[0]

        insights.append(
            f"BMW has {row['total_ads']} unique advertisements "
            f"in the collected dataset, of which "
            f"{row['active_ads']} are active."
        )

        if pd.notna(row["avg_duration"]):
            insights.append(
                f"Average advertisement duration is "
                f"{row['avg_duration']} days."
            )

    # 2. Platform, format, theme and product insights
    categories = [
        ("platform_split", "platform_group", "Platform group"),
        ("format_mix", "format", "Creative format"),
        ("theme_share", "theme", "Advertising theme"),
        ("product_focus", "product", "Detected product"),
        ("cta_mix", "cta", "Call to action")
    ]

    for kpi, column, label in categories:
        df = results[kpi]

        if not df.empty:
            maximum = df["ads"].max()

            leaders = df.loc[
                df["ads"] == maximum, column
            ].astype(str).tolist()

            insights.append(
                f"{label} with the highest ad count: "
                f"{', '.join(leaders)} "
                f"({maximum} ads each)."
            )

    return insights


def build_intelligence():
    results = fetch_all_kpis()

    return {
        "kpis": results,
        "insights": generate_insights(results)
    }


if __name__ == "__main__":
    intelligence = build_intelligence()

    print("\nAUTOAD BUSINESS INSIGHTS")
    print("=" * 60)

    for number, insight in enumerate(
        intelligence["insights"], start=1
    ):
        print(f"{number}. {insight}")