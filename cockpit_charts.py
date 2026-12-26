from streamlit_echarts import st_echarts


# ==========================================
# 1. ACTIVE ADVERTISEMENT SPEEDOMETER
# ==========================================

def active_rate_gauge(active_rate):

    options = {
        "backgroundColor": "#080f1c",
        "animation": True,
        "animationDuration": 1800,
        "animationEasing": "cubicOut",

        "series": [
            {
                "type": "gauge",
                "min": 0,
                "max": 100,
                "startAngle": 210,
                "endAngle": -30,
                "radius": "90%",

                "progress": {
                    "show": True,
                    "width": 15,
                    "roundCap": True,
                    "itemStyle": {
                        "color": "#00bfff"
                    }
                },

                "axisLine": {
                    "lineStyle": {
                        "width": 15,
                        "color": [[1, "#203047"]]
                    }
                },

                "pointer": {
                    "show": True,
                    "length": "65%",
                    "width": 5,
                    "itemStyle": {
                        "color": "#00d4ff"
                    }
                },

                "axisTick": {
                    "show": True,
                    "lineStyle": {
                        "color": "#64748b"
                    }
                },

                "splitLine": {
                    "length": 12,
                    "lineStyle": {
                        "color": "#64748b"
                    }
                },

                "axisLabel": {
                    "color": "#94a3b8",
                    "distance": 22,
                    "fontSize": 11
                },

                "title": {
                    "color": "#94a3b8",
                    "fontSize": 14,
                    "offsetCenter": [0, "75%"]
                },

                "detail": {
                    "valueAnimation": True,
                    "formatter": "{value}%",
                    "fontSize": 36,
                    "color": "#00d4ff",
                    "offsetCenter": [0, "40%"]
                },

                "data": [
                    {
                        "value": round(float(active_rate), 1),
                        "name": "ACTIVE AD RATE"
                    }
                ]
            }
        ]
    }

    st_echarts(
        options=options,
        height="320px",
        key="active_rate_gauge"
    )


# ==========================================
# 2. PLATFORM DISTRIBUTION DONUT
# ==========================================

def platform_donut(labels, values):

    options = {
        "backgroundColor": "#080f1c",
        "animationDuration": 1500,

        "color": [
            "#008cff",
            "#00d4ff",
            "#6366f1",
            "#14b8a6",
            "#a855f7"
        ],

        "tooltip": {
            "trigger": "item",
            "formatter": "{b}: {c} ({d}%)"
        },

        "legend": {
            "bottom": 0,
            "textStyle": {
                "color": "#cbd5e1"
            }
        },

        "series": [
            {
                "type": "pie",
                "radius": ["55%", "80%"],
                "center": ["50%", "45%"],
                "animationType": "scale",

                "itemStyle": {
                    "borderRadius": 8,
                    "borderColor": "#080f1c",
                    "borderWidth": 3
                },

                "label": {
                    "show": True,
                    "color": "#ffffff",
                    "formatter": "{d}%"
                },

                "emphasis": {
                    "scale": True,
                    "scaleSize": 12
                },

                "data": [
                    {
                        "name": str(label),
                        "value": float(value)
                    }
                    for label, value in zip(labels, values)
                ]
            }
        ]
    }

    st_echarts(
        options=options,
        height="350px",
        key="platform_donut"
    )


# ==========================================
# 3. ANIMATED HORIZONTAL BAR CHART
# ==========================================

def animated_bar_chart(labels, values, key="animated_bars"):

    options = {
        "backgroundColor": "#080f1c",
        "animation": True,
        "animationDuration": 1600,
        "animationEasing": "cubicOut",

        "tooltip": {
            "trigger": "axis",
            "axisPointer": {
                "type": "shadow"
            }
        },

        "grid": {
            "left": "5%",
            "right": "12%",
            "top": "5%",
            "bottom": "5%",
            "containLabel": True
        },

        "xAxis": {
            "type": "value",
            "axisLabel": {
                "color": "#94a3b8"
            },
            "splitLine": {
                "lineStyle": {
                    "color": "#17263b"
                }
            }
        },

        "yAxis": {
            "type": "category",
            "inverse": True,
            "data": [str(label) for label in labels],
            "axisLabel": {
                "color": "#e2e8f0"
            }
        },

        "series": [
            {
                "type": "bar",
                "data": [float(value) for value in values],
                "barWidth": 22,

                "label": {
                    "show": True,
                    "position": "right",
                    "color": "#00d4ff"
                },

                "itemStyle": {
                    "borderRadius": [0, 8, 8, 0],
                    "color": {
                        "type": "linear",
                        "x": 0,
                        "y": 0,
                        "x2": 1,
                        "y2": 0,
                        "colorStops": [
                            {
                                "offset": 0,
                                "color": "#0047ff"
                            },
                            {
                                "offset": 1,
                                "color": "#00d4ff"
                            }
                        ]
                    }
                }
            }
        ]
    }

    st_echarts(
        options=options,
        height="350px",
        key=key
    )


