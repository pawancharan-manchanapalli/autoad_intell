
from pathlib import Path
from datetime import datetime
import ast
import re
import shutil

ROOT = Path(__file__).resolve().parent

dashboard = ROOT / "dasboard.py"
cockpit = ROOT / "cockpit_charts.py"

dashboard_code = dashboard.read_text(encoding="utf-8")
cockpit_code = cockpit.read_text(encoding="utf-8")

MARKER = "# AUTOAD COCKPIT V2"

if MARKER in cockpit_code:
    raise SystemExit("Cockpit upgrade already installed.")

# ==========================================
# UPGRADE THE ANIMATION ENGINE
# ==========================================

upgrade = r'''

# AUTOAD COCKPIT V2

import json
import math
import html
import re
import streamlit as st
import streamlit.components.v1 as components


def st_echarts(options, height="350px", key=None):

    options = dict(options)

    options.update({
        "animation": True,
        "animationDuration": 3000,
        "animationDurationUpdate": 3000,
        "animationEasing": "cubicOut",
        "animationEasingUpdate": "cubicOut"
    })

    chart_height = int(height.replace("px", ""))

    payload = json.dumps(
        options, allow_nan=False
    ).replace("<", "\\u003c")

    template = """
    <!DOCTYPE html>
    <html>
    <head>
    <script src="https://cdn.jsdelivr.net/npm/echarts@5.6.0/dist/echarts.min.js"></script>

    <style>
    body {
        margin: 0;
        background: #080f1c;
        color: white;
        font-family: Arial, sans-serif;
    }

    #chart {
        width: 100%;
        height: CHART_HEIGHTpx;
        position: relative;
    }

    .toolbar {
        display: flex;
        justify-content: flex-end;
        padding: 8px;
    }

    button {
        background: #101e32;
        color: #00d4ff;
        border: 1px solid #254b70;
        border-radius: 6px;
        padding: 8px 14px;
        cursor: pointer;
        letter-spacing: 1px;
    }

    button:hover {
        box-shadow: 0 0 15px #008cff;
    }

    .car {
        position: absolute;
        width: 72px;
        height: 30px;
        pointer-events: none;
        filter: drop-shadow(0 0 5px #008cff);
    }

    .headlight {
        opacity: 0;
        transition: opacity .3s;
    }

    .ignition .headlight {
        opacity: 1;
    }

    .braking .rear {
        stroke: #ff304f;
        filter: drop-shadow(0 0 5px red);
    }

    .wheel {
        transform-box: fill-box;
        transform-origin: center;
    }

    .moving .wheel {
        animation: spin .25s linear infinite;
    }

    @keyframes spin {
        to { transform: rotate(360deg); }
    }
    </style>
    </head>

    <body>

    <div class="toolbar">
        <button id="replay">REPLAY ANIMATION</button>
    </div>

    <div id="chart"></div>

    <script>

    const options = CHART_OPTIONS;
    const container = document.getElementById("chart");

    if (typeof echarts === "undefined") {
        container.textContent = "Unable to load chart engine.";
    } else {

        const chart = echarts.init(container);

        const overlay = document.createElement("div");

        Object.assign(overlay.style, {
            position: "absolute",
            inset: "0",
            pointerEvents: "none",
            overflow: "hidden",
            zIndex: "10"
        });

        let frame;
        let timer;

        const carSVG = `
        <svg viewBox="0 0 100 40" width="72" height="30">

            <defs>
                <linearGradient id="metal" x2="0" y2="1">
                    <stop offset="0%" stop-color="#ffffff"/>
                    <stop offset="100%" stop-color="#71869f"/>
                </linearGradient>
            </defs>

            <path class="headlight"
                d="M73 17 L100 5 L100 34 L73 24 Z"
                fill="#c7f3ff" opacity=".5"/>

            <path
                d="M5 27 L7 17 L22 13 L34 5
                   L53 5 L66 14 L78 18 L80 28 Z"
                fill="url(#metal)"
                stroke="#e2e8f0"/>

            <path
                d="M27 13 L36 7 L51 7 L61 13 Z"
                fill="#142b47"/>

            <g class="wheel">
                <circle cx="22" cy="28" r="8" fill="#080b10"/>
                <circle cx="22" cy="28" r="4" fill="#aabbd0"/>
                <path d="M18 28 H26 M22 24 V32"
                    stroke="#334155"/>
            </g>

            <g class="wheel">
                <circle cx="64" cy="28" r="8" fill="#080b10"/>
                <circle cx="64" cy="28" r="4" fill="#aabbd0"/>
                <path d="M60 28 H68 M64 24 V32"
                    stroke="#334155"/>
            </g>

            <path class="headlight"
                d="M72 18 H79"
                stroke="#ffffff" stroke-width="4"/>

            <path class="rear"
                d="M5 19 H11"
                stroke="#8b2435" stroke-width="4"/>

        </svg>`;

        function createCar() {

            const el = document.createElement("div");

            el.className = "car ignition moving";
            el.innerHTML = carSVG;

            overlay.appendChild(el);

            return el;
        }

        function drive() {

            const series = options.series[0];

            if (!series || !series.data.length) return;

            const horizontal =
                series.type === "bar" &&
                options.yAxis &&
                options.yAxis.type === "category";

            const donut = series.type === "pie";
            const timeline = series.type === "line";

            if (!horizontal && !donut && !timeline) return;

            const count = horizontal ? series.data.length : 1;

            const cars = Array.from(
                {length: count}, createCar
            );

            const start = performance.now();

            function tick(now) {

                const t = Math.min(1, (now-start)/3000);
                const p = 1-Math.pow(1-t,3);

                cars.forEach((car, i) => {

                    let x, y, angle = 0;

                    if (horizontal) {

                        const a = chart.convertToPixel(
                            {seriesIndex:0}, [0,i]
                        );

                        const b = chart.convertToPixel(
                            {seriesIndex:0},
                            [Number(series.data[i]),i]
                        );

                        x = a[0] + (b[0]-a[0])*p;
                        y = b[1];

                    } else if (donut) {

                        const a = -Math.PI/2 + p*2*Math.PI;

                        const radius = Math.min(
                            chart.getWidth(),
                            chart.getHeight()
                        )*.3375;

                        x = chart.getWidth()*.5 +
                            radius*Math.cos(a);

                        y = chart.getHeight()*.45 +
                            radius*Math.sin(a);

                        angle = a*180/Math.PI+90;

                    } else {

                        const j = p*(series.data.length-1);
                        const k = Math.floor(j);

                        const n = Math.min(
                            k+1, series.data.length-1
                        );

                        const a = chart.convertToPixel(
                            {seriesIndex:0},
                            [k,series.data[k]]
                        );

                        const b = chart.convertToPixel(
                            {seriesIndex:0},
                            [n,series.data[n]]
                        );

                        x = a[0]+(b[0]-a[0])*(j-k);
                        y = a[1]+(b[1]-a[1])*(j-k);

                        angle = Math.atan2(
                            b[1]-a[1],b[0]-a[0]
                        )*180/Math.PI;
                    }

                    if (!Number.isFinite(x) ||
                        !Number.isFinite(y)) return;

                    car.style.left = (x-36)+"px";
                    car.style.top = (y-15)+"px";

                    car.style.transform =
                        `rotate(${angle}deg)`;

                    if (t>.85) {
                        car.classList.add("braking");
                    }

                    if (t===1) {
                        car.classList.remove("moving");
                    }

                });

                if (t<1) {
                    frame = requestAnimationFrame(tick);
                } else if (!horizontal) {
                    overlay.replaceChildren();
                }
            }

            frame = requestAnimationFrame(tick);
        }

        function playAnimation() {

            clearTimeout(timer);
            cancelAnimationFrame(frame);

            overlay.replaceChildren();

            chart.clear();

            const initial = JSON.parse(
                JSON.stringify(options)
            );

            const isGauge = initial.series.some(
                s => s.type === "gauge"
            );

            if (isGauge) {

                initial.animation = false;

                initial.series.forEach(s => {
                    if (s.type === "gauge") {
                        s.data.forEach(item => {
                            item.value = 0;
                        });
                    }
                });

                chart.setOption(initial, true);

                timer = setTimeout(() => {
                    chart.setOption(options);
                }, 250);

            } else {

                chart.setOption(options, true);

                container.appendChild(overlay);

                drive();
            }
        }

        const observer = new IntersectionObserver(entries => {

            entries.forEach(entry => {

                if (entry.isIntersecting) {

                    playAnimation();
                    observer.disconnect();

                }

            });

        }, {threshold:.15});

        observer.observe(container);

        document.getElementById("replay")
            .addEventListener("click", () => {
                observer.disconnect();
                playAnimation();
            });

        new ResizeObserver(() => {
            chart.resize();
            overlay.replaceChildren();
        }).observe(container);

    }

    </script>
    </body>
    </html>
    """

    template = template.replace(
        "CHART_HEIGHT", str(chart_height)
    ).replace(
        "CHART_OPTIONS", payload
    )

    components.html(
        template,
        height=chart_height+55,
        scrolling=False
    )


# ==========================================
# PERSISTENCE PERFORMANCE GAUGE
# ==========================================

def persistence_score_gauge(score):

    score = float(score)

    if not math.isfinite(score):
        st.info("Persistence score unavailable.")
        return

    options = {
        "backgroundColor": "#080f1c",
        "series": [{
            "type": "gauge",
            "min": 0,
            "max": 100,
            "startAngle": 210,
            "endAngle": -30,
            "radius": "85%",
            "progress": {
                "show": True,
                "width": 14,
                "roundCap": True,
                "itemStyle": {
                    "color": "#00d4ff"
                }
            },
            "axisLine": {
                "lineStyle": {
                    "width": 14,
                    "color": [[1, "#203047"]]
                }
            },
            "axisLabel": {
                "color": "#94a3b8",
                "fontSize": 10
            },
            "pointer": {
                "length": "60%",
                "width": 5,
                "itemStyle": {
                    "color": "#00d4ff"
                }
            },
            "title": {
                "color": "#94a3b8",
                "fontSize": 11,
                "offsetCenter": [0, "80%"]
            },
            "detail": {
                "valueAnimation": True,
                "formatter": "{value}/100",
                "fontSize": 25,
                "color": "#00d4ff",
                "offsetCenter": [0, "45%"]
            },
            "data": [{
                "value": round(score, 1),
                "name": "PERSISTENCE SCORE"
            }]
        }]
    }

    st_echarts(options, height="280px")


# ==========================================
# ANIMATED KPI COUNTERS
# ==========================================

def animated_metric(label, value):

    value = str(value)

    match = re.fullmatch(
        r"(-?\d+(?:\.\d+)?)(.*)", value
    )

    target = float(match[1]) if match else None
    suffix = match[2] if match else ""

    decimals = (
        len(match[1].split(".")[1])
        if match and "." in match[1]
        else 0
    )

    payload = json.dumps(
        [target, suffix, decimals]
    ).replace("<", "\\u003c")

    components.html(
        f"""
        <div style="
            background:#111b2a;
            border:1px solid #25364d;
            border-radius:14px;
            padding:18px;
            font-family:Arial;
            color:#cbd5e1;
            overflow:hidden;
        ">

        {html.escape(str(label))}

        <div id="value" style="
            font-size:30px;
            color:#65baff;
            font-weight:bold;
            margin-top:10px;
        ">
            {html.escape(value)}
        </div>

        </div>

        <script>

        const [target,suffix,decimals] = {payload};

        const element =
            document.getElementById("value");

        if(target !== null) {{

            let start;

            function tick(now) {{

                if(start === undefined) start = now;

                const t = Math.min(1,(now-start)/2000);

                const p = 1-Math.pow(1-t,3);

                element.textContent =
                    (target*p).toFixed(decimals)+suffix;

                if(t<1) requestAnimationFrame(tick);

            }}

            requestAnimationFrame(tick);

        }}

        </script>
        """,
        height=115
    )


# ==========================================
# CREATIVE PERSISTENCE BUBBLE CHART
# ==========================================

def creative_persistence_chart(df):

    series = []

    for theme, group in df.groupby(
        "theme", dropna=False
    ):

        data = []

        for _, row in group.iterrows():

            try:
                duration = float(row["avg_duration"])
                score = float(row["avg_persistence_score"])
                ads = float(row["ads"])
            except (ValueError, TypeError):
                continue

            if not all(
                math.isfinite(x)
                for x in [duration, score, ads]
            ):
                continue

            data.append({
                "name": (
                    str(row["product"]) + " / " +
                    str(row["format"])
                ),
                "value": [duration, score, ads],
                "symbolSize": min(
                    60, 10+6*math.sqrt(max(0,ads))
                )
            })

        series.append({
            "type": "scatter",
            "name": str(theme),
            "data": data,
            "dimensions": [
                "Duration (days)",
                "Persistence score",
                "Advertisements"
            ],
            "itemStyle": {
                "shadowBlur": 15,
                "shadowColor": "#008cff"
            }
        })

    options = {
        "backgroundColor": "#080f1c",
        "color": [
            "#00d4ff",
            "#6366f1",
            "#14b8a6",
            "#f59e0b"
        ],
        "tooltip": {
            "trigger": "item",
            "renderMode": "richText"
        },
        "legend": {
            "textStyle": {"color": "#cbd5e1"}
        },
        "grid": {
            "containLabel": True,
            "left": 30,
            "right": 30,
            "top": 55,
            "bottom": 50
        },
        "xAxis": {
            "type": "value",
            "name": "Days",
            "axisLabel": {"color": "#94a3b8"},
            "splitLine": {
                "lineStyle": {"color": "#17263b"}
            }
        },
        "yAxis": {
            "type": "value",
            "name": "Score",
            "axisLabel": {"color": "#94a3b8"},
            "splitLine": {
                "lineStyle": {"color": "#17263b"}
            }
        },
        "series": series
    }

    st_echarts(options, height="400px")


# ==========================================
# PLATFORM AND CONTENT RACING CHARTS
# ==========================================

def platform_content_chart(df):

    for fmt, group in df.groupby(
        "format", dropna=False
    ):

        group = group.dropna(subset=["ads"])

        if group.empty:
            continue

        st.caption(str(fmt))

        labels = (
            group["platform_group"].astype(str)
            + " / " +
            group["theme"].astype(str)
        )

        animated_bar_chart(
            labels,
            group["ads"],
            key="content_"+str(fmt)
        )

'''

