"""
Story 15 -- Distribution: Ridgeline / violin of country NEET rates per year,
median marked, annotate spread change.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent / "src"))

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde
import plotly.graph_objects as go
import plotly.io as pio
from story_common import (
    load_wide, C, FIGSIZE, DPI, style_ax, add_source, save_chart, make_cover, BASE
)

OUT = pathlib.Path(__file__).resolve().parent
DOCS_VIZ = BASE / "docs" / "viz"
print("Story 15: Distribution")

# -- 1. Load data ----------------------------------------------------------
wide = load_wide()
df = wide[["iso3", "year", "neet_total"]].dropna(subset=["neet_total"]).copy()
df["year"] = df["year"].astype(int)
years = sorted(df["year"].unique())

# Stats per year
stats = []
for yr in years:
    vals = df[df["year"] == yr]["neet_total"].values
    stats.append({
        "year": yr,
        "n": len(vals),
        "median": np.median(vals),
        "mean": np.mean(vals),
        "std": np.std(vals),
        "q25": np.percentile(vals, 25),
        "q75": np.percentile(vals, 75),
        "iqr": np.percentile(vals, 75) - np.percentile(vals, 25),
    })

stats_df = pd.DataFrame(stats)
print(stats_df[["year", "n", "median", "std"]].to_string(index=False))

# Spread change
first_std = stats_df.iloc[0]["std"]
last_std = stats_df.iloc[-1]["std"]
spread_direction = "narrowed" if last_std < first_std else "widened"
spread_change = abs(last_std - first_std)

# -- 2. Static ridgeline chart --------------------------------------------
fig, ax = plt.subplots(figsize=FIGSIZE)

# Ridgeline: stacked density curves, one per year
x_range = np.linspace(0, 55, 300)
spacing = 0.08  # vertical spacing between ridges
max_density = 0

# First pass: compute max density for scaling
densities = {}
for yr in years:
    vals = df[df["year"] == yr]["neet_total"].values
    if len(vals) > 5:
        kde = gaussian_kde(vals, bw_method=0.3)
        density = kde(x_range)
        densities[yr] = density
        max_density = max(max_density, density.max())

# Scale factor
scale = spacing * 0.8 / max(max_density, 0.001)

# Draw ridges from bottom (latest) to top (earliest)
for i, yr in enumerate(reversed(years)):
    if yr not in densities:
        continue
    density = densities[yr] * scale
    baseline = i * spacing

    # Fill
    is_covid = yr == 2020
    fill_color = C["accent"] if is_covid else C["primary"]
    fill_alpha = 0.5 if is_covid else 0.25

    ax.fill_between(x_range, baseline, baseline + density,
                     color=fill_color, alpha=fill_alpha, zorder=len(years) - i)
    ax.plot(x_range, baseline + density, color=fill_color, linewidth=1.2,
            alpha=0.8, zorder=len(years) - i + 1)

    # Median marker
    median_val = stats_df[stats_df["year"] == yr]["median"].iloc[0]
    # Find density at median
    kde_at_median = densities[yr][np.argmin(np.abs(x_range - median_val))] * scale
    ax.plot([median_val, median_val], [baseline, baseline + kde_at_median],
            color=C["dark"], linewidth=1.5, zorder=len(years) - i + 2)
    ax.scatter(median_val, baseline + kde_at_median, color=C["dark"], s=15,
               zorder=len(years) - i + 3)

    # Year label
    ax.text(-2, baseline + spacing * 0.3, str(yr), fontsize=9,
            fontweight="bold" if is_covid else "normal",
            color=C["accent"] if is_covid else C["dark"],
            ha="right", va="center")

    # Median value label
    n_countries = stats_df[stats_df["year"] == yr]["n"].iloc[0]
    ax.text(median_val + 0.5, baseline + kde_at_median + spacing * 0.05,
            f"{median_val:.1f}%", fontsize=7, color=C["dark"], va="bottom")

# Annotations
ax.text(0.98, 0.98,
        f"Spread (std dev) {spread_direction}:\n{first_std:.1f} pp ({years[0]}) -> {last_std:.1f} pp ({years[-1]})",
        transform=ax.transAxes, fontsize=10, va="top", ha="right",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="white", edgecolor=C["grey"], alpha=0.9))

ax.set_xlim(-5, 55)
ax.set_ylim(-spacing * 0.3, len(years) * spacing + spacing * 0.5)
ax.set_yticks([])
ax.set_xlabel("NEET Rate (%)")
style_ax(ax, "Distribution of Country NEET Rates by Year\n(Ridgeline plot, median marked, 2020 highlighted)")
add_source(fig)
fig.tight_layout(rect=[0, 0.03, 1, 0.97])
save_chart(fig, OUT / "distribution.png")

# -- 3. Interactive Plotly violin ------------------------------------------
fig_plotly = go.Figure()

for yr in years:
    vals = df[df["year"] == yr]["neet_total"].values
    color = C["accent"] if yr == 2020 else C["primary"]
    fig_plotly.add_trace(go.Violin(
        y=vals,
        name=str(yr),
        box_visible=True,
        meanline_visible=True,
        line_color=color,
        fillcolor=color,
        opacity=0.5,
        hoverinfo="y",
    ))

fig_plotly.update_layout(
    title="Distribution of Country NEET Rates by Year",
    yaxis=dict(title="NEET Rate (%)", gridcolor="#ecf0f1"),
    xaxis=dict(title="Year"),
    paper_bgcolor="white", plot_bgcolor="white",
    font=dict(family="sans-serif"),
    showlegend=False,
    margin=dict(l=60, r=20, t=60, b=40),
)

html_path = DOCS_VIZ / "15_distribution.html"
pio.write_html(fig_plotly, str(html_path), include_plotlyjs=True, full_html=True)
print(f"  Saved interactive: {html_path}")

# -- 4. Key insight --------------------------------------------------------
first_median = stats_df.iloc[0]["median"]
last_median = stats_df.iloc[-1]["median"]
key_insight = (
    f"The median country NEET rate fell from {first_median:.1f}% ({years[0]}) to "
    f"{last_median:.1f}% ({years[-1]}), and the cross-country spread {spread_direction} "
    f"from {first_std:.1f} to {last_std:.1f} pp (std dev)."
)
print(f"\n  KEY INSIGHT: {key_insight}")

# -- 5. Cover --------------------------------------------------------------
make_cover(
    f"{first_median:.0f}% -> {last_median:.0f}%",
    f"Median NEET fell and spread {spread_direction} over a decade",
    OUT / "medium_cover.png"
)

# -- 6. story.md -----------------------------------------------------------
story_md = f"""# Story 15 -- Distribution

