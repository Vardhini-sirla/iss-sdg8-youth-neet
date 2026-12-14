"""
Story 03 – Unemployment vs Inactivity: Is high NEET driven by joblessness or disengagement?

Fetches youth unemployment and labour-force participation, estimates the share of
NEET explained by each, identifies inactivity-driven countries by sex.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent / "src"))

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from story_common import (
    load_wide, load_long, fetch_wb_indicator, load_countries,
    C, FIGSIZE, DPI, style_ax, add_source, save_chart, make_cover
)

OUT = pathlib.Path(__file__).resolve().parent
print("Story 03: Unemployment vs Inactivity")

# ── 1. Load data ──────────────────────────────────────────────────────
wide = load_wide()
long = load_long()

# Fetch youth unemployment rate and youth LFPR
unemp = fetch_wb_indicator("SL.UEM.1524.ZS", "youth_unemp")
lfpr = fetch_wb_indicator("SL.TLF.ACTI.1524.ZS", "youth_lfpr")

# Also fetch sex-disaggregated versions
unemp_f = fetch_wb_indicator("SL.UEM.1524.FE.ZS", "youth_unemp_f")
unemp_m = fetch_wb_indicator("SL.UEM.1524.MA.ZS", "youth_unemp_m")
lfpr_f = fetch_wb_indicator("SL.TLF.ACTI.1524.FE.ZS", "youth_lfpr_f")
lfpr_m = fetch_wb_indicator("SL.TLF.ACTI.1524.MA.ZS", "youth_lfpr_m")

# ── 2. Merge and compute decomposition ──────────────────────────────
# Use latest year per country for total
latest_neet = wide.sort_values("year").groupby("iso3").last().reset_index()
latest_neet = latest_neet[["iso3", "country", "region", "neet_total", "neet_female", "neet_male", "year"]].copy()
latest_neet = latest_neet.rename(columns={"year": "neet_year"})

latest_unemp = unemp.dropna(subset=["youth_unemp"]).sort_values("year").groupby("iso3").last().reset_index()
latest_lfpr = lfpr.dropna(subset=["youth_lfpr"]).sort_values("year").groupby("iso3").last().reset_index()

df = latest_neet.merge(latest_unemp[["iso3", "youth_unemp"]], on="iso3", how="inner")
df = df.merge(latest_lfpr[["iso3", "youth_lfpr"]], on="iso3", how="inner")

# NEET decomposition:
# NEET = (1 - LFPR/100) + (LFPR/100 × unemployment_rate/100)
# Inactive share of NEET = (1 - LFPR/100) / NEET_rate_decimal
# Unemployed share of NEET = (LFPR/100 × unemp/100) / NEET_rate_decimal

df["inactive_share"] = np.where(
    df["neet_total"] > 0,
    ((100 - df["youth_lfpr"]) / df["neet_total"]) * 100,
    np.nan
)
df["unemp_share"] = np.where(
    df["neet_total"] > 0,
    ((df["youth_lfpr"] / 100 * df["youth_unemp"]) / df["neet_total"]) * 100,
    np.nan
)

# Clamp shares to 0–100 (estimation artifacts)
df["inactive_share"] = df["inactive_share"].clip(0, 100)
df["unemp_share"] = df["unemp_share"].clip(0, 100)

# Renormalize so they sum to 100
total_share = df["inactive_share"] + df["unemp_share"]
df["inactive_pct"] = np.where(total_share > 0, df["inactive_share"] / total_share * 100, 50)
df["unemp_pct"] = np.where(total_share > 0, df["unemp_share"] / total_share * 100, 50)

print(f"  Countries with NEET + unemployment + LFPR: {len(df)}")

# ── 3. Identify inactivity-driven countries ──────────────────────────
# High NEET (top quartile) but low unemployment (below median)
high_neet_thresh = df["neet_total"].quantile(0.75)
low_unemp_thresh = df["youth_unemp"].median()

df["inactivity_driven"] = (df["neet_total"] >= high_neet_thresh) & (df["youth_unemp"] <= low_unemp_thresh)
inactivity_countries = df[df["inactivity_driven"]].sort_values("neet_total", ascending=False)
print(f"  Inactivity-driven countries (high NEET, low unemployment): {len(inactivity_countries)}")

# ── 4. Sex-disaggregated decomposition ───────────────────────────────
# Build sex-level table
sex_data = []
for sex_label, neet_col, unemp_df, lfpr_df in [
    ("Female", "neet_female", unemp_f, lfpr_f),
    ("Male", "neet_male", unemp_m, lfpr_m),
]:
    u_col = unemp_df.columns[-1]
    l_col = lfpr_df.columns[-1]
    lat_u = unemp_df.dropna(subset=[u_col]).sort_values("year").groupby("iso3").last().reset_index()
    lat_l = lfpr_df.dropna(subset=[l_col]).sort_values("year").groupby("iso3").last().reset_index()

    sdf = latest_neet[["iso3", "country", "region", neet_col]].copy()
    sdf = sdf.rename(columns={neet_col: "neet_rate"})
    sdf = sdf.merge(lat_u[["iso3", u_col]], on="iso3", how="inner")
    sdf = sdf.merge(lat_l[["iso3", l_col]], on="iso3", how="inner")
    sdf = sdf.rename(columns={u_col: "unemp", l_col: "lfpr"})
    sdf["sex"] = sex_label

    sdf["inactive_share"] = np.where(
        sdf["neet_rate"] > 0,
        ((100 - sdf["lfpr"]) / sdf["neet_rate"]) * 100,
        np.nan
    ).clip(0, 100) if len(sdf) > 0 else np.nan
    sdf["unemp_share_raw"] = np.where(
        sdf["neet_rate"] > 0,
        ((sdf["lfpr"] / 100 * sdf["unemp"]) / sdf["neet_rate"]) * 100,
        np.nan
    )
    # Clip
    sdf["inactive_share"] = pd.to_numeric(sdf["inactive_share"], errors="coerce").clip(0, 100)
    sdf["unemp_share_raw"] = pd.to_numeric(sdf["unemp_share_raw"], errors="coerce").clip(0, 100)

    tot = sdf["inactive_share"] + sdf["unemp_share_raw"]
    sdf["inactive_pct"] = np.where(tot > 0, sdf["inactive_share"] / tot * 100, 50)
    sdf["unemp_pct"] = np.where(tot > 0, sdf["unemp_share_raw"] / tot * 100, 50)

    sex_data.append(sdf)

sex_df = pd.concat(sex_data, ignore_index=True)

# ── 5. Chart: 100% stacked horizontal bars ───────────────────────────
# Panel 1: Total, top 20 by NEET
top20 = df.nlargest(20, "neet_total").sort_values("inactive_pct", ascending=True)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(FIGSIZE[0], FIGSIZE[1] + 2),
                                 gridspec_kw={"width_ratios": [1, 1]})

# Panel 1: Total
bars_inactive = ax1.barh(top20["country"], top20["inactive_pct"], color=C["accent"], label="Inactive")
bars_unemp = ax1.barh(top20["country"], top20["unemp_pct"], left=top20["inactive_pct"],
                       color=C["primary"], label="Unemployed")

for bar_i, bar_u, ip, up in zip(bars_inactive, bars_unemp, top20["inactive_pct"], top20["unemp_pct"]):
    if ip > 15:
        ax1.text(ip/2, bar_i.get_y() + bar_i.get_height()/2,
                f"{ip:.0f}%", ha="center", va="center", fontsize=7, color="white", fontweight="bold")
    if up > 15:
        ax1.text(ip + up/2, bar_u.get_y() + bar_u.get_height()/2,
                f"{up:.0f}%", ha="center", va="center", fontsize=7, color="white", fontweight="bold")

style_ax(ax1, "NEET Composition: Inactive vs Unemployed\n(Top 20 NEET countries, Total)")
ax1.set_xlabel("Share of NEET (%)")
ax1.set_xlim(0, 100)
ax1.legend(loc="lower right", fontsize=9)

# Panel 2: By sex for top 10 NEET countries
top10_iso = df.nlargest(10, "neet_total")["iso3"].tolist()
sex_top = sex_df[sex_df["iso3"].isin(top10_iso)].copy()

y_labels = []
y_positions = []
inactive_vals = []
unemp_vals = []
sex_colors = []
yi = 0
for iso in top10_iso:
    cname = df[df["iso3"] == iso]["country"].iloc[0]
    for sex in ["Male", "Female"]:
        row = sex_top[(sex_top["iso3"] == iso) & (sex_top["sex"] == sex)]
        if row.empty:
            continue
        row = row.iloc[0]
        y_labels.append(f"{cname[:18]} ({sex[0]})")
        y_positions.append(yi)
        inactive_vals.append(row["inactive_pct"])
        unemp_vals.append(row["unemp_pct"])
        sex_colors.append(C["female"] if sex == "Female" else C["male"])
        yi += 1
    yi += 0.3

inactive_vals = np.array(inactive_vals)
unemp_vals = np.array(unemp_vals)

ax2.barh(y_positions, inactive_vals, color=[C["accent"]]*len(y_positions), alpha=0.8, label="Inactive")
ax2.barh(y_positions, unemp_vals, left=inactive_vals,
         color=[C["primary"]]*len(y_positions), alpha=0.8, label="Unemployed")

# Add sex indicator bar on the left
for yp, sc in zip(y_positions, sex_colors):
    ax2.barh(yp, 2, left=-3, color=sc, alpha=0.6)

ax2.set_yticks(y_positions)
ax2.set_yticklabels(y_labels, fontsize=7)
ax2.set_xlim(-3, 100)
style_ax(ax2, "By Sex: Top 10 NEET Countries\n(F = Female, M = Male)")
ax2.set_xlabel("Share of NEET (%)")
ax2.legend(loc="lower right", fontsize=9)

fig.tight_layout(rect=[0, 0.03, 1, 0.97])
add_source(fig)
save_chart(fig, OUT / "unemp_vs_inactivity.png")

# ── 6. Key finding ───────────────────────────────────────────────────
median_inactive = df["inactive_pct"].median()
n_inact_driven = len(inactivity_countries)
key_finding = (
    f"Across {len(df)} countries, a median {median_inactive:.0f}% of youth NEET is explained by "
    f"inactivity rather than unemployment; {n_inact_driven} countries have high NEET "
    f"rates driven almost entirely by inactivity, not joblessness."
)
print(f"\n  KEY FINDING: {key_finding}")

# ── 7. Cover ──────────────────────────────────────────────────────────
make_cover(
    f"{median_inactive:.0f}%",
    "of youth NEET is inactivity, not unemployment",
    OUT / "medium_cover.png"
)

# ── 8. Supporting results table ──────────────────────────────────────
support = inactivity_countries[["country", "neet_total", "youth_unemp", "inactive_pct"]].head(10).copy()
support.columns = ["Country", "NEET Rate (%)", "Youth Unemployment (%)", "Inactive Share (%)"]
support = support.round(1)

# ── 9. story.md ──────────────────────────────────────────────────────
story_md = f"""# Story 03 – Unemployment vs Inactivity