# ==========================================
# CONNECT DASHBOARD TO NEW FUNCTIONS
# ==========================================

import_anchor = "from cockpit_charts import ("

if dashboard_code.count(import_anchor) != 1:
    raise SystemExit("Cockpit import not found.")

dashboard_code = dashboard_code.replace(
    import_anchor,
    import_anchor + """
    persistence_score_gauge,
    creative_persistence_chart,
    platform_content_chart,
    animated_metric,""",
    1
)

# Use Python syntax tree to identify chart blocks
# without changing Athena or data processing.

tree = ast.parse(dashboard_code)
lines = dashboard_code.splitlines(keepends=True)
edits = []

for node in ast.walk(tree):

    if isinstance(node, ast.Assign):

        call = node.value

        if not isinstance(call, ast.Call):
            continue

        func = call.func

        if not (
            isinstance(func, ast.Attribute)
            and isinstance(func.value, ast.Name)
            and func.value.id == "px"
        ):
            continue

        columns = {
            kw.arg: kw.value.value
            for kw in call.keywords
            if isinstance(kw.value, ast.Constant)
        }

        replacement = None

        if (
            func.attr == "scatter"
            and columns.get("x") == "avg_duration"
        ):
            replacement = (
                "creative_persistence_chart(chart_data)"
            )

        elif (
            func.attr == "bar"
            and columns.get("x") == "platform_group"
        ):
            replacement = "platform_content_chart(df)"

        if replacement:

            end = node.end_lineno

            while end < len(lines) and not lines[end].strip():
                end += 1

            if lines[end].strip() != "show_chart(fig)":
                raise SystemExit(
                    "Unexpected chart structure."
                )

            indent = " " * node.col_offset

            edits.append((
                node.lineno-1,
                end+1,
                indent+replacement+"\n"
            ))

    elif isinstance(node, ast.Expr):

        call = node.value

        if not isinstance(call, ast.Call):
            continue

        func = call.func

        if not (
            isinstance(func, ast.Attribute)
            and func.attr == "metric"
            and isinstance(func.value, ast.Name)
            and len(call.args) == 2
            and isinstance(call.args[0], ast.Constant)
        ):
            continue

        label = call.args[0].value

        allowed = {
            "Total Ads",
            "Active Ads",
            "Average Duration",
            "Dominant Theme",
            "Active Ad Rate",
            "Cross-platform Ads",
            "Persistence Score",
            "Total Advertisements",
            "Active Advertisements"
        }

        if label not in allowed:
            continue

        owner = func.value.id
        indent = " " * node.col_offset

        value = ast.get_source_segment(
            dashboard_code, call.args[1]
        )

        if label == "Persistence Score":

            replacement = (
                f"{indent}with {owner}:\n"
                f"{indent}    persistence_score_gauge("
                'overview["avg_persistence_score"])\n'
            )

            replacement = (
                f"{indent}with {owner}:\n"
                f"{indent}    if pd.notna("
                'overview["avg_persistence_score"]):\n'
                f"{indent}        persistence_score_gauge("
                'overview["avg_persistence_score"])\n'
                f"{indent}    else:\n"
                f'{indent}        st.info("Score unavailable.")\n'
            )

        elif owner == "st":

            replacement = (
                f"{indent}animated_metric("
                f"{label!r}, {value})\n"
            )

        else:

            replacement = (
                f"{indent}with {owner}:\n"
                f"{indent}    animated_metric("
                f"{label!r}, {value})\n"
            )

        edits.append((
            node.lineno-1,
            node.end_lineno,
            replacement
        ))

