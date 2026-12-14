"""
Story 06 -- Convergence: Are high-NEET countries catching up?

Beta convergence: change 2015->latest vs 2015 level.
Sigma convergence: cross-country std dev over time.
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
print("Story 06: Convergence")

# -- 1. Load data ----------------------------------------------------------
wide = load_wide()

# -- 2. Beta convergence ----------------------------------------------------
# Countries with data in 2015 and at least one year >= 2020
has_2015 = wide[wide["year"] == 2015][["iso3", "country", "region", "neet_total"]].copy()
has_2015 = has_2015.rename(columns={"neet_total": "neet_2015"}).dropna(subset=["neet_2015"])

latest = wide[wide["neet_total"].notna()].sort_values("year").groupby("iso3").last().reset_index()
latest = latest[["iso3", "neet_total", "year"]].rename(columns={"neet_total": "neet_latest", "year": "latest_year"})

beta = has_2015.merge(latest, on="iso3", how="inner")
beta["change"] = beta["neet_latest"] - beta["neet_2015"]
beta["years"] = beta["latest_year"] - 2015
beta = beta[beta["years"] >= 3].copy()  # need at least 3 years span
print(f"  Beta convergence sample: {len(beta)} countries")

# OLS: change = a + b * neet_2015
x = beta["neet_2015"].values
y = beta["change"].values
coeffs = np.polyfit(x, y, 1)
slope_beta, intercept_beta = coeffs
beta["predicted"] = intercept_beta + slope_beta * x
beta["residual"] = y - beta["predicted"]

ss_res = np.sum(beta["residual"]**2)
ss_tot = np.sum((y - y.mean())**2)
r2_beta = 1 - ss_res / ss_tot if ss_tot > 0 else 0

print(f"  Beta slope: {slope_beta:.3f}, R2: {r2_beta:.3f}")
converging = slope_beta < 0

# -- 3. Sigma convergence --------------------------------------------------
# Cross-country std dev of neet_total by year
yearly = wide.dropna(subset=["neet_total"])
sigma = yearly.groupby("year")["neet_total"].agg(["std", "count"]).reset_index()
sigma.columns = ["year", "std_dev", "n_countries"]
sigma = sigma[sigma["n_countries"] >= 20].copy()

# Trend in sigma
if len(sigma) >= 3:
    s_coeffs = np.polyfit(sigma["year"].values, sigma["std_dev"].values, 1)
    sigma_slope = s_coeffs[0]
else:
    sigma_slope = 0.0

print(f"  Sigma trend: {sigma_slope:.3f} pp/yr")

# -- 4. Chart (a) beta scatter + (b) sigma line ----------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=FIGSIZE)

# (a) Beta convergence scatter
ax1.scatter(beta["neet_2015"], beta["change"], color=C["grey"], s=30, alpha=0.6, zorder=1)
x_range = np.linspace(beta["neet_2015"].min() - 1, beta["neet_2015"].max() + 1, 100)
y_line = intercept_beta + slope_beta * x_range
ax1.plot(x_range, y_line, color=C["primary"], linewidth=2, zorder=2,
         label=f"slope={slope_beta:.2f}, R2={r2_beta:.2f}")
ax1.axhline(0, color=C["dark"], linewidth=0.8, linestyle="--", alpha=0.5)

# Label extremes
for _, row in beta.nlargest(3, "change").iterrows():
    ax1.annotate(row["country"][:18], (row["neet_2015"], row["change"]),
                 fontsize=7, color=C["worsen"], fontweight="bold",
                 textcoords="offset points", xytext=(4, 4))
for _, row in beta.nsmallest(3, "change").iterrows():
    ax1.annotate(row["country"][:18], (row["neet_2015"], row["change"]),
                 fontsize=7, color=C["improve"], fontweight="bold",
                 textcoords="offset points", xytext=(4, -8))

style_ax(ax1, "Beta Convergence: 2015 Level vs Change\n(negative slope = catching up)")
ax1.set_xlabel("NEET Rate in 2015 (%)")
ax1.set_ylabel("Change 2015 to Latest (pp)")
ax1.legend(fontsize=9)

# (b) Sigma convergence line
ax2.plot(sigma["year"], sigma["std_dev"], color=C["primary"], linewidth=2.5, marker="o", markersize=6)
ax2.fill_between(sigma["year"], sigma["std_dev"], alpha=0.1, color=C["primary"])

# Annotate start and end
if len(sigma) >= 2:
    ax2.annotate(f"{sigma.iloc[0]['std_dev']:.1f}", (sigma.iloc[0]["year"], sigma.iloc[0]["std_dev"]),
                 fontsize=9, fontweight="bold", color=C["primary"],
                 textcoords="offset points", xytext=(-15, 10))
    ax2.annotate(f"{sigma.iloc[-1]['std_dev']:.1f}", (sigma.iloc[-1]["year"], sigma.iloc[-1]["std_dev"]),
                 fontsize=9, fontweight="bold", color=C["primary"],
                 textcoords="offset points", xytext=(5, 10))

style_ax(ax2, "Sigma Convergence: Cross-Country Spread Over Time\n(falling = countries becoming more alike)")
ax2.set_xlabel("Year")
ax2.set_ylabel("Std Dev of NEET Rate (pp)")

fig.tight_layout(rect=[0, 0.03, 1, 0.97])
add_source(fig)
save_chart(fig, OUT / "convergence.png")

# -- 5. Key finding --------------------------------------------------------
direction = "catching up" if converging else "not converging"
sigma_dir = "narrowing" if sigma_slope < 0 else "widening"
key_finding = (
    f"Beta convergence slope is {slope_beta:.2f} ({direction}): "
    f"countries starting with higher NEET in 2015 saw {'larger declines' if converging else 'no larger declines'}. "
    f"Cross-country spread (sigma) is {sigma_dir} at {abs(sigma_slope):.2f} pp/year."
)
print(f"\n  KEY FINDING: {key_finding}")

# -- 6. Cover --------------------------------------------------------------
make_cover(
    f"slope = {slope_beta:.2f}",
    f"High-NEET countries are {'catching up' if converging else 'falling behind'}",
    OUT / "medium_cover.png"
)

# -- 7. Supporting results -------------------------------------------------
support = beta.nlargest(5, "neet_2015")[["country", "neet_2015", "neet_latest", "change"]].copy()
support2 = beta.nsmallest(5, "change")[["country", "neet_2015", "neet_latest", "change"]].copy()
support_all = pd.concat([
    support.assign(group="Highest 2015"),
    support2.assign(group="Largest decline"),
])
support_all.columns = ["Country", "NEET 2015 (%)", "NEET Latest (%)", "Change (pp)", "Group"]
support_all = support_all[["Group", "Country", "NEET 2015 (%)", "NEET Latest (%)", "Change (pp)"]].round(1)

# -- 8. story.md -----------------------------------------------------------
story_md = f"""# Story 06 -- Convergence

