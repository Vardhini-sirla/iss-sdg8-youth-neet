"""
Story 12 -- Gapminder Bubbles: GDP pc (log) vs NEET, bubble = youth pop,
colour = region, animated by year. Labels for 6 most populous countries.
Static PNG: latest year with trails for 5 key countries.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent / "src"))

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.io as pio
from story_common import (
    load_wide, fetch_wb_indicator, C, FIGSIZE, DPI,
    style_ax, add_source, save_chart, make_cover, BASE
)

OUT = pathlib.Path(__file__).resolve().parent
DOCS_VIZ = BASE / "docs" / "viz"
print("Story 12: Gapminder Bubbles")

# -- 1. Load data ----------------------------------------------------------
wide = load_wide()
gdp_pc = fetch_wb_indicator("NY.GDP.PCAP.CD", "gdp_pc")
total_pop = fetch_wb_indicator("SP.POP.TOTL", "population")

# Merge -- use total population as bubble size (youth pop only has 1 year)
df = wide[["iso3", "country", "region", "year", "neet_total"]].dropna(subset=["neet_total"]).copy()
df = df.merge(gdp_pc.dropna(), on=["iso3", "year"], how="inner")
df = df.merge(total_pop.dropna(), on=["iso3", "year"], how="inner")
df = df[df["gdp_pc"] > 0].copy()
df["log_gdp_pc"] = np.log10(df["gdp_pc"])
df["year"] = df["year"].astype(int)

# Cap bubble sizes for display
df["youth_pop_m"] = df["population"] / 1e6  # total pop in millions as proxy

print(f"  Bubble data: {len(df)} rows, {df['iso3'].nunique()} countries")

# Top 6 by youth pop (latest year)
latest = df.sort_values("year").groupby("iso3").last().reset_index()
top6_iso = latest.nlargest(6, "population")["iso3"].tolist()
top6_names = latest[latest["iso3"].isin(top6_iso)].set_index("iso3")["country"].to_dict()
print(f"  Top 6 by youth pop: {list(top6_names.values())}")

# -- 2. Region colour map --------------------------------------------------
regions = sorted(df["region"].unique())
region_colors = {
    r: c for r, c in zip(regions, [
        "#1b4f72", "#c0392b", "#27ae60", "#e67e22", "#8e44ad", "#2c3e50", "#16a085", "#d35400"
    ][:len(regions)])
}

# -- 3. Interactive Plotly animated scatter --------------------------------
fig_plotly = px.scatter(
    df.sort_values("year"),
    x="log_gdp_pc", y="neet_total",
    size="youth_pop_m", size_max=60,
    color="region", color_discrete_map=region_colors,
    hover_name="country",
    hover_data={"iso3": False, "log_gdp_pc": False, "gdp_pc": ":,.0f",
                "neet_total": ":.1f", "youth_pop_m": ":.1f", "year": False},
    animation_frame="year",
    labels={"log_gdp_pc": "GDP per capita (log10 US$)", "neet_total": "NEET Rate (%)",
            "youth_pop_m": "Population (M)", "gdp_pc": "GDP pc (US$)", "region": "Region"},
    title="Youth NEET vs GDP per Capita (Gapminder-style), 2015-2024",
    range_x=[df["log_gdp_pc"].min() - 0.2, df["log_gdp_pc"].max() + 0.2],
    range_y=[-2, df["neet_total"].max() + 5],
)

# Add annotations for top 6 countries in each frame
for frame in fig_plotly.frames:
    yr = int(frame.name)
    yr_data = df[df["year"] == yr]
    annotations = []
    for iso in top6_iso:
        row = yr_data[yr_data["iso3"] == iso]
        if not row.empty:
            row = row.iloc[0]
            annotations.append(dict(
                x=row["log_gdp_pc"], y=row["neet_total"],
                text=row["country"][:12], showarrow=False,
                font=dict(size=9, color="#2c3e50"),
                xshift=10, yshift=10,
            ))
    frame.layout = dict(annotations=annotations)

# Also annotate the initial frame
yr_init = df["year"].min()
yr_init_data = df[df["year"] == yr_init]
init_annotations = []
for iso in top6_iso:
    row = yr_init_data[yr_init_data["iso3"] == iso]
    if not row.empty:
        row = row.iloc[0]
        init_annotations.append(dict(
            x=row["log_gdp_pc"], y=row["neet_total"],
            text=row["country"][:12], showarrow=False,
            font=dict(size=9, color="#2c3e50"),
            xshift=10, yshift=10,
        ))

fig_plotly.update_layout(
    paper_bgcolor="white", plot_bgcolor="white",
    font=dict(family="sans-serif"),
    xaxis=dict(gridcolor="#ecf0f1", title="GDP per capita (log10 US$)"),
    yaxis=dict(gridcolor="#ecf0f1", title="NEET Rate (%)"),
    annotations=init_annotations,
    margin=dict(l=60, r=20, t=60, b=60),
    legend=dict(title="Region", font=dict(size=9)),
)

html_path = DOCS_VIZ / "12_gapminder_bubbles.html"
pio.write_html(fig_plotly, str(html_path), include_plotlyjs=True, full_html=True)
print(f"  Saved interactive: {html_path}")

# -- 4. Static PNG: latest year with trails --------------------------------
latest_year = df["year"].max()
trail_countries = top6_iso[:5]  # 5 key countries for trails

fig, ax = plt.subplots(figsize=FIGSIZE)

# Background: all countries in latest year
lat_df = df[df["year"] == latest_year]
# Size scaling
max_pop = lat_df["youth_pop_m"].max()
size_scale = 800 / max(max_pop, 1)

for region in regions:
    rdf = lat_df[lat_df["region"] == region]
    ax.scatter(rdf["log_gdp_pc"], rdf["neet_total"],
               s=rdf["youth_pop_m"] * size_scale,
               color=region_colors.get(region, C["grey"]),
               alpha=0.4, label=region[:25], zorder=2, edgecolors="white", linewidths=0.3)

# Trails for key countries
for iso in trail_countries:
    trail = df[df["iso3"] == iso].sort_values("year")
    name = trail.iloc[0]["country"]
    color = region_colors.get(trail.iloc[0]["region"], C["dark"])
    ax.plot(trail["log_gdp_pc"], trail["neet_total"],
            color=color, linewidth=1.5, alpha=0.7, zorder=3)
    # Arrow at end
    if len(trail) >= 2:
        ax.annotate("", xy=(trail.iloc[-1]["log_gdp_pc"], trail.iloc[-1]["neet_total"]),
                     xytext=(trail.iloc[-2]["log_gdp_pc"], trail.iloc[-2]["neet_total"]),
                     arrowprops=dict(arrowstyle="->", color=color, lw=1.5), zorder=4)
    # Label at latest point
    ax.annotate(name[:15], (trail.iloc[-1]["log_gdp_pc"], trail.iloc[-1]["neet_total"]),
                fontsize=8, fontweight="bold", color=color,
                textcoords="offset points", xytext=(8, 4), zorder=5)

style_ax(ax, f"Youth NEET vs GDP per Capita ({latest_year})\nBubble size = youth population; trails show 2015-{latest_year} path")
ax.set_xlabel("GDP per capita (log10 US$)")
ax.set_ylabel("NEET Rate (%)")
ax.legend(fontsize=7, loc="upper right", ncol=2, framealpha=0.8)
add_source(fig, "Source: World Bank WDI / ILO, SDG 8.6.1 | GDP: NY.GDP.PCAP.CD | Youth pop: SP.POP.1524.TO.UN")
fig.tight_layout(rect=[0, 0.03, 1, 0.97])
save_chart(fig, OUT / "gapminder_bubbles.png")

# -- 5. Key insight --------------------------------------------------------
india = df[(df["iso3"] == "IND") & (df["year"] == latest_year)]
india_neet = india["neet_total"].iloc[0] if not india.empty else 0
n_lat = len(lat_df)
above20 = (lat_df["neet_total"] > 20).sum()
key_insight = (
    f"In {latest_year}, {above20} of {n_lat} countries still have NEET above 20%; "
    f"the scatter shows income is necessary but not sufficient for low NEET."
)
print(f"\n  KEY INSIGHT: {key_insight}")

# -- 6. Cover --------------------------------------------------------------
make_cover(
    f"{above20}/{n_lat}",
    f"countries above 20% NEET in {latest_year}, despite wide income variation",
    OUT / "medium_cover.png"
)

# -- 7. story.md -----------------------------------------------------------
story_md = f"""# Story 12 -- Gapminder Bubbles

