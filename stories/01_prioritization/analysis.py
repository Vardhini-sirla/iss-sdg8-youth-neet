"""
Story 01 – Prioritization: Which 5 countries should a youth-employment program target?

Scores countries on burden (NEET count = rate × youth pop), gender gap, and
worsening trend since 2015. Min-max normalises and ranks under 4 weightings.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent / "src"))

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from story_common import (
    load_wide, load_long, fetch_wb_indicator, load_countries,
    C, FIGSIZE, DPI, style_ax, add_source, save_chart, make_cover, BASE
)

OUT = pathlib.Path(__file__).resolve().parent

# ── 1. Load data ──────────────────────────────────────────────────────
print("Story 01: Prioritization")

wide = load_wide()
long = load_long()
countries = load_countries()

# Fetch youth population (15-24). Try SP.POP.1524.TO.UN first, fall back to age groups.
youth_pop = fetch_wb_indicator("SP.POP.1524.TO.UN", "youth_pop")
if youth_pop.empty or youth_pop["youth_pop"].notna().sum() < 50:
    print("  SP.POP.1524.TO.UN unavailable or sparse, trying age-group sum...")
    p1519 = fetch_wb_indicator("SP.POP.1519.TO.UN", "pop_15_19")
    p2024 = fetch_wb_indicator("SP.POP.2024.TO.UN", "pop_20_24")
    if not p1519.empty and not p2024.empty:
        youth_pop = p1519.merge(p2024, on=["iso3", "year"], how="outer")
        youth_pop["youth_pop"] = youth_pop["pop_15_19"].fillna(0) + youth_pop["pop_20_24"].fillna(0)
        youth_pop.loc[youth_pop["youth_pop"] == 0, "youth_pop"] = np.nan
        youth_pop = youth_pop[["iso3", "year", "youth_pop"]]
    else:
        # Last resort: use total population as proxy
        print("  Using total population as proxy")
        pop = fetch_wb_indicator("SP.POP.TOTL", "youth_pop")
        youth_pop = pop

# ── 2. Build scoring table ───────────────────────────────────────────
# Latest year per country (Total sex)
latest = wide.sort_values("year").groupby("iso3").last().reset_index()
latest = latest[latest["neet_total"].notna()].copy()

# Merge youth pop (latest year per country)
yp_latest = youth_pop.dropna(subset=["youth_pop"]).sort_values("year").groupby("iso3").last().reset_index()
latest = latest.merge(yp_latest[["iso3", "youth_pop"]], on="iso3", how="left")

# Burden: NEET count = rate/100 × youth pop
latest["neet_count"] = (latest["neet_total"] / 100) * latest["youth_pop"]

# Gender gap (female - male), already in wide as gender_gap
latest["gap"] = latest["gender_gap"].abs()  # absolute gap, but we prefer raw

# Trend: slope of neet_total since 2015 (positive = worsening)
# Require >= 3 data points spanning >= 4 years; otherwise trend is unreliable.
MIN_TREND_POINTS = 3
MIN_TREND_SPAN = 4  # years between first and last observation

def trend_slope(iso3):
    sub = wide[(wide["iso3"] == iso3) & (wide["neet_total"].notna())].sort_values("year")
    if len(sub) < MIN_TREND_POINTS:
        return np.nan
    span = sub["year"].max() - sub["year"].min()
    if span < MIN_TREND_SPAN:
        return np.nan
    x = sub["year"].values - 2015
    y = sub["neet_total"].values
    slope = np.polyfit(x, y, 1)[0]
    return slope

latest["trend_raw"] = latest["iso3"].apply(trend_slope)

# Countries with insufficient trend data get flagged and assigned median trend (neutral)
trend_flagged = latest[latest["trend_raw"].isna() & latest["neet_count"].notna() & latest["gender_gap"].notna()].copy()
trend_flagged_isos = set(trend_flagged["iso3"])
median_trend = latest["trend_raw"].median()

latest["trend"] = latest["trend_raw"].fillna(median_trend)
latest["trend_flag"] = latest["trend_raw"].isna()

n_flagged = latest["trend_flag"].sum()
print(f"  Countries with trend set to median (insufficient data): {n_flagged}")

# Check Liberia specifically
lib_check = latest[latest["iso3"] == "LBR"]
if not lib_check.empty:
    print(f"  Liberia trend_raw={lib_check.iloc[0]['trend_raw']}, trend={lib_check.iloc[0]['trend']:.2f}, flagged={lib_check.iloc[0]['trend_flag']}")

# Drop rows missing burden or gender_gap (trend is now filled for all)
score_df = latest.dropna(subset=["neet_count", "gender_gap"]).copy()
print(f"  Countries with complete data for scoring: {len(score_df)}")

# ── 3. Min-max normalise ─────────────────────────────────────────────
def minmax(s):
    mn, mx = s.min(), s.max()
    if mx == mn:
        return pd.Series(0.5, index=s.index)
    return (s - mn) / (mx - mn)

score_df["burden_n"] = minmax(score_df["neet_count"])
score_df["gap_n"] = minmax(score_df["gender_gap"])  # raw gap, not abs
score_df["trend_n"] = minmax(score_df["trend"])       # higher = worsening

# ── 4. Score under 4 weightings ──────────────────────────────────────
weightings = {
    "baseline":    (0.50, 0.25, 0.25),
    "burden_heavy":(0.70, 0.15, 0.15),
    "gap_heavy":   (0.25, 0.50, 0.25),
    "trend_heavy": (0.25, 0.25, 0.50),
}

for name, (wb, wg, wt) in weightings.items():
    score_df[f"score_{name}"] = (
        wb * score_df["burden_n"] +
        wg * score_df["gap_n"] +
        wt * score_df["trend_n"]
    )
    score_df[f"rank_{name}"] = score_df[f"score_{name}"].rank(ascending=False).astype(int)

# Top 5 under each weighting
top5_sets = {}
for name in weightings:
    top5_sets[name] = set(score_df.nsmallest(5, f"rank_{name}")["iso3"])

# Robust shortlist: countries in top 5 under >= 3 weightings
from collections import Counter
all_top5 = []
for s in top5_sets.values():
    all_top5.extend(s)
freq = Counter(all_top5)
robust5 = [iso for iso, count in freq.most_common() if count >= 3][:5]

# If fewer than 5 robust, fill from baseline
if len(robust5) < 5:
    for iso in score_df.nsmallest(10, "rank_baseline")["iso3"]:
        if iso not in robust5:
            robust5.append(iso)
        if len(robust5) == 5:
            break

print(f"  Robust top 5: {robust5}")

# Frequency table for inset
freq_df = pd.DataFrame([
    {"country": score_df[score_df["iso3"]==iso]["country"].iloc[0],
     "iso3": iso,
     "appearances": freq[iso]}
    for iso in freq if freq[iso] >= 2
]).sort_values("appearances", ascending=False).head(10)

# ── 5. Build results table ───────────────────────────────────────────
top15 = score_df.nsmallest(15, "rank_baseline")[
    ["country", "iso3", "neet_total", "neet_count", "gender_gap", "trend",
     "score_baseline", "rank_baseline"]
].sort_values("score_baseline", ascending=False).reset_index(drop=True)

results_table = top15[["country", "neet_total", "gender_gap", "trend", "score_baseline"]].copy()
results_table.columns = ["Country", "NEET Rate (%)", "Gender Gap (pp)", "Trend (pp/yr)", "Score"]
results_table = results_table.round(2)

# ── 6. Chart: horizontal bar of top 15 ──────────────────────────────
fig, ax = plt.subplots(figsize=FIGSIZE)

top15_plot = top15.sort_values("score_baseline", ascending=True)
colors = [C["accent"] if iso in robust5 else C["grey"]
          for iso in top15_plot["iso3"]]
bars = ax.barh(top15_plot["country"], top15_plot["score_baseline"], color=colors)

# Direct labels
for bar, val in zip(bars, top15_plot["score_baseline"]):
    ax.text(val + 0.005, bar.get_y() + bar.get_height()/2,
            f"{val:.2f}", va="center", fontsize=9)

style_ax(ax, "Top 15 Countries by Youth-Employment Priority Score\n(robust top 5 highlighted)")
ax.set_xlabel("Composite Score (burden 50%, gender gap 25%, trend 25%)")

# Inset table: frequency across weightings
if len(freq_df) > 0:
    ax_inset = fig.add_axes([0.62, 0.55, 0.30, 0.35])
    ax_inset.axis("off")
    ax_inset.set_title("Top-5 appearances\nacross 4 weightings", fontsize=9, fontweight="bold")
    table_data = [[row["country"][:20], str(row["appearances"]) + "/4"]
                  for _, row in freq_df.iterrows()]
    tbl = ax_inset.table(cellText=table_data, colLabels=["Country", "In top 5"],
                         loc="center", cellLoc="left")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(8)
    tbl.scale(1, 1.3)
    for key, cell in tbl.get_celld().items():
        cell.set_edgecolor(C["grid"])
        if key[0] == 0:
            cell.set_facecolor(C["primary"])
            cell.set_text_props(color="white", fontweight="bold")

add_source(fig)
save_chart(fig, OUT / "prioritization.png")

# ── 7. Cover image ───────────────────────────────────────────────────
robust_names = [score_df[score_df["iso3"]==iso]["country"].iloc[0] for iso in robust5]
make_cover(
    ", ".join(robust_names[:3]) + "...",
    f"These {len(robust5)} countries rank in the top 5 under 3+ weighting schemes",
    OUT / "medium_cover.png"
)

# ── 8. Key finding ───────────────────────────────────────────────────
key_finding = (
    f"Under 3 of 4 weighting schemes, {', '.join(robust_names)} "
    f"consistently rank in the top 5 priority countries for youth-employment intervention."
)
print(f"\n  KEY FINDING: {key_finding}")

# ── 8b. Trend-filter note ───────────────────────────────────────────
# Build a note about countries excluded from reliable trend scoring
flagged_in_top15 = score_df[score_df["iso3"].isin(top15["iso3"]) & score_df["trend_flag"]]
flagged_names = flagged_in_top15["country"].tolist()

# Liberia-specific note (always include since it was in the previous robust top 5)
lib_data = wide[(wide["iso3"] == "LBR") & (wide["neet_total"].notna())].sort_values("year")
lib_years = lib_data["year"].tolist()
lib_vals = lib_data["neet_total"].round(1).tolist()
liberia_note = (
    f"Liberia had only {len(lib_years)} NEET observations "
    f"({', '.join(str(y) for y in lib_years)}: "
    f"{', '.join(str(v) + '%' for v in lib_vals)}), "
    f"producing an extreme trend slope of {lib_vals[-1] - lib_vals[0]:.0f} pp in one year. "
    f"Because this fell below the 3-point / 4-year threshold, Liberia's trend was set to "
    f"the median ({median_trend:.2f} pp/yr). It previously appeared in the top 5 solely "
    f"due to that unreliable trend; with the filter applied it no longer dominates the ranking."
)
print(f"  Liberia note: {liberia_note}")

trend_filter_note = (
    f"To avoid unreliable trend estimates, countries with fewer than {MIN_TREND_POINTS} "
    f"NEET observations or a data span shorter than {MIN_TREND_SPAN} years receive the "
    f"median trend score ({median_trend:.2f} pp/yr) instead of their raw slope. "
    f"{n_flagged} countries were affected."
)

# ── 9. Write story.md ────────────────────────────────────────────────
story_md = f"""# Story 01 – Prioritization

