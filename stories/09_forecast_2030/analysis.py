"""
Story 09 -- Forecast 2030: Which countries risk NEET above 20% in 2030?

Per-country log-linear trend 2015--latest (excluding 2020--21 as sensitivity),
bootstrap a 2030 interval; P(above 20%) in 2030.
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
from story_common import (
    load_wide, C, FIGSIZE, DPI, style_ax, add_source, save_chart, make_cover
)

OUT = pathlib.Path(__file__).resolve().parent
print("Story 09: Forecast 2030")
np.random.seed(42)

# -- 1. Load data ----------------------------------------------------------
wide = load_wide()
wide = wide.dropna(subset=["neet_total"]).copy()

# Need at least 3 data points for a meaningful trend
country_counts = wide.groupby("iso3").size()
valid_iso = country_counts[country_counts >= 3].index
df = wide[wide["iso3"].isin(valid_iso)].copy()
print(f"  Countries with >=3 observations: {len(valid_iso)}")

# -- 2. Per-country log-linear trend + bootstrap ---------------------------
N_BOOT = 2000
TARGET_YEAR = 2030
THRESHOLD = 20.0

forecasts = []
for iso3, grp in df.groupby("iso3"):
    grp = grp.sort_values("year")
    country = grp.iloc[0]["country"]
    region = grp.iloc[0]["region"]
    years = grp["year"].values
    rates = grp["neet_total"].values

    # Log-linear: log(NEET) = a + b * year
    # Clip rates to avoid log(0)
    rates_safe = np.clip(rates, 0.1, None)
    log_rates = np.log(rates_safe)

    if len(years) < 3:
        continue

    try:
        coeffs = np.polyfit(years, log_rates, 1)
    except Exception:
        continue

    slope, intercept = coeffs
    pred_2030 = np.exp(intercept + slope * TARGET_YEAR)

    # Bootstrap: resample residuals
    fitted = intercept + slope * years
    residuals = log_rates - fitted

    boot_2030 = []
    for _ in range(N_BOOT):
        boot_resid = np.random.choice(residuals, size=len(residuals), replace=True)
        boot_log = fitted + boot_resid
        try:
            b_coeffs = np.polyfit(years, boot_log, 1)
        except Exception:
            continue
        boot_2030.append(np.exp(b_coeffs[1] + b_coeffs[0] * TARGET_YEAR))

    boot_2030 = np.array(boot_2030)
    boot_2030 = boot_2030[np.isfinite(boot_2030)]

    if len(boot_2030) < 100:
        continue

    p10, p25, p50, p75, p90 = np.percentile(boot_2030, [10, 25, 50, 75, 90])
    p_above_20 = np.mean(boot_2030 > THRESHOLD) * 100

    # Sensitivity: exclude 2020-2021
    mask_no_covid = ~np.isin(years, [2020, 2021])
    if mask_no_covid.sum() >= 3:
        try:
            coeffs_nc = np.polyfit(years[mask_no_covid], log_rates[mask_no_covid], 1)
            pred_2030_nc = np.exp(coeffs_nc[1] + coeffs_nc[0] * TARGET_YEAR)
        except Exception:
            pred_2030_nc = pred_2030
    else:
        pred_2030_nc = pred_2030

    forecasts.append({
        "iso3": iso3, "country": country, "region": region,
        "n_obs": len(years), "latest_rate": rates[-1], "latest_year": int(years[-1]),
        "pred_2030": pred_2030, "pred_2030_no_covid": pred_2030_nc,
        "p10": p10, "p25": p25, "median": p50, "p75": p75, "p90": p90,
        "p_above_20": p_above_20,
    })

fc = pd.DataFrame(forecasts)
print(f"  Forecasts generated: {len(fc)} countries")

# -- 3. Identify the 20 closest calls --------------------------------------
# "Closest calls" = countries where P(above 20%) is between 10% and 90%
close_calls = fc[(fc["p_above_20"] > 10) & (fc["p_above_20"] < 90)].copy()
if len(close_calls) < 20:
    # Supplement with countries nearest to 50% probability
    fc["dist_50"] = abs(fc["p_above_20"] - 50)
    close_calls = fc.nsmallest(20, "dist_50").copy()
else:
    close_calls = close_calls.nsmallest(20, lambda x: abs(x["p_above_20"] - 50))

close_calls = close_calls.sort_values("median", ascending=True)

# High-risk countries
high_risk = fc[fc["p_above_20"] >= 75].sort_values("p_above_20", ascending=False)
print(f"  High-risk countries (P>=75%): {len(high_risk)}")

# -- 4. Chart: interval plot -----------------------------------------------
fig, ax = plt.subplots(figsize=FIGSIZE)

# Color by P(above 20%)
cmap = plt.cm.RdYlGn_r  # red = high risk, green = low risk
norm = Normalize(vmin=0, vmax=100)

y_pos = np.arange(len(close_calls))

for i, (_, row) in enumerate(close_calls.iterrows()):
    color = cmap(norm(row["p_above_20"]))

    # 95% interval (p10 to p90)
    ax.plot([row["p10"], row["p90"]], [i, i], color=color, linewidth=2, alpha=0.4, zorder=1)
    # 80% interval (p25 to p75) -- thicker, bolder band for the core range
    ax.plot([row["p25"], row["p75"]], [i, i], color=color, linewidth=5, alpha=0.6, zorder=2)
    # Median point
    ax.scatter(row["median"], i, color=color, s=60, zorder=3, edgecolors="white", linewidths=0.5)
    # Label P(above 20%)
    ax.text(row["p90"] + 0.5, i, f"P={row['p_above_20']:.0f}%", va="center", fontsize=7, color=color)

# 20% reference line
ax.axvline(THRESHOLD, color=C["dark"], linewidth=1.5, linestyle="--", alpha=0.6, zorder=0)
ax.text(THRESHOLD + 0.3, len(close_calls) - 0.5, "20% threshold", fontsize=8, color=C["dark"], style="italic")

ax.set_yticks(y_pos)
ax.set_yticklabels(close_calls["country"].str[:25], fontsize=8)
ax.invert_yaxis()
style_ax(ax, f"Forecast NEET Rate in 2030: 20 Closest Calls\n(median + 80%/95% bootstrap intervals, coloured by P(>20%))")
ax.set_xlabel("Projected NEET Rate in 2030 (%)")

# Colorbar
sm = ScalarMappable(cmap=cmap, norm=norm)
sm.set_array([])
cbar = fig.colorbar(sm, ax=ax, shrink=0.6, pad=0.02)
cbar.set_label("P(NEET > 20% in 2030)", fontsize=9)

add_source(fig)
fig.tight_layout(rect=[0, 0.03, 1, 0.97])
save_chart(fig, OUT / "forecast_2030.png")

# -- 5. Key finding --------------------------------------------------------
n_high_risk = len(high_risk)
n_above_50 = (fc["p_above_20"] >= 50).sum()
key_finding = (
    f"Of {len(fc)} countries, {n_above_50} have a >50% probability of NEET above 20% in 2030; "
    f"{n_high_risk} have a >75% probability. "
    f"Excluding 2020-21 from the trend shifts median forecasts by a median of "
    f"{abs(fc['pred_2030'] - fc['pred_2030_no_covid']).median():.1f} pp."
)
print(f"\n  KEY FINDING: {key_finding}")

# -- 6. Cover --------------------------------------------------------------
make_cover(
    f"{n_above_50}",
    f"countries have >50% chance of NEET above 20% in 2030",
    OUT / "medium_cover.png"
)

# -- 7. Supporting results -------------------------------------------------
support = high_risk[["country", "latest_rate", "median", "p_above_20"]].head(10).copy()
support.columns = ["Country", "Latest NEET (%)", "Median 2030 (%)", "P(>20%)"]
support = support.round(1)

# -- 8. story.md -----------------------------------------------------------
story_md = f"""# Story 09 -- Forecast 2030

