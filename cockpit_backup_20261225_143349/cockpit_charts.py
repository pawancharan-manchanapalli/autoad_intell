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