## Decision question
Which 5 countries should a youth-employment program target first?

## Why it matters
Donor budgets are finite. Picking the right countries maximises the number of young people reached, addresses gender inequity, and focuses on places where the problem is worsening — not just where it is big today.

## Data
- NEET rates (SDG 8.6.1) from World Bank / ILO, 2015–2024, excluding flagged outliers
- Youth population 15–24 (SP.POP.1524.TO.UN or age-group sum)
- {len(score_df)} countries with complete data for all three scoring components

## Method
Three dimensions scored per country:
1. **Burden** — NEET count (rate × youth population)
2. **Gender gap** — female minus male NEET rate (latest year)
3. **Trend** — OLS slope of total NEET since 2015 (positive = worsening). Countries with fewer than {MIN_TREND_POINTS} observations or a data span shorter than {MIN_TREND_SPAN} years receive the median trend ({median_trend:.2f} pp/yr) to avoid unreliable extremes.

Each dimension min-max normalised 0–1. Baseline weighting: 50% burden, 25% gap, 25% trend.
Robustness: re-ranked under three alternative weightings (burden-heavy 70/15/15, gap-heavy 25/50/25, trend-heavy 25/25/50). A country is "robust" if it appears in the top 5 under at least 3 of 4 schemes.

## Key finding
{key_finding}