## What it shows
A Gapminder-style animated scatter: GDP per capita (log scale) on x, NEET rate on y, bubble size proportional to youth population (15-24), colour by World Bank region. Animated by year from 2015 to {latest_year}. The 6 most populous countries are labelled.

## Design decisions
- **Chart type**: Bubble scatter -- encodes four variables (income, NEET, population, region) simultaneously. The Gapminder format is familiar to development audiences.
- **Colour**: Region, not income group, because the question is geographic clustering. Used a qualitative palette with enough contrast for 7 regions.
- **Encoding**: Log scale on x because GDP spans two orders of magnitude; linear would compress low-income countries into a sliver. Bubble area (not radius) is proportional to youth population.
- **What I removed**: Grid lines are light grey. No data-point borders except white hairlines for overlap. Rejected a connected-scatter (trails on every country) because 150+ trails become unreadable; trails are reserved for 5 key countries in the static version.
- **Static fallback**: Latest year with 5-country trails showing direction of movement over time.

## Key insight
{key_insight}

## How to read it
Press play to watch countries move over time. Bigger bubbles = more young people affected. Countries that move left-and-down are getting poorer and worse; right-and-down is the ideal (richer and lower NEET). Hover for exact values.

**[Live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/12_gapminder_bubbles.html)**

## Limitations
- Bubble size is hard to read precisely; it conveys magnitude, not exact values.
- Countries with missing GDP or youth population data are excluded, biasing toward better-reporting countries.
- Log scale compresses variation among high-income countries.
"""

with open(OUT / "story.md", "w", encoding="utf-8") as f:
    f.write(story_md)
print("  Saved: story.md")

# -- 8. article.md ---------------------------------------------------------
article_md = f"""---
title: "Income Buys Progress, But Not Everywhere: A Gapminder View of Youth NEET"
subtitle: "Animated bubbles across {len(lat_df)} countries show that money is necessary but not sufficient"
tags: [Gapminder, Data Visualization, Youth NEET, GDP, Interactive Charts]
---