if not any(
    "creative_persistence_chart(chart_data)" in e[2]
    for e in edits
):
    raise SystemExit("Creative persistence chart not found.")

if not any(
    "platform_content_chart(df)" in e[2]
    for e in edits
):
    raise SystemExit("Platform content chart not found.")

for start, end, replacement in sorted(
    edits, reverse=True
):
    lines[start:end] = [replacement]

new_dashboard = "".join(lines)
new_cockpit = cockpit_code + "\n" + upgrade

# ==========================================
# VALIDATE AND BACK UP BEFORE REPLACEMENT
# ==========================================

compile(new_dashboard, str(dashboard), "exec")
compile(new_cockpit, str(cockpit), "exec")

timestamp = datetime.now().strftime(
    "%Y%m%d_%H%M%S"
)

backup = ROOT / f"cockpit_backup_{timestamp}"
backup.mkdir()

shutil.copy2(dashboard, backup / "dasboard.py")
shutil.copy2(cockpit, backup / "cockpit_charts.py")

try:

    cockpit.write_text(
        new_cockpit, encoding="utf-8"
    )

    dashboard.write_text(
        new_dashboard, encoding="utf-8"
    )

except Exception:

    shutil.copy2(
        backup / "dashboard.py", dashboard
    )

    shutil.copy2(
        backup / "cockpit_charts.py", cockpit
    )

    raise

print("=" * 50)
print("AUTOAD COCKPIT UPGRADE COMPLETE")
print("=" * 50)
print("Dashboard upgraded.")
print("Chart engine upgraded.")
print("Original files backed up.")
print("Athena and data pipeline unchanged.")
print("Backup location:", backup)
