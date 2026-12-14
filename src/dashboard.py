"""
dashboard.py – Build a self-contained interactive HTML dashboard using Plotly.

Reads data/clean/ and outputs/analysis_results.json.
Writes outputs/dashboard.html (plotly.js embedded inline, works offline).
"""

import json, pathlib
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.io as pio

BASE = pathlib.Path(__file__).resolve().parent.parent
CLEAN = BASE / "data" / "clean"
OUT = BASE / "outputs"

# Consistent palette
PAL = {
    "unweighted": "#1b4f72",
    "weighted": "#e67e22",
    "balanced": "#27ae60",
    "female": "#c0392b",
    "male": "#2471a3",
    "gap_fill": "rgba(192,57,43,0.12)",
    "bar_2015": "#aed6f1",
    "bar_latest": "#1b4f72",
    "top": "#c0392b",
    "bottom": "#27ae60",
    "bg": "#f8f9fa",
    "card": "#ffffff",
    "text": "#2c3e50",
    "muted": "#7f8c8d",
}


def build_dashboard():
    with open(OUT / "analysis_results.json", encoding="utf-8") as f:
        R = json.load(f)

    long = pd.read_csv(CLEAN / "neet_long.csv")
    c_long = long[(long["is_aggregate"] == False) & (long["is_outlier"] == False)].copy()

    # --- Data ---
    unwt = pd.DataFrame(R["world_trend"])
    wt = pd.DataFrame(R["world_trend_weighted"])
    bp = pd.DataFrame(R["world_trend_balanced"])
    bp_n = R["balanced_panel_n"]
    gap = pd.DataFrame(R["gender_gap"])
    regions = pd.DataFrame(R["regions"]).sort_values("neet_latest", ascending=True)
    top10 = pd.DataFrame(R["top10"]).sort_values("neet_total", ascending=True)
    bottom10 = pd.DataFrame(R["bottom10"]).sort_values("neet_total", ascending=False)

    bp_2015 = bp[bp["year"] == 2015]["neet_rate"].values[0]
    bp_2020 = bp[bp["year"] == 2020]["neet_rate"].values[0]
    bp_2024 = bp[bp["year"] == 2024]["neet_rate"].values[0]
    gap_2024 = gap[gap["year"] == 2024]["gender_gap"].values[0]

    # Country list for dropdown
    country_list = sorted(c_long[c_long["sex"] == "Total"]["country"].unique())

    # Build per-country traces (hidden by default, toggled by dropdown)
    country_traces = []
    country_buttons = []
    for country_name in country_list:
        csub = c_long[c_long["country"] == country_name]
        for sex, color, dash in [("Total", PAL["unweighted"], "solid"),
                                  ("Female", PAL["female"], "dot"),
                                  ("Male", PAL["male"], "dash")]:
            s = csub[csub["sex"] == sex].sort_values("year")
            country_traces.append(go.Scatter(
                x=s["year"].tolist(), y=s["neet_rate"].tolist(),
                mode="lines+markers", name=f"{sex}",
                line=dict(color=color, dash=dash, width=2),
                marker=dict(size=5),
                visible=False,
                hovertemplate=f"{country_name} ({sex}): %{{y:.1f}}%<extra></extra>",
            ))

    n_traces_per_country = 3
    n_countries = len(country_list)

    # --- KPI cards as HTML ---
    kpi_html = f"""
    <div style="display:flex; gap:16px; flex-wrap:wrap; margin-bottom:24px;">
      <div style="flex:1; min-width:160px; background:{PAL['card']}; border-radius:10px;
           padding:18px 20px; box-shadow:0 2px 8px rgba(0,0,0,0.07); text-align:center;">
        <div style="font-size:13px; color:{PAL['muted']}; text-transform:uppercase; letter-spacing:1px;">NEET 2015</div>
        <div style="font-size:32px; font-weight:700; color:{PAL['text']}; margin:4px 0;">{bp_2015:.1f}%</div>
        <div style="font-size:12px; color:{PAL['muted']};">Balanced panel ({bp_n} countries)</div>
      </div>
      <div style="flex:1; min-width:160px; background:{PAL['card']}; border-radius:10px;
           padding:18px 20px; box-shadow:0 2px 8px rgba(0,0,0,0.07); text-align:center;">
        <div style="font-size:13px; color:{PAL['muted']}; text-transform:uppercase; letter-spacing:1px;">NEET 2020</div>
        <div style="font-size:32px; font-weight:700; color:{PAL['weighted']}; margin:4px 0;">{bp_2020:.1f}%</div>
        <div style="font-size:12px; color:{PAL['muted']};">SDG target year</div>
      </div>
      <div style="flex:1; min-width:160px; background:{PAL['card']}; border-radius:10px;
           padding:18px 20px; box-shadow:0 2px 8px rgba(0,0,0,0.07); text-align:center;">
        <div style="font-size:13px; color:{PAL['muted']}; text-transform:uppercase; letter-spacing:1px;">NEET 2024</div>
        <div style="font-size:32px; font-weight:700; color:{PAL['balanced']}; margin:4px 0;">{bp_2024:.1f}%</div>
        <div style="font-size:12px; color:{PAL['muted']};">{bp_2024 - bp_2015:+.1f} pp vs 2015</div>
      </div>
      <div style="flex:1; min-width:160px; background:{PAL['card']}; border-radius:10px;
           padding:18px 20px; box-shadow:0 2px 8px rgba(0,0,0,0.07); text-align:center;">
        <div style="font-size:13px; color:{PAL['muted']}; text-transform:uppercase; letter-spacing:1px;">Gender gap 2024</div>
        <div style="font-size:32px; font-weight:700; color:{PAL['female']}; margin:4px 0;">{gap_2024:.1f} pp</div>
        <div style="font-size:12px; color:{PAL['muted']};">Female minus Male</div>
      </div>
      <div style="flex:1; min-width:160px; background:{PAL['card']}; border-radius:10px;
           padding:18px 20px; box-shadow:0 2px 8px rgba(0,0,0,0.07); text-align:center;">
        <div style="font-size:13px; color:{PAL['muted']}; text-transform:uppercase; letter-spacing:1px;">SDG 8.6 target</div>
        <div style="font-size:32px; font-weight:700; color:{PAL['top']}; margin:4px 0;">Not met</div>
        <div style="font-size:12px; color:{PAL['muted']};">0.0 pp change by 2020</div>
      </div>
    </div>
    """

    # ===== CHART 1: World trend (3 lines) =====
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(
        x=unwt["year"], y=unwt["neet_rate"], mode="lines+markers+text",
        name="Unweighted mean", line=dict(color=PAL["unweighted"], width=2.5),
        marker=dict(size=6), text=[f"{v:.1f}" for v in unwt["neet_rate"]],
        textposition="top center", textfont=dict(size=9, color=PAL["unweighted"]),
        hovertemplate="Unweighted: %{y:.1f}%<extra></extra>",
    ))
    fig1.add_trace(go.Scatter(
        x=wt["year"], y=wt["neet_rate_weighted"], mode="lines+markers+text",
        name="Pop-weighted mean", line=dict(color=PAL["weighted"], width=2.5),
        marker=dict(size=6, symbol="square"), text=[f"{v:.1f}" for v in wt["neet_rate_weighted"]],
        textposition="bottom center", textfont=dict(size=9, color=PAL["weighted"]),
        hovertemplate="Pop-weighted: %{y:.1f}%<extra></extra>",
    ))
    fig1.add_trace(go.Scatter(
        x=bp["year"], y=bp["neet_rate"], mode="lines+markers+text",
        name=f"Balanced panel ({bp_n} countries)", line=dict(color=PAL["balanced"], width=2.5),
        marker=dict(size=6, symbol="diamond"), text=[f"{v:.1f}" for v in bp["neet_rate"]],
        textposition="top center", textfont=dict(size=9, color=PAL["balanced"]),
        hovertemplate=f"Balanced ({bp_n}): %{{y:.1f}}%<extra></extra>",
    ))
    fig1.add_vline(x=2020, line_dash="dash", line_color="grey", opacity=0.5,
                   annotation_text="SDG 2020 target", annotation_position="top left",
                   annotation_font_size=10, annotation_font_color="grey")
    fig1.update_layout(
        title="Global Youth NEET Rate (15-24), 2015-2024",
        yaxis_title="NEET Rate (%)", xaxis_title="Year",
        yaxis_ticksuffix="%", yaxis_dtick=5,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
        margin=dict(l=50, r=20, t=60, b=40), height=420,
        plot_bgcolor="white", paper_bgcolor=PAL["bg"],
    )

    # ===== CHART 2: Gender gap =====
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=gap["year"], y=gap["neet_female"], mode="lines+markers",
        name="Female", line=dict(color=PAL["female"], width=2.5), marker=dict(size=6),
        hovertemplate="Female: %{y:.1f}%<extra></extra>",
    ))
    fig2.add_trace(go.Scatter(
        x=gap["year"], y=gap["neet_male"], mode="lines+markers",
        name="Male", line=dict(color=PAL["male"], width=2.5), marker=dict(size=6, symbol="square"),
        hovertemplate="Male: %{y:.1f}%<extra></extra>",
    ))
    fig2.add_trace(go.Scatter(
        x=list(gap["year"]) + list(gap["year"][::-1]),
        y=list(gap["neet_female"]) + list(gap["neet_male"][::-1]),
        fill="toself", fillcolor=PAL["gap_fill"], line=dict(color="rgba(0,0,0,0)"),
        name="Gender gap", showlegend=True, hoverinfo="skip",
    ))
    fig2.update_layout(
        title="Youth NEET by Sex - Global, 2015-2024",
        yaxis_title="NEET Rate (%)", xaxis_title="Year",
        yaxis_ticksuffix="%", yaxis_dtick=5,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
        margin=dict(l=50, r=20, t=60, b=40), height=380,
        plot_bgcolor="white", paper_bgcolor=PAL["bg"],
    )

    # ===== CHART 3: Regions =====
    fig3 = go.Figure()
    fig3.add_trace(go.Bar(
        y=regions["region_name"], x=regions["neet_2015"], orientation="h",
        name="2015", marker_color=PAL["bar_2015"],
        text=[f"{v:.1f}%" if pd.notna(v) else "" for v in regions["neet_2015"]],
        textposition="outside", textfont=dict(size=10),
        hovertemplate="%{y}: %{x:.1f}% (2015)<extra></extra>",
    ))
    fig3.add_trace(go.Bar(
        y=regions["region_name"], x=regions["neet_latest"], orientation="h",
        name="Latest (2024)", marker_color=PAL["bar_latest"],
        text=[f"{v:.1f}%" for v in regions["neet_latest"]],
        textposition="outside", textfont=dict(size=10),
        hovertemplate="%{y}: %{x:.1f}% (latest)<extra></extra>",
    ))
    fig3.update_layout(
        title="Youth NEET by World Bank Region: 2015 vs Latest (pop-weighted)",
        xaxis_title="NEET Rate (%)", xaxis_ticksuffix="%", xaxis_dtick=5,
        barmode="group", bargap=0.25,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
        margin=dict(l=200, r=60, t=60, b=40), height=380,
        plot_bgcolor="white", paper_bgcolor=PAL["bg"],
    )

    # ===== CHART 4: Country explorer (dropdown) =====
    fig4 = go.Figure()
    for t in country_traces:
        fig4.add_trace(t)

    # Build dropdown buttons
    for i, country_name in enumerate(country_list):
        visibility = [False] * (n_countries * n_traces_per_country)
        for j in range(n_traces_per_country):
            visibility[i * n_traces_per_country + j] = True
        country_buttons.append(dict(
            label=country_name,
            method="update",
            args=[{"visible": visibility},
                  {"title": f"NEET Trend: {country_name}"}],
        ))

    # Show first country by default
    for j in range(n_traces_per_country):
        fig4.data[j].visible = True

    fig4.update_layout(
        title=f"NEET Trend: {country_list[0]}",
        yaxis_title="NEET Rate (%)", xaxis_title="Year",
        yaxis_ticksuffix="%", yaxis_dtick=5,
        updatemenus=[dict(
            buttons=country_buttons, direction="down", showactive=True,
            x=0.0, xanchor="left", y=1.18, yanchor="top",
            bgcolor="white", bordercolor="#ccc",
        )],
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
        margin=dict(l=50, r=20, t=80, b=40), height=400,
        plot_bgcolor="white", paper_bgcolor=PAL["bg"],
    )

    # ===== CHART 5: Top 10 / Bottom 10 =====
    top_labels = [f"{r['country']} ({int(r['year'])})" for _, r in top10.iterrows()]
    bot_labels = [f"{r['country']} ({int(r['year'])})" for _, r in bottom10.iterrows()]

    fig5 = make_subplots(rows=1, cols=2, subplot_titles=("Top 10 Highest NEET (2020+)", "Top 10 Lowest NEET (2020+)"),
                         horizontal_spacing=0.15)
    fig5.add_trace(go.Bar(
        y=top_labels, x=top10["neet_total"].values, orientation="h",
        marker_color=PAL["top"],
        text=[f"{v:.1f}%" for v in top10["neet_total"]],
        textposition="outside", textfont=dict(size=9),
        hovertemplate="%{y}: %{x:.1f}%<extra></extra>",
        showlegend=False,
    ), row=1, col=1)
    fig5.add_trace(go.Bar(
        y=bot_labels, x=bottom10["neet_total"].values, orientation="h",
        marker_color=PAL["bottom"],
        text=[f"{v:.1f}%" for v in bottom10["neet_total"]],
        textposition="outside", textfont=dict(size=9),
        hovertemplate="%{y}: %{x:.1f}%<extra></extra>",
        showlegend=False,
    ), row=1, col=2)
    fig5.update_xaxes(ticksuffix="%", dtick=10, row=1, col=1)
    fig5.update_xaxes(ticksuffix="%", dtick=2, row=1, col=2)
    fig5.update_layout(
        margin=dict(l=180, r=60, t=50, b=30), height=400,
        plot_bgcolor="white", paper_bgcolor=PAL["bg"],
    )

    # ===== Assemble HTML =====
    chart1_html = pio.to_html(fig1, full_html=False, include_plotlyjs=False)
    chart2_html = pio.to_html(fig2, full_html=False, include_plotlyjs=False)
    chart3_html = pio.to_html(fig3, full_html=False, include_plotlyjs=False)
    chart4_html = pio.to_html(fig4, full_html=False, include_plotlyjs=False)
    chart5_html = pio.to_html(fig5, full_html=False, include_plotlyjs=False)

    # Embed plotly.js inline from the installed package
    import plotly
    plotly_js_path = pathlib.Path(plotly.__file__).parent / "package_data" / "plotly.min.js"
    plotly_js_code = plotly_js_path.read_text(encoding="utf-8")
    plotly_script = f'<script type="text/javascript">{plotly_js_code}</script>'

    footer_html = f"""
    <div style="margin-top:32px; padding:20px 24px; background:{PAL['card']}; border-radius:10px;
         box-shadow:0 2px 8px rgba(0,0,0,0.05); font-size:13px; color:{PAL['muted']}; line-height:1.7;">
      <strong style="color:{PAL['text']};">Methods & Caveats</strong><br>
      Data: World Bank WDI via API v2 (indicators SL.UEM.NEET.ZS / .FE.ZS / .MA.ZS; SP.POP.TOTL for weights).<br>
      Balanced panel: {bp_n} countries with Total NEET data for every year 2015-2024. This panel skews toward
      upper-middle and high-income countries with better statistical capacity; low-income countries are under-represented.<br>
      Population weights use total population (SP.POP.TOTL) as a proxy; no standalone 15-24 population indicator is available in WDI.<br>
      Outliers excluded: 8 country-years with NEET rate &gt; 50% (Belarus 2024, Niger 2017, Afghanistan 2020, Kiribati 2019-2020,
      Djibouti 2017, Somalia 2022, Nauru 2024). These remain in the underlying CSV files with <code>is_outlier=True</code>.<br>
      Built for ISS Internship Cycle 1 | SDG 8.6.1 analysis.
    </div>
    """

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SDG 8.6.1 - Youth NEET Dashboard</title>
{plotly_script}
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    background: {PAL['bg']}; color: {PAL['text']};
    padding: 24px; max-width: 1200px; margin: 0 auto;
  }}
  h1 {{ font-size: 26px; font-weight: 700; margin-bottom: 4px; }}
  .subtitle {{ font-size: 14px; color: {PAL['muted']}; margin-bottom: 24px; }}
  .chart-container {{
    background: {PAL['card']}; border-radius: 10px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.07);
    padding: 12px 16px; margin-bottom: 20px;
  }}
  @media (max-width: 700px) {{
    body {{ padding: 12px; }}
    h1 {{ font-size: 20px; }}
  }}
</style>
</head>
<body>

<h1>SDG 8.6.1 &ndash; Youth NEET (15&ndash;24), 2015&ndash;2024</h1>
<div class="subtitle">Source: World Bank World Development Indicators / ILO modeled estimates &nbsp;|&nbsp; Balanced panel of {bp_n} countries</div>

{kpi_html}

<div class="chart-container">{chart1_html}</div>
<div class="chart-container">{chart2_html}</div>
<div class="chart-container">{chart3_html}</div>
<div class="chart-container">{chart4_html}</div>
<div class="chart-container">{chart5_html}</div>

{footer_html}

</body>
</html>"""

    out_path = OUT / "dashboard.html"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Dashboard written: {out_path}")
    print(f"  ({len(html) / 1024:.0f} KB, {n_countries} countries in dropdown)")


if __name__ == "__main__":
    build_dashboard()