## What it shows
The full distribution of country-level NEET rates for each year from {years[0]} to {years[-1]}, as a ridgeline plot. Each ridge is a kernel density estimate of that year's distribution; a vertical line marks the median. The 2020 ridge is highlighted in orange.

## Design decisions
- **Chart type**: Ridgeline (joy plot) -- shows the shape of the distribution, not just summary statistics. Alternatives considered: box plots (too sparse), violin plots (used in the interactive version), histograms (hard to stack legibly).
- **Colour**: All ridges in the project's primary blue except 2020 (accent orange), to draw the eye to the COVID year. I rejected a year-gradient because temporal order is already conveyed by vertical position.
- **Encoding**: x-axis = NEET rate, vertical stacking = year (most recent at bottom). Median line + dot provides the central tendency.
- **What I removed**: Individual country labels (too many), mean line (redundant with median for skewed distributions), legend (colour is explained in the title).
- **Spread annotation**: A text box in the top-right reports the standard deviation change, so the reader does not have to eyeball whether the ridges got wider or narrower.

## Key insight
{key_insight}

## How to read it
Each ridge is one year's distribution of NEET rates across countries. The median (vertical line) shows the typical country. The width of the ridge shows how many countries cluster at each rate. A flatter, wider ridge means more variation; a taller, narrower ridge means more countries are alike.

**[Live interactive version (violin plot)](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/15_distribution.html)**

## Limitations
- Each country counts equally regardless of population; this is a distribution of rates, not of young people.
- Kernel density estimation smooths the distribution; the exact shape depends on the bandwidth parameter.
- Countries enter and exit the sample across years, so the distributions are not perfectly comparable.
"""

with open(OUT / "story.md", "w", encoding="utf-8") as f:
    f.write(story_md)
print("  Saved: story.md")

# -- 7. article.md ---------------------------------------------------------
article_md = f"""---
title: "How the World's NEET Distribution Shifted in a Decade"
subtitle: "A ridgeline plot shows the median fell from {first_median:.0f}% to {last_median:.0f}% and the spread {spread_direction}"
tags: [Ridgeline Plot, Distribution, Youth NEET, Data Visualization, SDG 8]
---

{key_insight}

Summary statistics -- means, medians, totals -- are useful but incomplete. They compress a 150-country distribution into a single number. I wanted to see the whole shape. I am Shia, a data analyst, and I built this ridgeline chart during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS).

## Why a ridgeline

The first attempt was a series of box plots. They showed the median, quartiles, and outliers for each year, but the shape of the distribution was invisible. Were most countries clustered near the median, or was there a long tail of high-NEET countries? Box plots cannot answer that question.

A ridgeline plot (also called a joy plot) stacks kernel density estimates vertically, one per year. Each ridge shows the full shape of that year's distribution. The eye can compare shapes across years, spotting shifts in the median, the spread, and the tails simultaneously.

## Design choices

All ridges use the project's primary blue except 2020, which is highlighted in accent orange. The 2020 ridge is the visual anchor -- the reader sees it first, notices the rightward shift (the COVID spike), then compares it to the years before and after.

A vertical line marks the median on each ridge. I chose the median over the mean because NEET distributions are right-skewed (a few countries pull the mean up), and the median better represents the "typical" country.

The spread annotation in the top-right corner quantifies what the eye suspects: whether the ridges are getting narrower (convergence) or wider (divergence) over time. This complements Story 06's formal convergence test with a visual intuition.

## What I rejected

A violin plot (the interactive version uses violins) is good for individual years but hard to stack legibly for 10 years. Histograms suffer from the bin-width problem and do not overlap well. The ridgeline is the best compromise between shape visibility and temporal comparison.

## How to read it

Each ridge is one year. The x-axis is NEET rate. Taller ridges mean more countries cluster at that rate. The vertical line is the median. Compare the ridge shape and median position across years to see how the global distribution evolved.

**[Open the live interactive version (violin plot)](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/15_distribution.html)**

## What I am unsure about

Kernel density estimation is sensitive to bandwidth. A wider bandwidth smooths out features; a narrower one creates noise. I used a bandwidth of 0.3 (Scott's rule variant), which is a reasonable default but not optimal for every year.

The full code and data are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/15_distribution).
"""

with open(OUT / "article.md", "w", encoding="utf-8") as f:
    f.write(article_md)
print("  Saved: article.md")

print("\nStory 15 complete.")