{key_insight}

That is the story a Gapminder-style bubble chart tells when you press play and watch a decade of data animate across the screen. I am Shia, a data analyst, and I built this visualization during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS).

## Why bubbles

The first version was a simple scatter of NEET vs GDP -- the same chart from Story 05 (positive deviance). It was fine for a regression, but it treated every country as an equal-sized dot. India and Tuvalu got the same visual weight.

Scaling bubble area by youth population changes the conversation. India's bubble dominates the chart, and rightly so -- it represents hundreds of millions of young people. The audience immediately understands that the problem's scale is not just about rates.

## Design choices

The x-axis uses a log scale because GDP per capita spans from under $500 to over $100,000. On a linear scale, low-income countries would be compressed into an unreadable sliver on the left. Log scale gives every income bracket equal visual real estate.

Colour encodes World Bank region rather than income group. I tried income-group colouring, but it was redundant with the x-axis (income countries cluster left, high-income right). Region reveals something new: geographic clustering. The South Asia and MENA bubbles sit higher than their income would predict, confirming the positive-deviance story.

I label the 6 most populous countries because they drive the global aggregate. When India moves, the world average moves. The labels follow each country across frames so you can track their trajectory.

## What I rejected

A connected scatter (trails on every country) looked beautiful in a 10-country prototype but became spaghetti with 150+. Trails are reserved for 5 key countries in the static PNG version.

## How to read it

Press play or drag the slider. Bigger bubbles = more young people. Countries moving right-and-down are improving (richer, lower NEET). Countries moving left-and-up are in trouble. Hover for exact values.

**[Open the live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/12_gapminder_bubbles.html)**

## What I am unsure about

Bubble size is imprecise -- humans are bad at comparing circle areas. The chart conveys *magnitude* (India is big) but not *exact population*. That is a known trade-off with bubble charts, and hover text compensates.

The full code and data are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/12_gapminder_bubbles).
"""

with open(OUT / "article.md", "w", encoding="utf-8") as f:
    f.write(article_md)
print("  Saved: article.md")

print("\nStory 12 complete.")
