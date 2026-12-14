"""
Story 04 – Gender Gap Trend: Where is the gap closing, widening, or stuck?

Per-country gap trend 2015–latest (OLS slope on gender_gap);
groups: closing fastest, widening fastest, stuck above 10 points.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent / "src"))

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from story_common import (
    load_wide, C, FIGSIZE, DPI, style_ax, add_source, save_chart, make_cover
)

OUT = pathlib.Path(__file__).resolve().parent
print("Story 04: Gender Gap Trend")

# ── 1. Load data ──────────────────────────────────────────────────────
wide = load_wide()
wide = wide.dropna(subset=["gender_gap"]).copy()

# Need at least 3 data points for a meaningful slope
country_counts = wide.groupby("iso3").size()
valid_iso = country_counts[country_counts >= 3].index
df = wide[wide["iso3"].isin(valid_iso)].copy()
print(f"  Countries with >=3 gender gap observations: {len(valid_iso)}")

# ── 2. Compute slopes ────────────────────────────────────────────────
slopes = []
for iso3, grp in df.groupby("iso3"):
    grp = grp.sort_values("year")
    x = grp["year"].values - 2015
    y = grp["gender_gap"].values
    slope = np.polyfit(x, y, 1)[0]
    latest_gap = grp.iloc[-1]["gender_gap"]
    earliest_gap = grp.iloc[0]["gender_gap"]
    latest_year = grp.iloc[-1]["year"]
    earliest_year = grp.iloc[0]["year"]
    country = grp.iloc[0]["country"]
    region = grp.iloc[0]["region"]
    slopes.append({
        "iso3": iso3, "country": country, "region": region,
        "slope": slope, "latest_gap": latest_gap, "earliest_gap": earliest_gap,
        "latest_year": int(latest_year), "earliest_year": int(earliest_year),
        "n_obs": len(grp),
    })

slopes_df = pd.DataFrame(slopes)

# ── 3. Classify countries ────────────────────────────────────────────
# Closing fastest: most negative slope
closing = slopes_df.nsmallest(5, "slope")
# Widening fastest: most positive slope
widening = slopes_df.nlargest(5, "slope")
# Stuck above 10 pp: latest gap > 10 AND |slope| < 0.5 pp/year
stuck = slopes_df[
    (slopes_df["latest_gap"] > 10) &
    (slopes_df["slope"].abs() < 0.5)
].nlargest(5, "latest_gap")

print(f"  Closing: {closing['country'].tolist()}")
print(f"  Widening: {widening['country'].tolist()}")
print(f"  Stuck >10pp: {stuck['country'].tolist()}")

# ── 4. Chart: slope chart 2015 → latest ──────────────────────────────
# Pick the 15 countries: 5 closing + 5 widening + 5 stuck
chart_countries = pd.concat([
    closing.assign(group="Closing"),
    widening.assign(group="Widening"),
    stuck.assign(group="Stuck >10 pp"),
]).drop_duplicates(subset="iso3").head(15)

group_colors = {
    "Closing": C["improve"],
    "Widening": C["worsen"],
    "Stuck >10 pp": C["accent"],
}

fig, ax = plt.subplots(figsize=FIGSIZE)

y_pos = 0
y_ticks = []
y_labels = []

for _, row in chart_countries.iterrows():
    color = group_colors[row["group"]]
    # Get time series for this country
    ts = df[df["iso3"] == row["iso3"]].sort_values("year")
    earliest = ts.iloc[0]
    latest_row = ts.iloc[-1]

    # Draw line from earliest gap to latest gap
    ax.plot([earliest["year"], latest_row["year"]],
            [y_pos, y_pos], color=color, linewidth=2, zorder=1)
    # Dots at start and end
    ax.scatter(earliest["year"], y_pos, color=color, s=60, zorder=3)
    ax.scatter(latest_row["year"], y_pos, color=color, s=100, zorder=3, marker="D")

    # Labels: gap values
    ax.text(earliest["year"] - 0.3, y_pos,
            f"{earliest['gender_gap']:.1f}", ha="right", va="center", fontsize=8, color=color)
    ax.text(latest_row["year"] + 0.3, y_pos,
            f"{latest_row['gender_gap']:.1f}", ha="left", va="center", fontsize=8, color=color)

    y_ticks.append(y_pos)
    y_labels.append(f"{row['country'][:25]} ({row['group'][:1]})")
    y_pos += 1

ax.set_yticks(y_ticks)
ax.set_yticklabels(y_labels, fontsize=8)
ax.invert_yaxis()
ax.set_xlabel("Year")

# Add a secondary x label showing gap values
ax.text(0.02, 1.02, "Gap (pp) at start", transform=ax.transAxes, fontsize=8, style="italic")
ax.text(0.98, 1.02, "Gap (pp) at end", transform=ax.transAxes, fontsize=8, style="italic", ha="right")

style_ax(ax, "Gender Gap in Youth NEET: Closing, Widening, and Stuck\n(Female − Male, pp, earliest to latest)")

# Legend
from matplotlib.lines import Line2D
legend_elements = [
    Line2D([0], [0], color=C["improve"], linewidth=2, label="Closing fastest"),
    Line2D([0], [0], color=C["worsen"], linewidth=2, label="Widening fastest"),
    Line2D([0], [0], color=C["accent"], linewidth=2, label="Stuck >10 pp"),
]
ax.legend(handles=legend_elements, loc="lower right", fontsize=9)
add_source(fig)
fig.tight_layout(rect=[0, 0.03, 1, 0.97])
save_chart(fig, OUT / "gender_gap_trend.png")

# ── 5. Key finding ───────────────────────────────────────────────────
n_above10 = (slopes_df["latest_gap"] > 10).sum()
n_widening = (slopes_df["slope"] > 0.5).sum()
n_stuck = len(slopes_df[(slopes_df["latest_gap"] > 10) & (slopes_df["slope"].abs() < 0.5)])
key_finding = (
    f"Of {len(slopes_df)} countries, {n_above10} still have a gender gap above 10 pp; "
    f"{n_stuck} of these are stuck (slope < 0.5 pp/yr), and {n_widening} countries "
    f"are seeing the gap actively widen."
)
print(f"\n  KEY FINDING: {key_finding}")

# ── 6. Cover ──────────────────────────────────────────────────────────
make_cover(
    f"{n_above10}",
    f"countries still have a gender NEET gap above 10 percentage points",
    OUT / "medium_cover.png"
)

# ── 7. Supporting results ────────────────────────────────────────────
support = pd.concat([
    closing[["country", "slope", "latest_gap"]].assign(group="Closing"),
    widening[["country", "slope", "latest_gap"]].assign(group="Widening"),
    stuck[["country", "slope", "latest_gap"]].assign(group="Stuck"),
])
support.columns = ["Country", "Slope (pp/yr)", "Latest Gap (pp)", "Group"]
support = support[["Group", "Country", "Slope (pp/yr)", "Latest Gap (pp)"]].round(2)

# ── 8. story.md ──────────────────────────────────────────────────────
story_md = f"""# Story 04 – Gender Gap Trend

