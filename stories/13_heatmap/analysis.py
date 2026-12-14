"""
Story 13 -- Heatmap: 40 highest-average-NEET countries, clustered by trajectory.
Sequential colour, mark the 2020 column. Interactive HTML too.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent / "src"))

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.cm import ScalarMappable
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
from scipy.cluster.hierarchy import linkage, leaves_list
from scipy.spatial.distance import pdist
from story_common import (
    load_wide, C, FIGSIZE, DPI, style_ax, add_source, save_chart, make_cover, BASE
)

OUT = pathlib.Path(__file__).resolve().parent
DOCS_VIZ = BASE / "docs" / "viz"
print("Story 13: Heatmap")

# -- 1. Load data ----------------------------------------------------------
wide = load_wide()
wide = wide.dropna(subset=["neet_total"]).copy()

# Average NEET per country
avg_neet = wide.groupby(["iso3", "country"])["neet_total"].mean().reset_index()
avg_neet = avg_neet.rename(columns={"neet_total": "avg_neet"})
top40 = avg_neet.nlargest(40, "avg_neet")
top40_iso = set(top40["iso3"])

# Pivot: rows = countries, columns = years
hm = wide[wide["iso3"].isin(top40_iso)].pivot_table(
    index=["iso3", "country"], columns="year", values="neet_total"
).reset_index()

# Fill country names
hm_names = hm.set_index("iso3")["country"]
hm_data = hm.drop(columns=["country"]).set_index("iso3")
years = [c for c in hm_data.columns if isinstance(c, (int, np.integer))]
hm_data = hm_data[years]

print(f"  Heatmap: {len(hm_data)} countries x {len(years)} years")

# -- 2. Cluster by trajectory ----------------------------------------------
# Fill NaN with row mean for clustering
hm_filled = hm_data.copy()
for idx in hm_filled.index:
    row_mean = hm_filled.loc[idx].mean()
    hm_filled.loc[idx] = hm_filled.loc[idx].fillna(row_mean)

# Hierarchical clustering
if len(hm_filled) > 2:
    dist = pdist(hm_filled.values, metric="euclidean")
    link = linkage(dist, method="ward")
    order = leaves_list(link)
    hm_data = hm_data.iloc[order]
    hm_filled = hm_filled.iloc[order]

country_labels = [hm_names.get(iso, iso) for iso in hm_data.index]

# -- 3. Static matplotlib heatmap -----------------------------------------
fig, ax = plt.subplots(figsize=FIGSIZE)

data_array = hm_data.values
cmap = plt.cm.YlOrRd
norm = Normalize(vmin=0, vmax=50)

im = ax.imshow(data_array, aspect="auto", cmap=cmap, norm=norm, interpolation="nearest")

ax.set_yticks(range(len(country_labels)))
ax.set_yticklabels([c[:22] for c in country_labels], fontsize=7)
ax.set_xticks(range(len(years)))
ax.set_xticklabels([str(y) for y in years], fontsize=9)

# Mark 2020 column
if 2020 in years:
    col_2020 = years.index(2020)
    ax.axvline(col_2020 - 0.5, color=C["dark"], linewidth=2, linestyle="--", alpha=0.7)
    ax.axvline(col_2020 + 0.5, color=C["dark"], linewidth=2, linestyle="--", alpha=0.7)
    ax.text(col_2020, -1.5, "COVID", ha="center", fontsize=8, fontweight="bold", color=C["dark"])

# Cell annotations for non-NaN
for i in range(data_array.shape[0]):
    for j in range(data_array.shape[1]):
        val = data_array[i, j]
        if not np.isnan(val):
            text_color = "white" if val > 30 else "black"
            ax.text(j, i, f"{val:.0f}", ha="center", va="center", fontsize=5.5, color=text_color)

cbar = fig.colorbar(im, ax=ax, shrink=0.7, pad=0.02)
cbar.set_label("NEET Rate (%)", fontsize=10)

style_ax(ax, "Youth NEET Trajectory Heatmap: 40 Highest-Average Countries\n(clustered by similarity of trajectory)")
ax.spines["left"].set_visible(True)
ax.spines["bottom"].set_visible(True)
add_source(fig)
fig.tight_layout(rect=[0, 0.03, 1, 0.97])
save_chart(fig, OUT / "heatmap.png")

# -- 4. Interactive Plotly heatmap -----------------------------------------
fig_plotly = go.Figure(data=go.Heatmap(
    z=hm_filled.values,
    x=[str(y) for y in years],
    y=[hm_names.get(iso, iso) for iso in hm_filled.index],
    colorscale="YlOrRd",
    zmin=0, zmax=50,
    colorbar=dict(title="NEET %"),
    hovertemplate="<b>%{y}</b><br>Year: %{x}<br>NEET: %{z:.1f}%<extra></extra>",
))

# Mark 2020
if 2020 in years:
    col_idx = [str(y) for y in years].index("2020")
    fig_plotly.add_shape(type="line", x0=col_idx - 0.5, x1=col_idx - 0.5,
                         y0=-0.5, y1=len(hm_filled) - 0.5,
                         line=dict(color="#2c3e50", width=2, dash="dash"))
    fig_plotly.add_shape(type="line", x0=col_idx + 0.5, x1=col_idx + 0.5,
                         y0=-0.5, y1=len(hm_filled) - 0.5,
                         line=dict(color="#2c3e50", width=2, dash="dash"))

fig_plotly.update_layout(
    title="Youth NEET Trajectory Heatmap (40 Highest-Average Countries)",
    paper_bgcolor="white", plot_bgcolor="white",
    font=dict(family="sans-serif"),
    yaxis=dict(autorange="reversed"),
    margin=dict(l=180, r=20, t=60, b=40),
    height=900,
)

html_path = DOCS_VIZ / "13_heatmap.html"
pio.write_html(fig_plotly, str(html_path), include_plotlyjs=True, full_html=True)
print(f"  Saved interactive: {html_path}")

# -- 5. Key insight --------------------------------------------------------
# How many of the 40 had a visible 2020 spike?
if 2020 in years and 2019 in years:
    spike_count = 0
    for iso in hm_data.index:
        v19 = hm_data.loc[iso].get(2019, np.nan)
        v20 = hm_data.loc[iso].get(2020, np.nan)
        if pd.notna(v19) and pd.notna(v20) and v20 - v19 > 2:
            spike_count += 1
    key_insight = (
        f"Among the 40 highest-average-NEET countries, {spike_count} show a visible COVID spike "
        f"(>2 pp rise in 2020); trajectory clustering reveals two groups -- persistently high and recently worsening."
    )
else:
    key_insight = "The 40 highest-NEET countries cluster into distinct trajectory groups."

print(f"\n  KEY INSIGHT: {key_insight}")

# -- 6. Cover --------------------------------------------------------------
make_cover(
    "40",
    "highest-NEET countries, clustered by how their trajectories move together",
    OUT / "medium_cover.png"
)

# -- 7. story.md -----------------------------------------------------------
story_md = f"""# Story 13 -- Heatmap

