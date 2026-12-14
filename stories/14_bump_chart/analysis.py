"""
Story 14 -- Bump Chart: World Bank regions ranked by population-weighted NEET
each year. Direct labels, highlight biggest rank change.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent / "src"))

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.io as pio
from story_common import (
    load_wide, fetch_wb_indicator, C, FIGSIZE, DPI,
    style_ax, add_source, save_chart, make_cover, BASE
)

OUT = pathlib.Path(__file__).resolve().parent
DOCS_VIZ = BASE / "docs" / "viz"
print("Story 14: Bump Chart")

# -- 1. Load data ----------------------------------------------------------
wide = load_wide()
pop = fetch_wb_indicator("SP.POP.TOTL", "population")

# Merge population
df = wide[["iso3", "region", "year", "neet_total"]].dropna(subset=["neet_total"]).copy()
pop_yr = pop.dropna()
df = df.merge(pop_yr, on=["iso3", "year"], how="left")
df = df.dropna(subset=["population"])

# Pop-weighted average NEET by region-year
def pop_weighted_mean(g):
    return np.average(g["neet_total"], weights=g["population"])

region_yr = df.groupby(["region", "year"]).apply(pop_weighted_mean, include_groups=False).reset_index(name="pw_neet")
region_yr = region_yr[region_yr["region"] != ""]

# Rank within each year (1 = highest NEET)
region_yr["rank"] = region_yr.groupby("year")["pw_neet"].rank(ascending=False).astype(int)

years = sorted(region_yr["year"].unique())
regions = sorted(region_yr["region"].unique())
n_regions = len(regions)
print(f"  Regions: {n_regions}, years: {years[0]}-{years[-1]}")

# -- 2. Identify biggest rank change --------------------------------------
first_year = years[0]
last_year = years[-1]
rank_first = region_yr[region_yr["year"] == first_year].set_index("region")["rank"]
rank_last = region_yr[region_yr["year"] == last_year].set_index("region")["rank"]
rank_change = (rank_first - rank_last).abs()
biggest_mover = rank_change.idxmax() if not rank_change.empty else regions[0]
biggest_change = int(rank_change.max()) if not rank_change.empty else 0
print(f"  Biggest rank change: {biggest_mover} ({biggest_change} positions)")

# -- 3. Region colours -----------------------------------------------------
region_palette = [
    "#1b4f72", "#c0392b", "#27ae60", "#e67e22", "#8e44ad", "#2c3e50", "#16a085", "#d35400"
]
region_colors = {r: region_palette[i % len(region_palette)] for i, r in enumerate(regions)}
# Override: biggest mover gets accent
highlight_color = C["accent"]

# -- 4. Static bump chart --------------------------------------------------
fig, ax = plt.subplots(figsize=FIGSIZE)

for region in regions:
    rd = region_yr[region_yr["region"] == region].sort_values("year")
    is_highlight = region == biggest_mover
    color = highlight_color if is_highlight else region_colors[region]
    lw = 3.5 if is_highlight else 2
    alpha = 1.0 if is_highlight else 0.6
    zorder = 5 if is_highlight else 2

    ax.plot(rd["year"], rd["rank"], color=color, linewidth=lw, alpha=alpha,
            marker="o", markersize=8 if is_highlight else 5, zorder=zorder)

    # Labels at both ends
    if not rd.empty:
        first = rd.iloc[0]
        last = rd.iloc[-1]
        # Left label
        ax.text(first["year"] - 0.3, first["rank"],
                f"{region[:28]}  ({first['pw_neet']:.1f}%)",
                va="center", ha="right", fontsize=7.5,
                fontweight="bold" if is_highlight else "normal",
                color=color)
        # Right label
        ax.text(last["year"] + 0.3, last["rank"],
                f"{region[:28]}  ({last['pw_neet']:.1f}%)",
                va="center", ha="left", fontsize=7.5,
                fontweight="bold" if is_highlight else "normal",
                color=color)

ax.set_yticks(range(1, n_regions + 1))
ax.set_yticklabels([f"#{i}" for i in range(1, n_regions + 1)], fontsize=9)
ax.invert_yaxis()
ax.set_xlim(years[0] - 2, years[-1] + 2)
ax.set_xticks(years)
ax.set_xticklabels([str(y) for y in years], fontsize=9)

style_ax(ax, f"Regional NEET Rankings Over Time (Pop-Weighted)\n{biggest_mover} highlighted: biggest rank shift ({biggest_change} positions)")
ax.set_ylabel("Rank (1 = highest NEET)")
ax.set_xlabel("Year")
ax.grid(axis="y", color=C["grid"], linewidth=0.5, alpha=0.5)
add_source(fig)
fig.tight_layout(rect=[0, 0.03, 1, 0.97])
save_chart(fig, OUT / "bump_chart.png")

# -- 5. Interactive Plotly bump chart --------------------------------------
fig_plotly = go.Figure()

for region in regions:
    rd = region_yr[region_yr["region"] == region].sort_values("year")
    is_highlight = region == biggest_mover
    color = highlight_color if is_highlight else region_colors[region]
    fig_plotly.add_trace(go.Scatter(
        x=rd["year"], y=rd["rank"],
        mode="lines+markers",
        name=region[:30],
        line=dict(color=color, width=4 if is_highlight else 2),
        marker=dict(size=10 if is_highlight else 6),
        hovertemplate=f"<b>{region}</b><br>Year: %{{x}}<br>Rank: %{{y}}<br>NEET: %{{customdata:.1f}}%<extra></extra>",
        customdata=rd["pw_neet"],
    ))

fig_plotly.update_layout(
    title=f"Regional NEET Rankings Over Time (Pop-Weighted)<br><sub>{biggest_mover} highlighted</sub>",
    yaxis=dict(autorange="reversed", title="Rank (1 = highest NEET)", dtick=1),
    xaxis=dict(title="Year", dtick=1),
    paper_bgcolor="white", plot_bgcolor="white",
    font=dict(family="sans-serif"),
    legend=dict(font=dict(size=9)),
    margin=dict(l=60, r=20, t=80, b=40),
    yaxis_gridcolor="#ecf0f1",
)

html_path = DOCS_VIZ / "14_bump_chart.html"
pio.write_html(fig_plotly, str(html_path), include_plotlyjs=True, full_html=True)
print(f"  Saved interactive: {html_path}")

# -- 6. Key insight --------------------------------------------------------
bm_first_neet = region_yr[(region_yr["region"] == biggest_mover) & (region_yr["year"] == first_year)]["pw_neet"].iloc[0]
bm_last_neet = region_yr[(region_yr["region"] == biggest_mover) & (region_yr["year"] == last_year)]["pw_neet"].iloc[0]
key_insight = (
    f"{biggest_mover} shifted {biggest_change} rank positions from {first_year} to {last_year} "
    f"(NEET {bm_first_neet:.1f}% -> {bm_last_neet:.1f}%), the largest regional reshuffle in a decade."
)
print(f"\n  KEY INSIGHT: {key_insight}")

# -- 7. Cover --------------------------------------------------------------
make_cover(
    f"{biggest_change} ranks",
    f"{biggest_mover}: largest regional rank shift in youth NEET",
    OUT / "medium_cover.png"
)

# -- 8. story.md -----------------------------------------------------------
story_md = f"""# Story 14 -- Bump Chart