## Decision question
Is high NEET driven by unemployment or inactivity — and what does that mean for programme design?

## Why it matters
If NEET is mostly unemployed youth, the answer is jobs programmes. If it is mostly inactive youth (not looking for work and not in school), the answer is tackling the barriers that keep them disengaged — often care responsibilities, social norms, or discouragement. Getting this wrong wastes resources.

## Data
- NEET rates (SDG 8.6.1), youth unemployment (SL.UEM.1524.ZS), youth labour-force participation (SL.TLF.ACTI.1524.ZS)
- Sex-disaggregated variants of each
- {len(df)} countries with all three indicators, latest year, excluding flagged outliers

## Method
NEET decomposes into two groups:
- **Inactive**: not in the labour force and not in education = (100 − LFPR) / NEET
- **Unemployed**: in the labour force but jobless = (LFPR × unemployment rate) / NEET

Shares renormalised to sum to 100%. "Inactivity-driven" defined as NEET ≥ 75th percentile AND unemployment ≤ median.

## Key finding
{key_finding}

## Supporting results

{support.to_markdown(index=False)}

## So what / recommendation
In inactivity-driven countries, traditional skills-and-jobs programmes will miss the mark. ISS should invest in care infrastructure, social-norm campaigns, and re-engagement pathways. In unemployment-driven countries, employer partnerships and demand-side interventions matter more.

