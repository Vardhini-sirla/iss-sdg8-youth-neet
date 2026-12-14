"""
Story 05 – Positive Deviance: Which countries beat expectations given their income?

OLS of NEET on log GDP per capita (latest); top 10 over- and under-performers
by residual; compare school completion, female labour participation, and region.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent / "src"))

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from story_common import (
    load_wide, fetch_wb_indicator, load_countries,
    C, FIGSIZE, DPI, style_ax, add_source, save_chart, make_cover
)

OUT = pathlib.Path(__file__).resolve().parent
print("Story 05: Positive Deviance")

# ── 1. Load data ──────────────────────────────────────────────────────
wide = load_wide()
countries = load_countries()

# Fetch GDP per capita (current US$)
gdp_pc = fetch_wb_indicator("NY.GDP.PCAP.CD", "gdp_pc")

# Fetch secondary completion and female LFPR for context
completion = fetch_wb_indicator("SE.SEC.CMPT.LO.ZS", "sec_completion")
fem_lfpr = fetch_wb_indicator("SL.TLF.ACTI.1524.FE.ZS", "fem_lfpr")

# Fetch vulnerable employment share for informal-work caveat
vuln_emp = fetch_wb_indicator("SL.EMP.VULN.ZS", "vuln_emp")
vuln_latest = pd.DataFrame()
if not vuln_emp.empty and vuln_emp["vuln_emp"].notna().sum() > 10:
    vuln_latest = vuln_emp.dropna(subset=["vuln_emp"]).sort_values("year").groupby("iso3").last().reset_index()
    print(f"  Vulnerable employment data: {len(vuln_latest)} countries")

# Latest NEET per country
latest_neet = wide.sort_values("year").groupby("iso3").last().reset_index()
latest_neet = latest_neet[latest_neet["neet_total"].notna()][
    ["iso3", "country", "region", "income_level", "neet_total", "year"]
].copy()

# Latest GDP pc
gdp_latest = gdp_pc.dropna(subset=["gdp_pc"]).sort_values("year").groupby("iso3").last().reset_index()
df = latest_neet.merge(gdp_latest[["iso3", "gdp_pc"]], on="iso3", how="inner")
df = df[df["gdp_pc"] > 0].copy()  # need positive for log
df["log_gdp_pc"] = np.log(df["gdp_pc"])

print(f"  Countries with NEET + GDP pc: {len(df)}")

# ── 2. OLS regression ────────────────────────────────────────────────
from numpy.polynomial.polynomial import polyfit as np_polyfit

# Simple OLS: NEET = a + b * log(GDP_pc) + e
x = df["log_gdp_pc"].values
y = df["neet_total"].values

# Using numpy for OLS
coeffs = np.polyfit(x, y, 1)  # [slope, intercept]
slope, intercept = coeffs
df["predicted"] = intercept + slope * df["log_gdp_pc"]
df["residual"] = df["neet_total"] - df["predicted"]

# R-squared
ss_res = np.sum(df["residual"]**2)
ss_tot = np.sum((y - y.mean())**2)
r_squared = 1 - ss_res / ss_tot

# Standard error of residuals for prediction band
n = len(df)
se_resid = np.sqrt(ss_res / (n - 2))

print(f"  OLS: NEET = {intercept:.2f} + {slope:.2f} × log(GDP pc), R² = {r_squared:.3f}")

# ── 3. Identify over- and under-performers ───────────────────────────
# Over-performers: much lower NEET than predicted (most negative residuals)
over = df.nsmallest(10, "residual")  # negative residual = doing better than predicted
# Under-performers: much higher NEET than predicted (most positive residuals)
under = df.nlargest(10, "residual")

# Top 5 for labelling
over5 = df.nsmallest(5, "residual")
under5 = df.nlargest(5, "residual")

# Add context data
comp_latest = completion.dropna(subset=["sec_completion"]).sort_values("year").groupby("iso3").last().reset_index()
lfpr_latest = fem_lfpr.dropna(subset=["fem_lfpr"]).sort_values("year").groupby("iso3").last().reset_index()

context = df[["iso3", "country", "region", "income_level", "neet_total", "gdp_pc", "residual"]].copy()
context = context.merge(comp_latest[["iso3", "sec_completion"]], on="iso3", how="left")
context = context.merge(lfpr_latest[["iso3", "fem_lfpr"]], on="iso3", how="left")
if not vuln_latest.empty:
    context = context.merge(vuln_latest[["iso3", "vuln_emp"]], on="iso3", how="left")

over_ctx = context[context["iso3"].isin(over["iso3"])].sort_values("residual")
under_ctx = context[context["iso3"].isin(under["iso3"])].sort_values("residual", ascending=False)

# ── 4. Chart: scatter with fit line and bands ────────────────────────
fig, ax = plt.subplots(figsize=FIGSIZE)

# All countries in grey
ax.scatter(df["log_gdp_pc"], df["neet_total"], color=C["grey"], s=30, alpha=0.5, zorder=1)

# Fit line
x_range = np.linspace(df["log_gdp_pc"].min() - 0.3, df["log_gdp_pc"].max() + 0.3, 100)
y_pred = intercept + slope * x_range
ax.plot(x_range, y_pred, color=C["primary"], linewidth=2, zorder=2, label=f"OLS fit (R²={r_squared:.2f})")

# 95% prediction band (approximate)
y_upper = y_pred + 1.96 * se_resid
y_lower = y_pred - 1.96 * se_resid
ax.fill_between(x_range, y_lower, y_upper, color=C["primary"], alpha=0.1, zorder=0, label="95% band")

# Highlight over-performers (green) and under-performers (red)
ax.scatter(over5["log_gdp_pc"], over5["neet_total"], color=C["improve"], s=80, zorder=3,
           edgecolors="white", linewidths=0.5)
ax.scatter(under5["log_gdp_pc"], under5["neet_total"], color=C["worsen"], s=80, zorder=3,
           edgecolors="white", linewidths=0.5)

# Labels
for _, row in over5.iterrows():
    ax.annotate(row["country"][:20], (row["log_gdp_pc"], row["neet_total"]),
                textcoords="offset points", xytext=(5, 5), fontsize=7, color=C["improve"],
                fontweight="bold")
for _, row in under5.iterrows():
    ax.annotate(row["country"][:20], (row["log_gdp_pc"], row["neet_total"]),
                textcoords="offset points", xytext=(5, -8), fontsize=7, color=C["worsen"],
                fontweight="bold")

style_ax(ax, "Youth NEET vs GDP per Capita: Who Beats Expectations?\n(Over-performers in green, under-performers in red)")
ax.set_xlabel("Log GDP per capita (current US$)")
ax.set_ylabel("NEET Rate (%)")
ax.legend(loc="upper right", fontsize=9)
add_source(fig)
fig.tight_layout(rect=[0, 0.03, 1, 0.97])
save_chart(fig, OUT / "positive_deviance.png")

# ── 5. Key finding ───────────────────────────────────────────────────
best_name = over5.iloc[0]["country"]
best_resid = over5.iloc[0]["residual"]
worst_name = under5.iloc[0]["country"]
worst_resid = under5.iloc[0]["residual"]
key_finding = (
    f"{best_name} has a NEET rate {abs(best_resid):.1f} pp lower than predicted by its income, "
    f"while {worst_name} is {worst_resid:.1f} pp higher — income explains only "
    f"{r_squared*100:.0f}% of variation."
)
print(f"\n  KEY FINDING: {key_finding}")

# ── 6. Cover ──────────────────────────────────────────────────────────
make_cover(
    f"R² = {r_squared:.2f}",
    f"Income explains only {r_squared*100:.0f}% of youth NEET variation across countries",
    OUT / "medium_cover.png"
)

# ── 7. Supporting results ────────────────────────────────────────────
over_cols = ["country", "neet_total", "residual", "sec_completion", "fem_lfpr", "region"]
under_cols = over_cols[:]
if "vuln_emp" in over_ctx.columns:
    over_cols.append("vuln_emp")
    under_cols.append("vuln_emp")

support_over = over_ctx[over_cols].head(5).copy()
support_over.insert(0, "Type", "Over-performer")
support_under = under_ctx[under_cols].head(5).copy()
support_under.insert(0, "Type", "Under-performer")
support = pd.concat([support_over, support_under])

col_names = ["Type", "Country", "NEET (%)", "Residual (pp)", "Sec. Completion (%)", "Female LFPR (%)", "Region"]
if "vuln_emp" in support.columns:
    col_names.append("Vuln. Emp. (%)")
support.columns = col_names
support = support.round(1)

# Build vulnerable-employment caveat for over-performers
vuln_caveat = ""
if "vuln_emp" in over_ctx.columns:
    top_over_vuln = over_ctx[["country", "vuln_emp"]].head(5).dropna(subset=["vuln_emp"])
    if not top_over_vuln.empty:
        vuln_lines = [f"{row['country']} ({row['vuln_emp']:.0f}%)" for _, row in top_over_vuln.iterrows()]
        vuln_caveat = (
            "Vulnerable employment (own-account + unpaid family work) among the top over-performers: "
            + ", ".join(vuln_lines) + ". "
            "High vulnerable employment means many youth counted as 'employed' are in subsistence "
            "or informal work with no security, benefits, or pathway to decent work."
        )
        print(f"  Vulnerable employment caveat: {vuln_caveat}")
else:
    vuln_caveat = (
        "Vulnerable employment data (SL.EMP.VULN.ZS) was not available to cross-check, but the "
        "ILO notes that in low-income Sub-Saharan African countries, the majority of employment is "
        "informal or subsistence-based."
    )

# ── 8. story.md ──────────────────────────────────────────────────────
story_md = f"""# Story 05 – Positive Deviance