# ==========================================
# 4. CAMPAIGN ACTIVITY TIMELINE
# ==========================================

def campaign_timeline(dates, values):

    options = {
        "backgroundColor": "#080f1c",
        "animationDuration": 1800,

        "tooltip": {
            "trigger": "axis"
        },

        "grid": {
            "left": "8%",
            "right": "5%",
            "top": "10%",
            "bottom": "22%",
            "containLabel": True
        },

        "xAxis": {
            "type": "category",
            "data": [str(date) for date in dates],
            "axisLabel": {
                "color": "#94a3b8"
            }
        },

        "yAxis": {
            "type": "value",
            "axisLabel": {
                "color": "#94a3b8"
            },
            "splitLine": {
                "lineStyle": {
                    "color": "#17263b"
                }
            }
        },

        "dataZoom": [
            {
                "type": "inside"
            },
            {
                "type": "slider",
                "height": 20,
                "bottom": 10,
                "textStyle": {
                    "color": "#94a3b8"
                }
            }
        ],

        "series": [
            {
                "type": "line",
                "name": "Advertisements Launched",
                "data": [float(value) for value in values],
                "smooth": False,
                "symbol": "circle",
                "symbolSize": 8,

                "lineStyle": {
                    "width": 3,
                    "color": "#00d4ff",
                    "shadowBlur": 12,
                    "shadowColor": "#008cff"
                },

                "itemStyle": {
                    "color": "#00d4ff"
                },

                "areaStyle": {
                    "color": {
                        "type": "linear",
                        "x": 0,
                        "y": 0,
                        "x2": 0,
                        "y2": 1,
                        "colorStops": [
                            {
                                "offset": 0,
                                "color": "rgba(0,140,255,0.5)"
                            },
                            {
                                "offset": 1,
                                "color": "rgba(0,140,255,0.01)"
                            }
                        ]
                    }
                }
            }
        ]
    }

    st_echarts(
        options=options,
        height="380px",
        key="campaign_timeline"
    )

# ==========================================
# 5. DYNAMIC COCKPIT ANIMATION ENGINE
# ==========================================

import json
import streamlit.components.v1 as components


def st_echarts(options, height="350px", key=None):

    options = dict(options)

    options.update({
        "animation": True,
        "animationDuration": 3000,
        "animationDurationUpdate": 1800,
        "animationEasing": "cubicOut",
        "animationEasingUpdate": "cubicInOut"
    })

    chart_height = int(height.replace("px", ""))

    chart_json = json.dumps(
        options,
        allow_nan=False
    ).replace("<", "\\u003c")

    html = """
    <!DOCTYPE html>
    <html>
    <head>

        <script src="https://cdn.jsdelivr.net/npm/echarts@5.6.0/dist/echarts.min.js"></script>

        <style>

            body {
                margin: 0;
                background: #080f1c;
                font-family: Arial, sans-serif;
            }

            #chart {
                width: 100%;
                height: CHART_HEIGHTpx;
            }

            .toolbar {
                display: flex;
                justify-content: flex-end;
                padding: 8px 12px;
            }

            button {
                background: #101e32;
                color: #00d4ff;
                border: 1px solid #254b70;
                border-radius: 6px;
                padding: 7px 14px;
                cursor: pointer;
                font-size: 11px;
                letter-spacing: 1px;
                transition: all 0.3s;
            }

            button:hover {
                background: #12375a;
                box-shadow: 0 0 15px #008cff66;
            }

        </style>

    </head>

    <body>

        <div class="toolbar">
            <button id="replay">
                REPLAY ANIMATION
            </button>
        </div>

        <div id="chart"></div>

        <script>

            const container =
                document.getElementById("chart");

            const options = CHART_OPTIONS;

            if (typeof echarts === "undefined") {

                container.textContent =
                    "Unable to load ECharts.";

                container.style.color = "white";

            } else {

                const chart = echarts.init(container);

                let timer;

                function playAnimation() {

                    clearTimeout(timer);

                    chart.clear();

                    const initial = JSON.parse(
                        JSON.stringify(options)
                    );

                    const isGauge = initial.series.some(
                        series => series.type === "gauge"
                    );

                    if (isGauge) {

                        initial.animation = false;

                        initial.series.forEach(series => {

                            if (series.type === "gauge") {

                                series.data.forEach(item => {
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

                    }

                }

                const observer =
                    new IntersectionObserver(entries => {

                        entries.forEach(entry => {

                            if (entry.isIntersecting) {

                                playAnimation();

                                observer.disconnect();

                            }

                        });

                    }, {
                        threshold: 0.15
                    });

                observer.observe(container);

                document.getElementById("replay")
                    .addEventListener(
                        "click",
                        playAnimation
                    );

                new ResizeObserver(() => {
                    chart.resize();
                }).observe(container);

            }

        </script>

    </body>
    </html>
    """

    html = html.replace(
        "CHART_HEIGHT",
        str(chart_height)
    ).replace(
        "CHART_OPTIONS",
        chart_json
    )

    components.html(
        html,
        height=chart_height + 50,
        scrolling=False
    )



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