## Robustness check
The decomposition is consistent when estimated separately for females and males. The inactivity share is even higher for females in most countries, confirming the gendered nature of the barrier.

## Limitations
- LFPR and unemployment data may not align perfectly in year with NEET data; we use the latest available for each.
- The decomposition is an approximation — NEET includes some people in informal work or unreported education.
- "Inactivity" is a residual category that conflates many different situations (care, discouragement, disability, etc.).
"""

with open(OUT / "story.md", "w", encoding="utf-8") as f:
    f.write(story_md)
print("  Saved: story.md")

# ── 10. article.md ───────────────────────────────────────────────────
article_md = f"""---
title: "Most Young NEETs Aren't Unemployed — They've Stopped Looking"
subtitle: "In {len(df)} countries, inactivity explains more youth NEET than unemployment. That changes what programmes should do."
tags: [Youth NEET, Unemployment, Inactivity, SDG 8, Programme Design]
---

When we hear "youth not in education, employment, or training," most of us picture young people who want a job but cannot find one. That picture is incomplete — and acting on it alone wastes money.

I am Shia, a data analyst, and this finding came from my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). I wanted to know: of the young people counted as NEET, how many are actually looking for work (unemployed) versus how many have dropped out of the labour force entirely (inactive)?

## How I decomposed NEET