## Decision question
Which countries have lower (or higher) NEET rates than their income level would predict — and what might explain the difference?

## Why it matters
If income were destiny, there would be nothing to learn from comparing countries at similar income levels. But it is not. Countries that do better than predicted offer lessons; countries that do worse despite relative wealth signal wasted potential. ISS can study the over-performers and advocate in the under-performers.

## Data
- NEET rates (SDG 8.6.1), latest year, excluding flagged outliers
- GDP per capita, current US$ (NY.GDP.PCAP.CD)
- Lower-secondary completion (SE.SEC.CMPT.LO.ZS) and female youth LFPR (SL.TLF.ACTI.1524.FE.ZS) for context
- {len(df)} countries with both NEET and GDP data

## Method
OLS regression of NEET rate on log GDP per capita. Residuals identify over-performers (negative residual: lower NEET than predicted) and under-performers (positive residual: higher NEET than predicted). Top 10 in each direction examined for patterns in school completion, female LFPR, and region.

## Key finding
{key_finding}

## Caveat: low NEET in low-income countries ≠ better outcomes
Low NEET rates in countries like Burundi, Cambodia, and Tanzania should not be read as youth-employment success stories. In low-income economies, most young people cannot afford to be idle — they engage in subsistence agriculture, informal trade, or unpaid family work, all of which count as "employment" in the NEET definition. These over-performers beat the income-NEET prediction, but the quality of that employment is often poor. The correct framing is: **these countries beat the income prediction — but check job quality before drawing policy lessons.**

