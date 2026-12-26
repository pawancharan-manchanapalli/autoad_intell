
import streamlit as st
import streamlit.components.v1 as components
import base64
import pandas as pd
import plotly.express as px

from pathlib import Path
from intelligence_engine import build_intelligence
from cockpit_charts import (
    active_rate_gauge,
    platform_donut,
    animated_bar_chart,
    campaign_timeline
)


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="AutoAd Intelligence",
    layout="wide",
    initial_sidebar_state="collapsed"
)

video_path = Path(__file__).parent / "gemini_generated_video.mp4"


@st.cache_data
def load_video(path):
    return base64.b64encode(
        Path(path).read_bytes()
    ).decode("utf-8")


@st.cache_data(ttl=900, show_spinner=False)
def load_intelligence():
    return build_intelligence()


# ==========================================================
# GLOBAL STYLING
# ==========================================================

st.markdown("""
<style>
.stApp {
    background: #030508;
    color: white;
}

[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stSidebar"],
#MainMenu, footer {
    display: none !important;
}

.block-container {
    max-width: 100% !important;
    padding: 0 !important;
}

iframe {
    border: none !important;
}
</style>
""", unsafe_allow_html=True)


query = st.query_params.get("brand", "").strip()


# ==========================================================
# CINEMATIC LANDING PAGE
# ==========================================================

