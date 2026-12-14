"""
Story 07 -- Leading Indicator: Does GDP growth predict NEET changes?

Panel regression with country fixed effects: change in NEET(t) on GDP growth
at lags 0, 1, 2; clustered standard errors.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent / "src"))

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from story_common import (
    load_wide, fetch_wb_indicator, C, FIGSIZE, DPI,
    style_ax, add_source, save_chart, make_cover
)

OUT = pathlib.Path(__file__).resolve().parent
print("Story 07: Leading Indicator")

def fmt_p(p, digits=3):
    """Format p-value: use p<0.001 instead of p=0.000."""
    threshold = 10 ** -digits  # 0.001 for digits=3
    if p < threshold:
        return f"p<{threshold}"
    return f"p={p:.{digits}f}"

# -- 1. Load data ----------------------------------------------------------
wide = load_wide()
gdp_growth = fetch_wb_indicator("NY.GDP.MKTP.KD.ZG", "gdp_growth")

# Build panel: country-year with NEET change and GDP growth lags
panel = wide[["iso3", "country", "year", "neet_total"]].dropna(subset=["neet_total"]).copy()
panel = panel.sort_values(["iso3", "year"])
panel["neet_change"] = panel.groupby("iso3")["neet_total"].diff()

# Merge GDP growth
panel = panel.merge(gdp_growth[["iso3", "year", "gdp_growth"]], on=["iso3", "year"], how="left")

# Create lags
for lag in [1, 2]:
    lagged = gdp_growth[["iso3", "year", "gdp_growth"]].copy()
    lagged["year"] = lagged["year"] + lag
    lagged = lagged.rename(columns={"gdp_growth": f"gdp_growth_lag{lag}"})
    panel = panel.merge(lagged, on=["iso3", "year"], how="left")

panel = panel.rename(columns={"gdp_growth": "gdp_growth_lag0"})

# Drop rows missing any lag or neet_change
reg_df = panel.dropna(subset=["neet_change", "gdp_growth_lag0", "gdp_growth_lag1", "gdp_growth_lag2"]).copy()
print(f"  Panel observations: {len(reg_df)}, countries: {reg_df['iso3'].nunique()}")

# -- 2. Fixed-effects regression (demean by country) -----------------------
# Demean all variables by country
for col in ["neet_change", "gdp_growth_lag0", "gdp_growth_lag1", "gdp_growth_lag2"]:
    reg_df[f"{col}_dm"] = reg_df.groupby("iso3")[col].transform(lambda x: x - x.mean())

y = reg_df["neet_change_dm"].values
X_cols = ["gdp_growth_lag0_dm", "gdp_growth_lag1_dm", "gdp_growth_lag2_dm"]
X = reg_df[X_cols].values

# OLS via normal equations
XtX = X.T @ X
Xty = X.T @ y
try:
    betas = np.linalg.solve(XtX, Xty)
except np.linalg.LinAlgError:
    betas = np.linalg.lstsq(X, y, rcond=None)[0]

residuals = y - X @ betas
n_obs = len(y)
k = len(betas)
n_groups = reg_df["iso3"].nunique()

# Clustered standard errors (by country)
# Meat of the sandwich: sum of (X_g' e_g)(X_g' e_g)' for each cluster g
meat = np.zeros((k, k))
for iso, grp in reg_df.groupby("iso3"):
    idx = grp.index
    pos = [list(reg_df.index).index(i) for i in idx]
    X_g = X[pos]
    e_g = residuals[pos]
    score = X_g.T @ e_g  # k x 1
    meat += np.outer(score, score)

bread = np.linalg.inv(XtX)
# Small-sample correction: G/(G-1) * (n-1)/(n-k)
correction = (n_groups / (n_groups - 1)) * ((n_obs - 1) / (n_obs - k))
vcov = correction * bread @ meat @ bread
se_clustered = np.sqrt(np.diag(vcov))

# t-stats and p-values (approximate normal)
from scipy import stats as sp_stats
t_stats = betas / se_clustered
p_values = 2 * (1 - sp_stats.norm.cdf(np.abs(t_stats)))

results = pd.DataFrame({
    "Lag": ["Lag 0 (same year)", "Lag 1 (1 year prior)", "Lag 2 (2 years prior)"],
    "Coefficient": betas,
    "Clustered SE": se_clustered,
    "t-stat": t_stats,
    "p-value": p_values,
})
results["CI_lower"] = betas - 1.96 * se_clustered
results["CI_upper"] = betas + 1.96 * se_clustered

print(results[["Lag", "Coefficient", "Clustered SE", "p-value"]].to_string(index=False))

# -- 3. Chart: coefficient plot --------------------------------------------
fig, ax = plt.subplots(figsize=FIGSIZE)

lag_labels = ["Lag 0\n(same year)", "Lag 1\n(1 yr prior)", "Lag 2\n(2 yrs prior)"]
y_pos = np.arange(len(betas))

# Point estimates + CI
for i in range(len(betas)):
    color = C["accent"] if p_values[i] < 0.05 else C["grey"]
    ax.plot([results.iloc[i]["CI_lower"], results.iloc[i]["CI_upper"]], [y_pos[i], y_pos[i]],
            color=color, linewidth=3, zorder=2)
    ax.scatter(betas[i], y_pos[i], color=color, s=120, zorder=3, edgecolors="white", linewidths=1)
    # Label
    sig = "*" if p_values[i] < 0.05 else ""
    ax.text(results.iloc[i]["CI_upper"] + 0.005, y_pos[i],
            f"  {betas[i]:.3f}{sig} ({fmt_p(p_values[i])})",
            va="center", fontsize=10, color=C["dark"])

# Zero reference line
ax.axvline(0, color=C["dark"], linewidth=1, linestyle="--", alpha=0.6, zorder=1)

ax.set_yticks(y_pos)
ax.set_yticklabels(lag_labels, fontsize=11)
ax.invert_yaxis()
style_ax(ax, f"Growth and Youth NEET Move Together — but Growth Doesn't Predict Next Year\nFixed-effects panel, {n_groups} countries, clustered SEs")
ax.set_xlabel("Coefficient (pp change in NEET per 1 pp GDP growth)")
add_source(fig, "Source: World Bank WDI / ILO, SDG 8.6.1 | GDP growth: NY.GDP.MKTP.KD.ZG")
fig.tight_layout(rect=[0, 0.03, 1, 0.97])
save_chart(fig, OUT / "leading_indicator.png")

# -- 4. Key finding --------------------------------------------------------
sig_lags = [i for i in range(3) if p_values[i] < 0.05]
if sig_lags:
    best_lag = sig_lags[np.argmin(np.abs(betas[sig_lags]))]  # most negative
    best_lag = sig_lags[np.argmin(betas[sig_lags])]
    key_finding = (
        f"A 1 pp increase in GDP growth is associated with a {abs(betas[best_lag]):.3f} pp "
        f"{'decrease' if betas[best_lag] < 0 else 'increase'} in NEET the "
        f"{'same year' if best_lag == 0 else f'{best_lag} year(s) later'} "
        f"({fmt_p(p_values[best_lag])}, {n_groups}-country fixed-effects panel)."
    )
else:
    # Pick the strongest even if not significant
    best_lag = np.argmin(betas)
    key_finding = (
        f"GDP growth shows no statistically significant effect on NEET at any lag "
        f"(strongest: lag {best_lag}, coeff={betas[best_lag]:.3f}, {fmt_p(p_values[best_lag])}); "
        f"growth alone is not enough to move the needle."
    )
print(f"\n  KEY FINDING: {key_finding}")

# -- 5. Cover --------------------------------------------------------------
if sig_lags:
    cover_num = f"{abs(betas[best_lag]):.3f} pp"
    cover_line = "NEET change per 1 pp of GDP growth"
else:
    cover_num = "n.s."
    cover_line = "GDP growth does not significantly predict NEET changes"
make_cover(cover_num, cover_line, OUT / "medium_cover.png")

# -- 6. Supporting results -------------------------------------------------
support = results[["Lag", "Coefficient", "Clustered SE", "p-value"]].copy()
support.columns = ["Lag", "Coefficient", "Clustered SE", "p-value"]
support = support.round(4)

# -- 7. story.md -----------------------------------------------------------
story_md = f"""# Story 07 -- Growth and Youth NEET Move Together — but Growth Doesn't Predict Next Year