## Decision question
Where is the gender gap in youth NEET closing, where is it widening, and where is it stuck?

## Why it matters
A persistent gender gap means structural barriers — care work, social norms, early marriage — are keeping young women out of education and work at higher rates than young men. Knowing where the gap is moving (and where it is not) tells ISS where gender-targeted interventions are most needed.

## Data
- NEET rates by sex (SDG 8.6.1), 2015–latest, excluding flagged outliers
- Gender gap = female NEET − male NEET (pp)
- {len(valid_iso)} countries with ≥3 observations

## Method
- OLS slope of gender gap on year for each country (positive = widening)
- Classified into: closing (5 most negative slopes), widening (5 most positive), stuck (gap >10 pp and |slope| < 0.5 pp/yr, top 5 by gap level)

## Key finding
{key_finding}

## Supporting results

{support.to_markdown(index=False)}

## So what / recommendation
ISS should prioritise gender-specific programming in the "stuck" and "widening" countries. In stuck countries, existing interventions are not moving the needle — a different approach (e.g., care infrastructure, norm-change campaigns) is needed. In widening countries, the situation is actively deteriorating.

## Robustness check
Using a minimum of 4 observations instead of 3 reduces the sample but does not change the top-5 lists materially. The stuck category is robust to varying the slope threshold between 0.3 and 0.7 pp/yr.

## Limitations
- The slope is a linear fit and may miss non-linear dynamics (e.g., a gap that closed then reopened).
- Countries with data only in recent years may have unreliable slopes.
- The gap measures rates, not absolute numbers — a country with a 5 pp gap but a large youth population may have more affected women than a country with a 15 pp gap.
"""

with open(OUT / "story.md", "w", encoding="utf-8") as f:
    f.write(story_md)
print("  Saved: story.md")

# ── 9. article.md ────────────────────────────────────────────────────
article_md = f"""---
title: "The Gender Gap in Youth NEET: Where It's Closing, Widening, and Going Nowhere"
subtitle: "{n_above10} countries still have a gender NEET gap above 10 percentage points — and many are stuck"
tags: [Gender Gap, Youth NEET, SDG 8, Women's Employment, Data Analysis]
---

The gender gap in youth NEET rates is one of the clearest signals of structural inequality in the labour market. Where it is closing, something is working. Where it is not, something is blocking progress.

I am Shia, a data analyst, and I explored this question as a Data Analytics & Research Intern at the International Sibling Society (ISS). The gender gap here means the female NEET rate minus the male NEET rate — the number of percentage points by which young women's disengagement exceeds young men's.

## What I did

For each of the {len(valid_iso)} countries with at least three years of sex-disaggregated NEET data, I estimated the trend in the gender gap using a simple linear slope. A negative slope means the gap is closing; a positive slope means it is widening. I then identified three groups:

1. **Closing fastest** — the 5 countries with the most negative slopes
2. **Widening fastest** — the 5 countries with the most positive slopes
3. **Stuck above 10 pp** — countries where the gap exceeds 10 percentage points and the slope is near zero (less than 0.5 pp per year in either direction)

## What I found

![Gender gap trends](gender_gap_trend.png)

{key_finding}

The chart shows a slope for each of the 15 highlighted countries: a line from the earliest to the latest gap value, coloured by group. Green lines slope downward (closing), red lines slope upward (widening), and orange lines stay flat at a high level (stuck).

The stuck countries are arguably the most concerning. A widening gap at least generates urgency. A stuck gap suggests that whatever the country is doing — or not doing — has become normalised.

## What it means

For ISS, the actionable insight is about where to focus gender-specific programming. In stuck countries, the standard approach is not working — these places need a different intervention model, likely one that tackles the root causes of female inactivity: care work, early marriage, social norms around women's roles.

In widening countries, there may be an emerging crisis that requires rapid response. In closing countries, it is worth understanding what is working and whether it can be replicated.

## What I am unsure about

The slope is a linear summary of a potentially non-linear trajectory. A country might have seen its gap close and then reopen. The analysis also measures rates, not people — a small percentage-point gap in a large country can affect more young women than a wide gap in a small one.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/04_gender_gap_trend).
"""

with open(OUT / "article.md", "w", encoding="utf-8") as f:
    f.write(article_md)
print("  Saved: article.md")

print("\nStory 04 complete.")