if not query:

    if not video_path.exists():
        st.error("BMW video not found in the project folder.")
        st.stop()

    video_data = load_video(str(video_path))

    st.markdown("""
    <style>
    iframe {
        position: fixed !important;
        inset: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        z-index: 9999 !important;
    }
    </style>
    """, unsafe_allow_html=True)

    html = """
    <!DOCTYPE html>
    <html>
    <head>
    <meta name="viewport"
          content="width=device-width, initial-scale=1">

    <style>

    * { box-sizing: border-box; }

    body {
        margin: 0;
        overflow: hidden;
        background: black;
        color: white;
        font-family: Arial, Helvetica, sans-serif;
    }

    #bmwVideo {
        position: fixed;
        inset: 0;
        width: 100%;
        height: 100%;
        object-fit: cover;
        z-index: 0;
        background: black;
    }

    #shade {
        position: fixed;
        inset: 0;
        background: rgba(0,0,0,0.12);
        transition: background 1.5s ease;
        z-index: 1;
        pointer-events: none;
    }

    #shade.dark {
        background: rgba(0,0,0,0.55);
    }

    .brand {
        position: fixed;
        top: 30px;
        left: 40px;
        z-index: 3;
        font-size: 13px;
        font-weight: bold;
        letter-spacing: 5px;
        color: #d8e9ff;
    }

    #startScreen {
        position: fixed;
        inset: 0;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-direction: column;
        z-index: 5;
        background: rgba(0,0,0,0.35);
        transition: opacity 0.6s ease;
    }

    #startScreen.hidden {
        opacity: 0;
        pointer-events: none;
    }

    .start-button {
        padding: 18px 38px;
        border: 1px solid rgba(255,255,255,0.6);
        border-radius: 50px;
        background: rgba(0,0,0,0.35);
        backdrop-filter: blur(15px);
        color: white;
        font-size: 15px;
        letter-spacing: 4px;
        cursor: pointer;
        transition: all 0.3s ease;
    }

    .start-button:hover {
        background: rgba(0,115,255,0.35);
        box-shadow: 0 0 35px #168aff88;
        transform: scale(1.05);
    }

    .start-caption {
        color: #b9c4d4;
        font-size: 12px;
        letter-spacing: 2px;
        margin-top: 20px;
    }

    #landing {
        position: fixed;
        inset: 0;
        z-index: 4;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 24px;
        opacity: 0;
        visibility: hidden;
        pointer-events: none;
        transform: translateY(35px);
        transition: opacity 1.2s ease,
                    transform 1.2s ease,
                    visibility 1.2s;
    }

    #landing.visible {
        opacity: 1;
        visibility: visible;
        pointer-events: auto;
        transform: translateY(0);
    }

    .eyebrow {
        color: #65baff;
        font-size: 12px;
        letter-spacing: 6px;
        margin-bottom: 20px;
        text-align: center;
    }

    h1 {
        font-size: clamp(38px,7vw,95px);
        font-weight: 800;
        letter-spacing: -3px;
        text-align: center;
        margin: 0;
        text-shadow: 0 5px 35px #000;
    }

    .subtitle {
        font-size: clamp(14px,2vw,20px);
        color: #c5d0df;
        text-align: center;
        line-height: 1.7;
        margin: 20px 0 40px;
    }

    .search-box {
        display: flex;
        align-items: center;
        width: min(720px,95%);
        padding: 8px;
        background: rgba(255,255,255,0.09);
        border: 1px solid rgba(255,255,255,0.3);
        border-radius: 16px;
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        box-shadow: 0 15px 50px #0006;
        transition: all 0.3s ease;
    }

    .search-box:focus-within {
        border-color: #65baff;
        box-shadow: 0 0 30px #168aff44;
    }

    input {
        flex: 1;
        min-width: 0;
        background: transparent;
        border: none;
        outline: none;
        color: white;
        font-size: 17px;
        padding: 16px;
    }

    input::placeholder {
        color: #b3bfce;
    }

    .analyze-button {
        background: linear-gradient(135deg,#005bff,#008fff);
        color: white;
        border: none;
        padding: 17px 25px;
        border-radius: 11px;
        font-size: 14px;
        font-weight: bold;
        cursor: pointer;
        transition: all 0.3s ease;
    }

    .analyze-button:hover {
        box-shadow: 0 0 25px #168aff88;
    }

    .brands {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 35px;
        margin-top: 40px;
        color: #b4bfce;
        font-size: 12px;
        letter-spacing: 3px;
    }

    .brands span {
        cursor: pointer;
        transition: color 0.3s;
    }

    .brands span:hover {
        color: #65baff;
    }

    .footer {
        position: fixed;
        bottom: 22px;
        left: 0;
        width: 100%;
        text-align: center;
        color: #9ba7b8;
        font-size: 11px;
        letter-spacing: 3px;
        z-index: 3;
    }

    #skip {
        position: fixed;
        bottom: 50px;
        right: 30px;
        z-index: 6;
        background: transparent;
        border: none;
        color: #c5d0df;
        cursor: pointer;
    }

    @media (max-width: 600px) {
        .brand {
            left: 20px;
            top: 20px;
            font-size: 10px;
        }
        .search-box {
            flex-direction: column;
        }
        input, .analyze-button {
            width: 100%;
        }
        .brands {
            gap: 18px;
        }
    }

    </style>
    </head>

    <body>

    <video id="bmwVideo"
           playsinline
           preload="auto"
           src="data:video/mp4;base64,VIDEO_DATA">
    </video>

    <div id="shade"></div>

    <div class="brand">
        AUTOAD / INTELLIGENCE
    </div>

    <div id="startScreen">
        <button class="start-button"
                onclick="startEngine()">
            START ENGINE
        </button>

        <div class="start-caption">
            EXPERIENCE INTELLIGENCE IN MOTION
        </div>
    </div>

    <div id="landing">

        <div class="eyebrow">
            AUTOMOTIVE MARKET INTELLIGENCE
        </div>

        <h1>AutoAd Intelligence</h1>

        <div class="subtitle">
            Discover your competitors.<br>
            Understand their advertising strategies.
        </div>

        <div class="search-box">

            <input id="searchInput"
                   type="text"
                   placeholder="Enter brand name or advertisement ID"
                   autocomplete="off">

            <button class="analyze-button"
                    onclick="analyze()">
                Analyze &rarr;
            </button>

        </div>

        <div class="brands">
            <span onclick="selectBrand('BMW')">BMW</span>
            <span onclick="selectBrand('Audi')">AUDI</span>
            <span onclick="selectBrand('Mercedes-Benz')">
                MERCEDES-BENZ
            </span>
            <span onclick="selectBrand('Porsche')">PORSCHE</span>
        </div>

    </div>

    <button id="skip" onclick="revealSearch()">
        Skip intro &rarr;
    </button>

    <div class="footer">
        AUTOMOTIVE COMPETITIVE INTELLIGENCE
    </div>

    <script>

    const video = document.getElementById("bmwVideo");
    const landing = document.getElementById("landing");
    const startScreen = document.getElementById("startScreen");
    const shade = document.getElementById("shade");
    const input = document.getElementById("searchInput");

    let revealed = false;

    async function startEngine() {

        video.currentTime = 0;
        video.muted = false;
        video.volume = 0.85;

        try {
            await video.play();
            startScreen.classList.add("hidden");
        } catch (error) {
            revealSearch();
        }
    }

    function revealSearch() {

        if (revealed) return;

        revealed = true;

        video.pause();

        startScreen.classList.add("hidden");
        shade.classList.add("dark");
        landing.classList.add("visible");

        document.getElementById("skip").style.display = "none";
    }

    video.addEventListener("ended", revealSearch);
    video.addEventListener("error", revealSearch);

    function selectBrand(brand) {
        input.value = brand;
        input.focus();
    }

    function analyze() {

        const query = input.value.trim();

        if (!query) {
            input.focus();
            return;
        }

        const target = new URL(document.referrer);

        target.searchParams.set("brand", query);

        try {
            window.parent.location.href = target.href;
        } catch (error) {
            window.open(target.href, "_blank");
        }
    }

    input.addEventListener("keydown", function(event) {
        if (event.key === "Enter") {
            analyze();
        }
    });

    </script>
    </body>
    </html>
    """

    html = html.replace("VIDEO_DATA", video_data)

    components.html(
        html,
        height=900,
        scrolling=False
    )

    st.stop()