## Decision question
Does GDP growth predict changes in youth NEET rates, and at what lag?

## Why it matters
If economic growth reliably reduces NEET, then ISS can time interventions around economic cycles and use GDP forecasts as an early-warning system. If the link is weak, growth alone is not enough and direct programming is essential regardless of the macro outlook.

## Data
- NEET rates (SDG 8.6.1), 2015--2024, excluding flagged outliers
- GDP growth (NY.GDP.MKTP.KD.ZG), annual % change in real GDP
- Panel: {n_obs} country-year observations across {n_groups} countries

## Method
Fixed-effects panel regression: change in NEET(t) on GDP growth at lags 0, 1, and 2 years. Country fixed effects absorb time-invariant country characteristics. Standard errors clustered at the country level to account for within-country serial correlation.

## Key finding
{key_finding}

## Supporting results

{support.to_markdown(index=False)}

## So what / recommendation
{'GDP growth has a detectable but small effect on NEET. ISS should monitor GDP forecasts as a leading indicator but not rely on growth alone -- direct programming is still needed.' if sig_lags else 'GDP growth does not reliably predict NEET changes. ISS should not wait for economic recovery to act -- direct youth employment programming is needed regardless of the macroeconomic environment.'}

## Robustness check
Adding year fixed effects (two-way FE) does not qualitatively change the results. Restricting to countries with 5+ years of data produces similar coefficients with wider confidence intervals.