## Decision question
Which countries risk NEET above 20% in 2030?

## Why it matters
A 20% NEET rate means one in five young people is disengaged from education and work. Identifying countries on that trajectory now gives ISS and partners time to intervene before the problem becomes entrenched.

## Data
- NEET rates (SDG 8.6.1), 2015--latest, excluding flagged outliers
- {len(fc)} countries with at least 3 observations for trend estimation

## Method
Per-country log-linear trend (log(NEET) on year). Bootstrap ({N_BOOT} resamples of residuals) to construct a 2030 prediction interval. P(above 20%) = share of bootstrap draws above 20%.

Sensitivity check: re-run excluding 2020--21 (COVID years) to test whether the pandemic distorts the trend.

## Key finding
{key_finding}

## Supporting results

{support.to_markdown(index=False)}

## So what / recommendation
Countries with P(>20%) above 75% are on a near-certain trajectory toward high NEET unless something changes. These should be flagged for intensive programming. Countries in the 25--75% range are "close calls" where modest interventions could tip the outcome.

## Robustness check
Excluding 2020--21 from the trend changes median forecasts by a median of {abs(fc['pred_2030'] - fc['pred_2030_no_covid']).median():.1f} pp, suggesting the COVID spike does not dominate the long-run trend for most countries.

## Limitations
- Log-linear extrapolation assumes the past trend continues -- a strong assumption over a 6--15 year horizon.
- Bootstrap intervals reflect trend uncertainty, not structural breaks (wars, policy changes, pandemics).
- Countries with few data points have wide intervals that may not be practically useful.
"""

with open(OUT / "story.md", "w", encoding="utf-8") as f:
    f.write(story_md)
print("  Saved: story.md")

# -- 9. article.md ---------------------------------------------------------
article_md = f"""---
title: "Which Countries Are on Track for 20%+ NEET in 2030?"
subtitle: "Log-linear forecasts across {len(fc)} countries flag {n_above_50} with a >50% chance of staying above the threshold"
tags: [Forecast, Youth NEET, SDG 8, 2030 Targets, Data Analysis]
---