# ==========================================================
# ANALYTICS PAGE STYLING
# ==========================================================

st.markdown("""
<style>

.block-container {
    max-width: 1300px !important;
    padding: 40px !important;
}

[data-testid="stVerticalBlock"] {
    gap: 12px !important;
}

[data-testid="stMetric"] {
    background: #111b2a;
    border: 1px solid #25364d;
    padding: 22px;
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #65baff;
}

.stButton button {
    background: #086fff;
    color: white;
    border: none;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# REUSABLE FUNCTIONS
# ==========================================================

def show_chart(fig):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#030508",
        plot_bgcolor="#111b2a",
        margin=dict(l=20, r=20, t=30, b=20)
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


def metric_value(value, suffix=""):

    if pd.notna(value):
        return f"{value}{suffix}"

    return "N/A"


def show_table(df):

    if df.empty:
        st.info("No matching data available.")
    else:
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )


# ==========================================================
# DASHBOARD HEADER
# ==========================================================

left, right = st.columns([5, 1])

with left:

    st.caption("AUTOAD / INTELLIGENCE")

    st.title(
        f"Advertisement {query}"
        if query.isdigit()
        else f"{query.upper()} Intelligence"
    )

with right:

    if st.button("New Search"):

        st.query_params.clear()
        st.rerun()

st.divider()


# ==========================================================
# VALIDATE SEARCH
# ==========================================================

if query.casefold() != "bmw" and not query.isdigit():

    st.warning(
        f"{query} is not currently configured "
        "in the available dataset."
    )

    st.stop()


st.caption(
    "German Automotive Market | Competitive Analysis"
)

if st.button("Refresh Athena Data"):

    load_intelligence.clear()


# ==========================================================
# LOAD ATHENA DATA
# ==========================================================

with st.spinner("Loading advertising intelligence..."):

    try:

        intelligence = load_intelligence()

        kpis = intelligence["kpis"]

    except Exception as error:

        st.error(f"Unable to load Athena data: {error}")

        st.stop()


# ==========================================================
# KPI 1: CAMPAIGN PRIORITY
# ==========================================================

overview = kpis["campaign_priority"].iloc[0]

total_ads = int(overview["total_ads"])

active_ads = int(overview["active_ads"])

avg_duration = overview["avg_duration"]

duration_label = (
    f"{avg_duration:.1f} days"
    if pd.notna(avg_duration)
    else "N/A"
)

themes = kpis["theme_share"]

classified = themes[
    themes["theme"] != "Unclassified"
]

dominant_theme = "Unknown"

if not classified.empty:

    dominant_theme = ", ".join(
        classified.loc[
            classified["ads"] == classified["ads"].max(),
            "theme"
        ].tolist()
    )


st.caption("Overview metrics cover the collected BMW dataset.")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Ads", total_ads)

col2.metric("Active Ads", active_ads)

col3.metric("Average Duration", duration_label)

col4.metric("Dominant Theme", dominant_theme)

st.divider()


# ==========================================================
# STRATEGIC INTELLIGENCE
# ==========================================================

st.subheader("Strategic Intelligence")

for insight in intelligence["insights"]:

    st.write(f"• {insight}")


col1, col2, col3 = st.columns(3)

col1.metric(
    "Active Ad Rate",
    metric_value(overview["active_rate_pct"], "%")
)

col2.metric(
    "Cross-platform Ads",
    int(overview["cross_platform_ads"])
)

col3.metric(
    "Persistence Score",
    metric_value(overview["avg_persistence_score"], "/100")
)

st.caption(
    "Persistence score measures observed advertising "
    "activity, not profitability or conversion performance."
)

with st.expander("Detailed Campaign Metrics"):

    show_table(kpis["campaign_priority"])

st.divider()


# ==========================================================
# KPI 2: PLATFORM DISTRIBUTION
# KPI 3: CREATIVE FORMAT MIX
# ==========================================================

st.subheader("Advertising Strategy")

col1, col2 = st.columns(2)

with col1:

    st.markdown("#### Platform Distribution")

    df = kpis["platform_split"]

    if df.empty:

        st.info("No platform data available.")

    else:

        fig = px.pie(
            df,
            names="platform_group",
            values="ads",
            hole=0.5
        )

        show_chart(fig)

        with st.expander("Platform Metrics"):

            show_table(df)


with col2:

    st.markdown("#### Creative Formats")

    df = kpis["format_mix"]

    if df.empty:

        st.info("No creative format data available.")

    else:

        fig = px.bar(
            df,
            x="format",
            y="ads",
            color="format",
            text="ads",
            hover_data=[
                "active_ads",
                "avg_duration",
                "share_pct",
                "avg_persistence_score"
            ]
        )

        show_chart(fig)

        with st.expander("Format Metrics"):

            show_table(df)

st.divider()


# ==========================================================
# KPI 5: THEME SHARE
# KPI 8: PRODUCT FOCUS
# ==========================================================

st.subheader("Brand Positioning")

col1, col2 = st.columns(2)

with col1:

    st.markdown("#### Advertising Themes")

    df = kpis["theme_share"]

    if df.empty:

        st.info("No theme data available.")

    else:

        fig = px.bar(
            df,
            x="theme",
            y="ads",
            color="theme",
            text="ads",
            hover_data=[
                "active_ads",
                "share_pct",
                "avg_duration",
                "avg_persistence_score"
            ]
        )

        show_chart(fig)

        st.caption(
            "An advertisement can belong to multiple themes."
        )

        with st.expander("Theme Metrics"):

            show_table(df)


with col2:

    st.markdown("#### Product Focus")

    df = kpis["product_focus"]

    if df.empty:

        st.info("No product data available.")

    else:

        fig = px.bar(
            df,
            x="product",
            y="ads",
            color="product",
            text="ads",
            hover_data=[
                "active_ads",
                "share_pct",
                "avg_duration"
            ]
        )

        show_chart(fig)

        with st.expander("Product Metrics"):

            show_table(df)

st.divider()


# ==========================================================
# KPI 4: CALL TO ACTION
# KPI 6: CAMPAIGN LAUNCH TIMING
# ==========================================================

st.subheader("Customer Acquisition Strategy")

col1, col2 = st.columns(2)

with col1:

    st.markdown("#### Call to Action")

    df = kpis["cta_mix"]

    if df.empty:

        st.info("No call-to-action data available.")

    else:

        fig = px.bar(
            df,
            x="cta",
            y="ads",
            color="cta_intent",
            text="ads",
            hover_data=[
                "share_pct",
                "avg_duration"
            ]
        )

        show_chart(fig)

        with st.expander("CTA Metrics"):

            show_table(df)


with col2:

    st.markdown("#### Campaign Launch Timing")

    df = kpis["launch_timing"]

    if df.empty:

        st.info("No campaign launch dates available.")

    else:

        fig = px.bar(
            df,
            x="launch_month",
            y="ads_started",
            text="ads_started",
            labels={
                "launch_month": "Launch Month",
                "ads_started": "Advertisements Started"
            }
        )

        show_chart(fig)

        with st.expander("Launch Metrics"):

            show_table(df)

st.divider()


# ==========================================================
# KPI 7: CAMPAIGN SERIES
# ==========================================================

st.subheader("Campaign Series Analysis")

df = kpis["campaign_series"]

if df.empty:

    st.info(
        "No campaign series detected in the current dataset."
    )

else:

    fig = px.bar(
        df,
        x="campaign",
        y="creatives",
        color="campaign",
        text="creatives",
        hover_data=[
            "active_creatives",
            "longest_duration",
            "avg_persistence_score"
        ]
    )

    show_chart(fig)

    show_table(df)

st.divider()


# ==========================================================
# KPI 9: CREATIVE PERSISTENCE
# ==========================================================

st.subheader("Competitive Opportunities")

st.caption(
    "Observed advertising patterns that may suggest "
    "strategies worth testing."
)

st.markdown("#### Creative Persistence")

df = kpis["creative_persistence"]

if df.empty:

    st.info("No creative persistence data available.")

else:

    show_table(df)

    chart_data = df.dropna(
        subset=["avg_duration", "avg_persistence_score"]
    )

    if not chart_data.empty:

        fig = px.scatter(
            chart_data,
            x="avg_duration",
            y="avg_persistence_score",
            size="ads",
            color="theme",
            hover_data=[
                "product",
                "format",
                "active_ads",
                "longest_duration"
            ],
            labels={
                "avg_duration": "Average Duration (Days)",
                "avg_persistence_score": "Persistence Score"
            }
        )

        show_chart(fig)


# ==========================================================
# KPI 10: PLATFORM AND CONTENT STRATEGY
# ==========================================================

st.markdown("#### Platform and Content Strategy")

df = kpis["platform_content"]

if df.empty:

    st.info("No platform-content data available.")

else:

    fig = px.bar(
        df,
        x="platform_group",
        y="ads",
        color="theme",
        facet_col="format",
        barmode="group",
        hover_data=["avg_duration"]
    )

    show_chart(fig)

    with st.expander("Platform and Content Metrics"):

        show_table(df)

st.caption(
    "Theme counts may overlap. Advertising duration "
    "does not establish campaign success."
)

st.divider()


# ==========================================================
# KPI 11: ADVERTISEMENT EXPLORER
# ==========================================================

st.subheader("Advertisement Explorer")

ads = kpis["ad_explorer"].copy()

ads["ad_archive_id"] = ads["ad_archive_id"].astype("string")


# Exact advertisement ID search

if query.isdigit():

    ads = ads[
        ads["ad_archive_id"].eq(query).fillna(False)
    ]

    if ads.empty:

        st.warning(
            "Advertisement ID not found in the collected dataset."
        )


# Search and filter controls

col1, col2, col3 = st.columns([2, 1, 1])

with col1:

    search = st.text_input(
        "Search Advertisements",
        placeholder="Ad ID, keyword or product"
    ).strip()

with col2:

    status = st.selectbox(
        "Advertisement Status",
        ["All", "Active", "Inactive"]
    )

with col3:

    formats = sorted(
        ads["format"].dropna().unique().tolist()
    )

    selected_format = st.selectbox(
        "Creative Format",
        ["All"] + formats
    )


# Apply keyword filter

if search:

    mask = pd.Series(False, index=ads.index)

    for column in [
        "ad_archive_id",
        "headline",
        "ad_text",
        "product"
    ]:

        mask |= ads[column].astype("string").str.contains(
            search,
            case=False,
            na=False,
            regex=False
        )

    ads = ads[mask]


# Apply status filter

if status != "All":

    ads = ads[
        ads["is_active"].eq(
            status == "Active"
        ).fillna(False)
    ]


# Apply format filter

if selected_format != "All":

    ads = ads[
        ads["format"] == selected_format
    ]


st.caption(f"{len(ads)} advertisements found")


# Advertisement data table

show_table(ads)


# Individual advertisement details

if not ads.empty:

    selected_ad = st.selectbox(
        "View Advertisement Details",
        ads["ad_archive_id"].dropna().tolist(),
        index=None,
        placeholder="Select an advertisement ID"
    )

    if selected_ad is not None:

        ad = ads[
            ads["ad_archive_id"] == selected_ad
        ].iloc[0]

        st.markdown("#### Advertisement Details")

        st.write("Headline:", metric_value(ad["headline"]))

        st.write("Advertisement Text:")

        st.write(metric_value(ad["ad_text"]))

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Duration",
            metric_value(ad["days_active"], " days")
        )

        col2.metric(
            "Product",
            metric_value(ad["product"])
        )

        col3.metric(
            "Persistence",
            metric_value(ad["persistence_score"], "/100")
        )

        st.write("Platforms:", metric_value(ad["platforms"]))

        st.write("Themes:", metric_value(ad["themes"]))

        st.write("Call to Action:", metric_value(ad["cta"]))

        st.write("Started At:", metric_value(ad["started_at"]))

        st.write("Landing URL:", metric_value(ad["landing_url"]))


# ==========================================================
# CSV EXPORT
# ==========================================================

st.download_button(
    label="Download Advertisement Data",
    data=ads.to_csv(index=False).encode("utf-8"),
    file_name="bmw_advertisements.csv",
    mime="text/csv"
)


# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.caption(
    "AutoAd Intelligence | Automotive Competitive Analytics"
)

# END OF DASHBOARD