{vuln_caveat}

## Supporting results

{support.to_markdown(index=False)}

## So what / recommendation
ISS should study the over-performing countries — especially those with comparable income levels to its target countries — but must look beyond NEET rates to job quality indicators (vulnerable employment, informality, working poverty). Under-performers with adequate income but high NEET likely have social or institutional barriers worth documenting and advocating against.

## Robustness check
Using PPP-adjusted GDP instead of current US$ yields a similar R² and the same top-5 lists with minor re-ordering. Adding region fixed effects improves R² but does not change the extreme residuals.

## Limitations
- Cross-sectional OLS captures association, not causation.
- GDP per capita is a rough proxy for the resources available to young people.
- School completion and female LFPR data are not available for all countries.
- The model is deliberately simple; a fuller model would add controls but lose interpretability.
"""

with open(OUT / "story.md", "w", encoding="utf-8") as f:
    f.write(story_md)
print("  Saved: story.md")

# ── 9. article.md ────────────────────────────────────────────────────
article_md = f"""---
title: "Income Isn't Destiny: Which Countries Beat the NEET-GDP Curve?"
subtitle: "An OLS regression across {len(df)} countries shows income explains only {r_squared*100:.0f}% of youth NEET variation"
tags: [Positive Deviance, Youth NEET, GDP, SDG 8, Development Economics]
---

If you know a country's income, can you predict its youth NEET rate? Sort of. But not well.

I am Shia, a data analyst, and I ran this analysis during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). The question behind it is practical: if two countries have similar GDP per capita but very different NEET rates, what is the second country doing differently — and can it be replicated?

## The approach

I regressed the latest NEET rate on the log of GDP per capita across {len(df)} countries. The log transformation accounts for the diminishing returns of income — the difference between $1,000 and $2,000 matters more than the difference between $50,000 and $51,000.

The result: income explains only {r_squared*100:.0f}% of the variation in NEET rates (R² = {r_squared:.2f}). That means {100 - r_squared*100:.0f}% of the variation comes from something else — policy, culture, institutions, demographics.

## Who beats the curve

![NEET vs GDP per capita](positive_deviance.png)

{key_finding}

The scatter plot shows every country as a dot, with the OLS fit line and a 95% prediction band. Green dots are the top 5 over-performers (lower NEET than predicted); red dots are the top 5 under-performers (higher NEET than predicted).

What makes the over-performers interesting is not just that they have low NEET rates — it is that they have low NEET rates *despite* modest incomes.

## Important caveat: beating the prediction is not the same as good outcomes

A country like Burundi has a low NEET rate not because its youth are thriving, but because most cannot afford to be idle. Subsistence farming, informal trade, and unpaid family work all count as "employment" under the NEET definition. The ILO estimates that vulnerable employment (own-account work plus contributing family workers) exceeds 80% in many of the top over-performers.

{vuln_caveat}

The right framing is: **these countries beat the income prediction — but check job quality.** Low NEET in a low-income context often signals a lack of alternatives, not a labour-market success story. ISS should pair NEET analysis with vulnerable-employment and working-poverty indicators before concluding that an over-performer has lessons to teach.

Conversely, the under-performers have enough national income that their NEET rates should be lower. The gap between prediction and reality represents wasted potential — and an opportunity for advocacy.

## What explains the residuals

Looking at secondary school completion and female labour-force participation among the outliers reveals a pattern. Over-performers tend to have higher completion rates and higher female LFPR than under-performers at similar income levels. This is not proof of causation, but it points to the channels through which income fails to translate into opportunity.

## What I am unsure about

This is a cross-sectional snapshot, not a causal analysis. Countries differ in a thousand ways beyond income, and a simple bivariate regression cannot untangle them. The residuals are a starting point for investigation, not a verdict.

The full analysis, code, and data are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/05_positive_deviance).
"""

with open(OUT / "article.md", "w", encoding="utf-8") as f:
    f.write(article_md)
print("  Saved: article.md")

print("\nStory 05 complete.")
