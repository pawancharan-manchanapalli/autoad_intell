from pathlib import Path
import re

path = Path(__file__).parent / "dasboard.py"
code = path.read_text(encoding="utf-8")

backup = path.with_name("dasboard_backup.py")

if backup.exists():
    raise SystemExit("Backup already exists. Upgrade stopped.")

# Replace existing Plotly charts with ECharts

replacements = [
    (
        "pie", "platform_group",
        'platform_donut(df["platform_group"], df["ads"])'
    ),
    (
        "bar", "format",
        'animated_bar_chart(df["format"], df["ads"], key="formats")'
    ),
    (
        "bar", "theme",
        'animated_bar_chart(df["theme"], df["ads"], key="themes")'
    ),
    (
        "bar", "product",
        'animated_bar_chart(df["product"], df["ads"], key="products")'
    ),
    (
        "bar", "cta",
        'animated_bar_chart(df["cta"], df["ads"], key="cta")'
    ),
    (
        "bar", "launch_month",
        'campaign_timeline(df.sort_values("launch_month")["launch_month"], '
        'df.sort_values("launch_month")["ads_started"])'
    ),
    (
        "bar", "campaign",
        'animated_bar_chart(df["campaign"], df["creatives"], key="campaigns")'
    )
]

for chart_type, column, replacement in replacements:

    argument = "names" if chart_type == "pie" else "x"

    pattern = (
        rf'(?m)^([ \t]*)fig = px\.{chart_type}\('
        rf'\s*df,\s*{argument}="{column}",'
        rf'[\s\S]*?^\1\)\s*\n\1show_chart\(fig\)'
    )

    code, count = re.subn(
        pattern,
        lambda match: match.group(1) + replacement,
        code
    )

    if count != 1:
        raise SystemExit(f"Unexpected chart structure: {column}")

# Add animated active-ad speedometer

anchor = 'st.subheader("Strategic Intelligence")'

gauge = '''
st.subheader("Campaign Control Room")

gauge_col, stats_col = st.columns([1, 1])

with gauge_col:
    if pd.notna(overview["active_rate_pct"]):
        active_rate_gauge(overview["active_rate_pct"])
    else:
        st.info("Active advertisement rate unavailable.")

with stats_col:
    st.markdown("### Campaign Performance")
    st.metric("Total Advertisements", total_ads)
    st.metric("Active Advertisements", active_ads)
    st.metric("Average Duration", duration_label)

st.divider()

'''

if code.count(anchor) != 1:
    raise SystemExit("Strategic Intelligence section not found.")

code = code.replace(anchor, gauge + anchor, 1)

# Check Python syntax before saving

compile(code, str(path), "exec")

# Preserve original dashboard

backup.write_text(
    path.read_text(encoding="utf-8"),
    encoding="utf-8"
)

path.write_text(code, encoding="utf-8")

print("Dashboard upgraded successfully.")
print("Original dashboard saved as dashboard_backup.py")