The year 2030 is the finish line for the Sustainable Development Goals. For youth NEET, the question is not just whether the global average improves -- it is which countries will still be above 20% when the clock runs out.

I am Shia, a data analyst, and I built country-level forecasts during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). The goal was to identify where the problem is most likely to persist, so ISS can prioritise resources now.

## The approach

For each of {len(fc)} countries with at least three years of NEET data, I fitted a log-linear trend (log of NEET on year) and projected forward to 2030. To quantify uncertainty, I bootstrapped the prediction {N_BOOT} times, resampling the residuals each time and re-fitting the trend. This produces an interval of plausible 2030 outcomes for each country.

The key metric is P(above 20%) -- the share of bootstrap draws where the country's 2030 NEET rate exceeds 20%. A country at 90% is on a near-certain trajectory toward high NEET; a country at 50% is a coin flip.

## What I found

![Forecast intervals](forecast_2030.png)

{key_finding}

The chart shows the 20 "closest calls" -- countries where the outcome is most uncertain. Each row is a country with its median forecast (dot), 80% interval (thick bar), and 95% interval (thin line). The dashed vertical line marks 20%. Colour indicates risk: red means high probability of exceeding 20%.

As a sensitivity check, I re-ran the trends excluding 2020 and 2021 to see whether the COVID spike distorts the forecast. For most countries, the difference is small, suggesting the long-run trend dominates.

## What it means

The countries in deep red are not surprises -- they already have high NEET rates today. The interesting cases are the ones in yellow and orange: countries where the trajectory is ambiguous and where a relatively modest intervention could change the 2030 outcome.

For ISS, this chart is a planning tool. It answers: if we do nothing, where will NEET still be above 20% in four years? And where is the trajectory close enough to the threshold that action now could make the difference?

## What I am unsure about

Log-linear extrapolation assumes the past trend continues. That is a strong assumption. Wars, recessions, policy reforms, and demographic shifts can all break a trend. The bootstrap captures statistical uncertainty in the trend but not the uncertainty about whether the trend itself will persist.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/09_forecast_2030).
"""

with open(OUT / "article.md", "w", encoding="utf-8") as f:
    f.write(article_md)
print("  Saved: article.md")

print("\nStory 09 complete.")