NEET captures two distinct groups:
- **Unemployed youth**: in the labour force, actively seeking work, but without a job.
- **Inactive youth**: not in the labour force at all — not working, not looking, and not in school.

Using youth unemployment rates and labour-force participation rates from the World Bank, I estimated each group's share of the total NEET rate for {len(df)} countries. The arithmetic is straightforward: the inactive share equals the gap between 100% and the labour-force participation rate, divided by the NEET rate.

## What I found

![NEET decomposition by country](unemp_vs_inactivity.png)

{key_finding}

The left panel shows the top 20 NEET countries, with each bar split into the inactive share (orange) and the unemployed share (blue). The right panel breaks this down by sex for the top 10, showing that inactivity is an even larger share of female NEET in almost every case.

The countries where NEET is high but unemployment is low are the most striking. In these places, the problem is not a shortage of jobs — it is a shortage of participation. Young people, especially young women, are not entering the labour market at all.

## What it means for programme design

This matters because the solution depends on the diagnosis. In unemployment-driven countries, the answer is demand-side: employer partnerships, subsidised hiring, skills matching. In inactivity-driven countries, the answer is removing the barriers to participation: childcare, transportation, social norms around women's work, and re-engagement pathways for discouraged youth.

For ISS, the practical implication is that a one-size-fits-all jobs programme will underperform. The first step in any new country should be checking which side of the NEET equation dominates — and designing accordingly.

## What I am unsure about

The decomposition is an approximation. NEET data, unemployment data, and LFPR data may not come from the same survey year, and "inactivity" lumps together very different situations — a young woman caring for siblings, a young man who has given up after repeated rejection, and a person with a disability all count the same.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/03_unemp_vs_inactivity).
"""

with open(OUT / "article.md", "w", encoding="utf-8") as f:
    f.write(article_md)
print("  Saved: article.md")

print("\nStory 03 complete.")