## What it shows
World Bank regions ranked by population-weighted NEET each year from {first_year} to {last_year}. Lines connect each region's rank over time; direct labels at both ends show the region name and NEET rate. The region with the biggest rank change ({biggest_mover}) is highlighted.

## Design decisions
- **Chart type**: Bump chart -- the best format for showing how rankings change over time. It answers "who moved?" at a glance, which a line chart of rates cannot.
- **Colour**: One colour per region, with the biggest mover in accent orange. Other regions are muted to avoid a rainbow effect. I rejected a single-colour scheme because distinguishing 7 overlapping lines requires colour.
- **Encoding**: y-axis is rank (inverted: 1 = highest NEET at top). Direct labels at both ends eliminate the need for a separate legend.
- **What I removed**: The rate values are in the labels, not on the y-axis. Grid lines are horizontal only (to aid rank reading). No data-point values on the lines -- hover provides them in the interactive version.

## Key insight
{key_insight}

## How to read it
Each line is a region. The y-axis shows rank (1 = highest NEET). Lines that cross indicate a rank swap. The highlighted region moved the most. Labels at left and right show the starting and ending NEET rates.

**[Live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/14_bump_chart.html)**

## Limitations
- Population-weighted averages are sensitive to large countries (e.g., India dominates South Asia).
- Rank changes can be driven by small rate changes if regions are close together.
- Some regions have few countries with data, making the weighted average volatile.
"""

with open(OUT / "story.md", "w", encoding="utf-8") as f:
    f.write(story_md)
print("  Saved: story.md")

# -- 9. article.md ---------------------------------------------------------
article_md = f"""---
title: "Who Moved? A Bump Chart of Regional NEET Rankings Over a Decade"
subtitle: "{biggest_mover} shifted {biggest_change} positions -- the biggest reshuffle in youth NEET rankings"
tags: [Bump Chart, Data Visualization, Regional Rankings, Youth NEET, SDG 8]
---

{key_insight}

Rankings tell a different story from rates. A region can improve its NEET rate and still fall in rank if others improve faster. I am Shia, a data analyst, and I built this bump chart during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS).

## Why a bump chart

The first version was a grouped bar chart: each region's population-weighted NEET rate, one cluster per year. It showed rates accurately but buried the ranking story. You had to visually sort seven bars in each cluster to figure out who was first.

A bump chart eliminates that cognitive work. The y-axis *is* the rank. When lines cross, you see it immediately. The highlighted region draws the eye to the biggest story.

## Design choices

Colour distinguishes regions, but I deliberately muted all lines except the biggest mover. Seven saturated colours competing for attention would produce a rainbow chart -- colourful but directionless. The muted palette lets the reader see the overall pattern (stability or chaos) while the highlight answers the first question: who moved most?

Direct labels at both ends replace a separate legend. Each label includes the region name and its NEET rate, so the reader gets both the ranking and the magnitude without hovering or cross-referencing.

The y-axis is inverted (rank 1 at top) because "highest NEET" is the most concerning position, and placing it at the top matches the intuition that "top of the chart = most important."

## What I rejected

A slope chart (only start and end years) was simpler but hid the mid-decade dynamics -- particularly the COVID-era reshuffling. The bump chart preserves the year-by-year movement.

## How to read it

Each line is a region. Where lines cross, ranks swap. The orange line is the biggest mover. Labels at left and right show starting and ending NEET rates.

**[Open the live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/14_bump_chart.html)** -- hover for the exact rate in any year.

## What I am unsure about

Population weighting means India dominates South Asia and Nigeria dominates Sub-Saharan Africa. A single country's movement can reshuffle regional ranks. The chart is honest about this (it shows what it shows), but the reader should know that "South Asia improved" may really mean "India improved."

The full code and data are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/14_bump_chart).
"""

with open(OUT / "article.md", "w", encoding="utf-8") as f:
    f.write(article_md)
print("  Saved: article.md")

print("\nStory 14 complete.")