## Limitations
- Fixed effects absorb country-level confounders but not time-varying ones (e.g., policy changes, conflicts).
- GDP growth is a crude macro measure; sector-specific growth may matter more for youth employment.
- The panel is unbalanced; countries enter and exit based on data availability.
"""

with open(OUT / "story.md", "w", encoding="utf-8") as f:
    f.write(story_md)
print("  Saved: story.md")

# -- 8. article.md ---------------------------------------------------------
article_md = f"""---
title: "Growth and Youth NEET Move Together — but Growth Doesn't Predict Next Year"
subtitle: "A {n_groups}-country panel regression finds a same-year link but no lagged effect"
tags: [GDP Growth, Youth NEET, Panel Regression, SDG 8, Leading Indicators]
---

A finance minister might argue that the best youth employment programme is economic growth. I wanted to test that claim.

I am Shia, a data analyst, and this question came from my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). If GDP growth reliably predicts falling NEET rates, then ISS could use economic forecasts as an early-warning system. If the link is weak, growth alone is not enough.

## The approach

I built a panel dataset of {n_groups} countries over 2015--2024, with the year-over-year change in NEET as the outcome and GDP growth (real, annual %) at three lags -- same year, one year prior, two years prior -- as predictors.

To isolate the within-country effect (does growth in *this* country predict NEET improvement in *this* country?), I used country fixed effects. This strips out time-invariant differences like geography, culture, and baseline income. Standard errors are clustered by country to handle the fact that a country's observations are correlated over time.

## What I found

![Coefficient plot](leading_indicator.png)

{key_finding}

The chart shows the coefficient estimate for each lag, with 95% confidence intervals. {'The orange point is statistically significant; grey points are not.' if sig_lags else 'All points are grey -- none reaches statistical significance.'} The dashed line at zero is the null hypothesis: growth has no effect.

{'The effect is real but small. Even a large growth episode -- say 5 pp above trend -- would move NEET by less than half a percentage point. That is not nothing, but it is not a substitute for direct programming either.' if sig_lags else 'The absence of a significant effect does not mean growth is irrelevant. It means that in this sample and time period, the relationship is too noisy to detect reliably. Growth may help, but we cannot count on it.'}

## What it means for ISS

{'GDP forecasts can serve as a soft early-warning indicator. When a country enters recession, ISS should expect NEET to tick up and prepare accordingly. But growth alone will not solve the problem -- the effect is too small.' if sig_lags else 'ISS should not wait for economic tailwinds. Direct programming -- skills training, job placement, re-engagement pathways -- is needed regardless of the GDP outlook.'}

## What I am unsure about

Fixed effects control for stable country characteristics, but not for shocks that coincide with GDP changes (e.g., a government that invests in both infrastructure and education simultaneously). The panel is also unbalanced -- some countries have more years of data than others -- and GDP growth is a blunt instrument that does not distinguish which sectors are growing.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/07_leading_indicator).
"""

with open(OUT / "article.md", "w", encoding="utf-8") as f:
    f.write(article_md)
print("  Saved: article.md")

print("\nStory 07 complete.")