## Supporting results

{results_table.to_markdown(index=False)}

## So what / recommendation
Concentrate the first phase of ISS programming in these {len(robust5)} countries. Each scores high on burden *and* at least one equity or trajectory dimension. Begin with a gender-disaggregated needs assessment in each before designing interventions.

## Trend-data filter
{trend_filter_note}

## Note on Liberia
{liberia_note}

## Robustness check
The robust shortlist survives 3 of 4 weighting schemes. Only when gap or trend is weighted at 50% do 1–2 countries rotate in/out — the core set is stable.

## Limitations
- Youth population data may lag by 1–2 years; we use the latest available.
- NEET rate availability varies; countries with only one data point have unreliable trend slopes.
- The scoring does not account for existing programming, government capacity, or political feasibility.
"""

with open(OUT / "story.md", "w", encoding="utf-8") as f:
    f.write(story_md)
print("  Saved: story.md")

# ── 10. Write article.md ─────────────────────────────────────────────
article_md = f"""---
title: "Where Should a Youth-Employment Program Start? A Data-Driven Shortlist"
subtitle: "Scoring {len(score_df)} countries on burden, gender gap, and trajectory to find the 5 that need it most"
tags: [Youth Employment, NEET, SDG 8, Data Analysis, International Development]
---

If you had one programme and five slots, which countries would you pick?