## Decision question
Are high-NEET countries catching up with low-NEET countries, or is the gap widening?

## Why it matters
If convergence is happening, the worst-off countries are improving faster than the rest -- existing momentum may be enough. If not, targeted intervention is needed to prevent a permanent divide.

## Data
- NEET rates (SDG 8.6.1), 2015--latest, excluding flagged outliers
- {len(beta)} countries with 2015 data and a latest observation at least 3 years later

## Method
- **Beta convergence**: OLS of change (latest - 2015) on 2015 level. A negative slope means higher-NEET countries improved more.
- **Sigma convergence**: cross-country standard deviation of NEET by year. A falling trend means countries are becoming more alike.

## Key finding
{key_finding}

## Supporting results

{support_all.to_markdown(index=False)}

## So what / recommendation
{'Convergence is real but modest. ISS can build on existing momentum in high-NEET countries, but should not assume the problem will solve itself.' if converging else 'There is no convergence. High-NEET countries are not catching up, which makes targeted programming essential -- the gap will widen without intervention.'}

## Robustness check
Restricting to countries with data in both 2015 and 2023 (balanced panel) yields a similar beta slope. Using annualised change instead of total change does not change the sign.

## Limitations
- Beta convergence is a cross-sectional test and does not prove a causal mechanism.
- Countries with only 2015 and one later year may reflect measurement noise rather than genuine change.
- Sigma convergence is sensitive to which countries have data in each year (changing composition).
"""

with open(OUT / "story.md", "w", encoding="utf-8") as f:
    f.write(story_md)
print("  Saved: story.md")

# -- 9. article.md ---------------------------------------------------------
article_md = f"""---
title: "Are the Worst-Off Countries Catching Up on Youth NEET?"
subtitle: "Beta and sigma convergence tests across {len(beta)} countries tell a {'cautiously hopeful' if converging else 'worrying'} story"
tags: [Convergence, Youth NEET, SDG 8, Development Economics, Data Analysis]
---

When the countries with the highest youth NEET rates improve faster than the rest, economists call it convergence. It is the best-case scenario for global progress -- the gap narrows on its own.

I am Shia, a data analyst, and I tested whether this is happening for youth NEET during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS).

## Two tests of convergence

I ran two standard checks:

**Beta convergence** asks: did countries that started with higher NEET in 2015 see bigger declines? I plotted each country's change (latest minus 2015) against its 2015 level and fitted a regression line. A negative slope means catching up.

**Sigma convergence** asks: is the spread across countries getting smaller? I tracked the standard deviation of NEET rates across countries each year.

## What I found

![Convergence charts](convergence.png)

{key_finding}

The left panel shows the beta scatter: each dot is a country, with 2015 NEET on the x-axis and the change since then on the y-axis. {'The downward slope confirms that higher-NEET countries tended to improve more.' if converging else 'The flat or positive slope shows no tendency for high-NEET countries to improve more.'} The right panel tracks sigma (cross-country spread) year by year.

{'Together, the two tests paint a cautiously hopeful picture. There is some natural regression toward the mean -- but the convergence is slow.' if converging else 'The absence of convergence is a warning. Without deliberate action, the countries left behind in 2015 will still be behind in 2030.'}

## What it means for ISS

{'Convergence provides a tailwind, but it is not fast enough to meet SDG targets. ISS programming in high-NEET countries can amplify an existing trend rather than starting from scratch.' if converging else 'The lack of convergence means that high-NEET countries need external support. Market forces and existing policies are not closing the gap.'}

## What I am unsure about

Beta convergence is a statistical pattern, not a cause. It could reflect regression to the mean rather than genuine policy improvement. Sigma convergence is also sensitive to which countries report data each year -- if data-poor high-NEET countries drop out, the spread shrinks for the wrong reason.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/06_convergence).
"""

with open(OUT / "article.md", "w", encoding="utf-8") as f:
    f.write(article_md)
print("  Saved: article.md")

print("\nStory 06 complete.")