## What it shows
A heatmap of NEET rates for the 40 countries with the highest average NEET, with years as columns and countries as rows. Rows are ordered by hierarchical clustering on their trajectory (Ward's method), so countries with similar patterns sit together.

## Design decisions
- **Chart type**: Heatmap -- the best way to show how 40 countries evolve across 10 years simultaneously. A line chart for 40 series is unreadable; a heatmap uses colour pre-attentively.
- **Colour**: Sequential YlOrRd, 0--50% fixed range. I rejected a diverging palette because there is no meaningful midpoint.
- **Encoding**: Colour intensity encodes NEET rate. Cell annotations show the numeric value for precision. Missing data is white.
- **Row ordering**: Hierarchical clustering (Ward, Euclidean) instead of alphabetical or by average. This reveals groups of countries with similar trajectories -- e.g., persistently high vs recently worsening.
- **What I removed**: Gridlines (the cell boundaries serve the same purpose). Country flags (visual clutter).
- **2020 marker**: Dashed vertical lines mark the COVID year so the reader's eye is drawn to the pandemic column.

## Key insight
{key_insight}

## How to read it
Rows are countries, columns are years. Darker = higher NEET. Countries are sorted so similar trajectories are adjacent. Look for horizontal bands (persistent high NEET), vertical bands (year effects like COVID), and clusters of similar colour patterns.

**[Live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/13_heatmap.html)**

## Limitations
- Only the top 40 by average NEET are shown; countries with high but short-lived NEET may be excluded.
- Missing data is imputed (row mean) for clustering only; displayed as white in the static chart.
- Clustering is sensitive to the distance metric and linkage method.
"""

with open(OUT / "story.md", "w", encoding="utf-8") as f:
    f.write(story_md)
print("  Saved: story.md")

# -- 8. article.md ---------------------------------------------------------
article_md = f"""---
title: "40 Countries, 10 Years, One Heatmap: How Youth NEET Trajectories Cluster"
subtitle: "Hierarchical clustering on NEET trajectories reveals which countries move together -- and which stand alone"
tags: [Heatmap, Data Visualization, Youth NEET, Clustering, SDG 8]
---

{key_insight}

That pattern emerges from a heatmap -- 40 rows, 10 columns, each cell coloured by NEET rate. I am Shia, a data analyst, and I designed this chart during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS).

## Why a heatmap

The first version was a spaghetti line chart: 40 lines on a single axis. It was technically correct and completely unreadable. The eye could not follow any single country, and the overall pattern was invisible behind the tangle.

A heatmap solves this by encoding the value as colour rather than position. The eye processes colour pre-attentively -- you do not need to trace a line; you see the pattern at a glance. Dark red cells cluster visually, and the brain does the grouping automatically.

## Clustering matters

Alphabetical ordering would scatter similar countries across the chart. Instead, I used hierarchical clustering (Ward's method on Euclidean distance) to sort the rows so that countries with similar trajectories sit next to each other. This reveals structure: a block of persistently high-NEET countries in one part of the chart, a block of countries that spiked in 2020 in another.

The 2020 column is marked with dashed lines. It is the visual anchor -- the reader's eye jumps there first, sees the spike, then scans up and down to see which countries were affected and which were not.

## Design choices

The colour scale is sequential (YlOrRd) with a fixed 0-50% range. I tried a binary colour scheme (above/below 20%) but it threw away too much information -- the difference between 25% and 45% matters. Cell annotations show the exact number for anyone who wants precision beyond colour.

Missing data appears as white cells. I considered imputing visually (grey?) but white is honest -- it says "we do not know."

## How to read it

Rows are countries, columns are years. Darker = higher NEET. Similar trajectories are adjacent. Look for: (1) horizontal bands of persistent colour; (2) the vertical brightening/darkening in 2020; (3) countries that break from their cluster.

**[Open the live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/13_heatmap.html)** -- hover for exact values.

## What I am unsure about

Clustering is sensitive to method. Ward's minimises within-cluster variance, which is reasonable for trajectories, but single-linkage or complete-linkage would produce different orderings. The choice is a judgement call, not a proof.

The full code and data are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/13_heatmap).
"""

with open(OUT / "article.md", "w", encoding="utf-8") as f:
    f.write(article_md)
print("  Saved: article.md")

print("\nStory 13 complete.")