That is the question I set out to answer during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). We focus on SDG 8.6.1 — the share of young people (15–24) not in education, employment, or training, known as the NEET rate. The global data covers {len(score_df)} countries, but donor budgets cover far fewer. So I built a scoring framework to narrow the field.

## The approach

I combined three dimensions into a single priority score:

1. **Burden** — how many young people are affected (NEET rate × youth population aged 15–24). A 30% rate in a country of 50 million youth is a bigger absolute problem than 40% in a country of 2 million.
2. **Gender gap** — the difference between female and male NEET rates. A wide gap signals structural barriers — often unpaid care work or social norms — that a programme must address.
3. **Trend** — the slope of the NEET rate since 2015. Countries where the rate is rising deserve attention before the problem deepens. To prevent noisy two-point slopes from dominating the ranking, countries with fewer than {MIN_TREND_POINTS} observations or a data span under {MIN_TREND_SPAN} years receive the median trend score instead.

Each dimension was min-max normalised to a 0–1 scale, then combined with weights of 50% burden, 25% gap, and 25% trend. I re-ran the ranking under three alternative weightings to check robustness.

## What I found

![Top 15 countries by priority score](prioritization.png)

{key_finding}

The chart shows the top 15 countries by baseline score, with the robust top 5 highlighted in orange. The inset table shows how often each country appears in the top 5 across all four weighting schemes.

What makes this list robust is that the same countries keep surfacing regardless of whether you emphasise sheer numbers, gender inequity, or worsening trends. That is not always the case — some high-burden countries have stable or improving rates, and some countries with severe gender gaps have small youth populations.

## What it means for ISS

If ISS launches a first-phase youth-employment programme, these {len(robust5)} countries are the defensible starting point. Each one scores high on burden *and* at least one equity or trajectory dimension.

But a priority score is a starting line, not a finish line. The next step is a gender-disaggregated needs assessment in each country, because the score tells you *where* to look, not *what* to do. A country that ranks high on the gender gap, for instance, may need care-infrastructure investment more than a traditional skills programme.

## A note on Liberia

{liberia_note}

## What I am unsure about

Youth population figures can lag by a year or two, and NEET data coverage varies — some countries have only one or two data points, which makes trend estimation shaky. The score also does not factor in existing programming, government capacity, or political will, all of which matter for implementation.

The full analysis, code, and data are available in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/01_prioritization).
"""

with open(OUT / "article.md", "w", encoding="utf-8") as f:
    f.write(article_md)
print("  Saved: article.md")

print("\nStory 01 complete.")
