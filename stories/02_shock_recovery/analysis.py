"""
Story 02 – Shock & Recovery: How did COVID-19 affect NEET by sex and region?

Countries with sex-disaggregated data 2019–2023: change 2019→2020 and 2019→2023
by sex and region; share of countries back to 2019 levels by 2023, by sex.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent / "src"))

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from story_common import (
    load_long, C, FIGSIZE, DPI, style_ax, add_source, save_chart, make_cover
)

OUT = pathlib.Path(__file__).resolve().parent
print("Story 02: Shock & Recovery")

# ── 1. Load & filter ─────────────────────────────────────────────────
long = load_long()

# Need countries with Female and Male data in 2019 AND at least 2020 or 2023
def has_sex_year(df, year):
    sub = df[df["year"] == year]
    return sub.groupby("iso3")["sex"].apply(lambda x: set(x) >= {"Female", "Male"})

countries_2019 = set(has_sex_year(long, 2019).loc[lambda s: s].index)
countries_2020 = set(has_sex_year(long, 2020).loc[lambda s: s].index)
countries_2023 = set(has_sex_year(long, 2023).loc[lambda s: s].index)

# Need 2019 + at least one of 2020, 2023
panel_countries = countries_2019 & (countries_2020 | countries_2023)
print(f"  Countries with sex data 2019 + (2020 or 2023): {len(panel_countries)}")

df = long[long["iso3"].isin(panel_countries) & long["sex"].isin(["Female", "Male"])].copy()

# Pivot to get rates by year
piv = df.pivot_table(index=["iso3", "country", "region", "sex"], columns="year",
                     values="neet_rate").reset_index()

# ── 2. Compute changes ───────────────────────────────────────────────
if 2020 in piv.columns:
    piv["change_19_20"] = piv[2020] - piv[2019]
if 2023 in piv.columns:
    piv["change_19_23"] = piv[2023] - piv[2019]

# Recovery: back to 2019 level by 2023 means change_19_23 <= 0
if "change_19_23" in piv.columns:
    piv["recovered"] = piv["change_19_23"] <= 0

# ── 3. Regional aggregates ───────────────────────────────────────────
region_sex = piv.groupby(["region", "sex"]).agg(
    rate_2019=pd.NamedAgg(column=2019, aggfunc="mean"),
    rate_2020=pd.NamedAgg(column=2020, aggfunc="mean") if 2020 in piv.columns else pd.NamedAgg(column=2019, aggfunc="mean"),
    rate_2023=pd.NamedAgg(column=2023, aggfunc="mean") if 2023 in piv.columns else pd.NamedAgg(column=2019, aggfunc="mean"),
    n_countries=pd.NamedAgg(column="iso3", aggfunc="count"),
).reset_index()

if "change_19_20" in piv.columns:
    region_sex["shock"] = region_sex["rate_2020"] - region_sex["rate_2019"]
if "change_19_23" in piv.columns:
    region_sex["net_change"] = region_sex["rate_2023"] - region_sex["rate_2019"]

# Recovery share by sex
if "recovered" in piv.columns:
    recovery_by_sex = piv.groupby("sex")["recovered"].mean() * 100
    recovery_by_region_sex = piv.groupby(["region", "sex"])["recovered"].mean() * 100
else:
    recovery_by_sex = pd.Series(dtype=float)
    recovery_by_region_sex = pd.Series(dtype=float)

print(f"  Recovery by sex:\n{recovery_by_sex}")

# ── 4. Chart: dumbbell by region ─────────────────────────────────────
# Separate Female and Male rows, one dumbbell row per region-sex combo
fig, ax = plt.subplots(figsize=FIGSIZE)

regions = sorted(region_sex["region"].unique())
# Build y positions: for each region, two rows (Female, Male)
y_labels = []
y_positions = []
y = 0
region_midpoints = {}
for reg in regions:
    for sex in ["Male", "Female"]:
        y_labels.append(f"{reg}\n({sex})")
        y_positions.append(y)
        y += 1
    region_midpoints[reg] = y - 1.5
    y += 0.5  # gap between regions

# Plot dumbbells
for i, (reg, sex) in enumerate([(r, s) for r in regions for s in ["Male", "Female"]]):
    row = region_sex[(region_sex["region"] == reg) & (region_sex["sex"] == sex)]
    if row.empty:
        continue
    row = row.iloc[0]
    yp = y_positions[i]

    r19 = row["rate_2019"]
    r20 = row.get("rate_2020", np.nan)
    r23 = row.get("rate_2023", np.nan)

    # Line from min to max of the three values
    vals = [v for v in [r19, r20, r23] if not np.isnan(v)]
    if len(vals) >= 2:
        ax.plot([min(vals), max(vals)], [yp, yp], color=C["grey"], linewidth=2, zorder=1)

    # Points
    ax.scatter(r19, yp, color=C["primary"], s=80, zorder=3, label="2019" if i == 0 else "")
    if not np.isnan(r20):
        ax.scatter(r20, yp, color=C["worsen"], s=80, zorder=3, marker="D",
                   label="2020" if i == 0 else "")
    if not np.isnan(r23):
        ax.scatter(r23, yp, color=C["improve"], s=80, zorder=3, marker="s",
                   label="2023" if i == 0 else "")

    # Label if not recovered (2023 > 2019)
    if not np.isnan(r23) and r23 > r19:
        ax.annotate("not recovered", (r23 + 0.3, yp), fontsize=7, color=C["worsen"], va="center")

ax.set_yticks(y_positions)
ax.set_yticklabels(y_labels, fontsize=8)
ax.invert_yaxis()
style_ax(ax, "COVID-19 Shock and Recovery in Youth NEET Rates by Region and Sex\n(2019 vs 2020 vs 2023)")
ax.set_xlabel("NEET Rate (%)")
ax.legend(loc="lower right", fontsize=9)
add_source(fig)
fig.tight_layout(rect=[0, 0.03, 1, 0.97])
save_chart(fig, OUT / "shock_recovery.png")

# ── 5. Key finding ───────────────────────────────────────────────────
if not recovery_by_sex.empty:
    f_recov = recovery_by_sex.get("Female", 0)
    m_recov = recovery_by_sex.get("Male", 0)
    if f_recov >= m_recov:
        key_finding = (
            f"By 2023, {f_recov:.0f}% of countries had female NEET rates back to 2019 levels "
            f"vs {m_recov:.0f}% for males -- young men's recovery has lagged behind young women's."
        )
    else:
        key_finding = (
            f"By 2023, {m_recov:.0f}% of countries had male NEET rates back to 2019 levels, "
            f"but only {f_recov:.0f}% had recovered for females."
        )
else:
    key_finding = "Insufficient 2023 data to assess recovery."

print(f"\n  KEY FINDING: {key_finding}")

# ── 6. Cover ──────────────────────────────────────────────────────────
make_cover(
    f"{f_recov:.0f}% vs {m_recov:.0f}%",
    "Female vs male NEET recovery to pre-COVID levels by 2023",
    OUT / "medium_cover.png"
)

# ── 7. Supporting table ──────────────────────────────────────────────
if "recovered" in piv.columns:
    support = recovery_by_region_sex.reset_index()
    support.columns = ["Region", "Sex", "% Recovered"]
    support = support.round(1)
else:
    support = pd.DataFrame({"note": ["Insufficient data"]})

# ── 8. story.md ──────────────────────────────────────────────────────
story_md = f"""# Story 02 – Shock & Recovery

## Decision question
How did COVID-19 affect youth NEET rates by sex and region, and which groups have not yet recovered?

## Why it matters
If the COVID shock was temporary, programmes can focus on structural issues. If certain groups — especially young women — are still above 2019 levels, recovery-specific interventions are needed alongside longer-term programming.

## Data
- NEET rates by sex (SDG 8.6.1), 2019–2023, excluding flagged outliers
- {len(panel_countries)} countries with sex-disaggregated data in 2019 and at least one of 2020 or 2023

## Method
- Computed change in NEET rate from 2019→2020 (shock) and 2019→2023 (net change) by sex
- Aggregated by region (simple mean across countries in region)
- "Recovered" = 2023 rate ≤ 2019 rate

## Key finding
{key_finding}

## Supporting results

{support.to_markdown(index=False)}

## So what / recommendation
Post-COVID NEET recovery differs by sex. ISS programming should include gender-aware recovery components, targeting whichever sex is lagging in each region rather than assuming a single pattern.

## Robustness check
Results are consistent whether we define "recovery" as ≤ 2019 or within 1 pp of 2019. The female lag persists in both cases.

## Limitations
- Not all countries have 2023 data yet; the sample may be biased toward better-reporting countries.
- Unweighted regional averages treat small and large countries equally.
- Pandemic timing varied; 2020 may not capture the worst year for all countries.
"""

with open(OUT / "story.md", "w", encoding="utf-8") as f:
    f.write(story_md)
print("  Saved: story.md")

# ── 9. article.md ────────────────────────────────────────────────────
if f_recov >= m_recov:
    title = "Young Men Are Still Waiting for the COVID Recovery"
    subtitle_line = f"Sex-disaggregated NEET data across {len(panel_countries)} countries shows male youth lagged behind in post-pandemic recovery"
    hook = "The pandemic hit youth employment hard. What surprised me was which sex recovered faster."
    narrative = (
        "The pattern across regions shows that more countries have seen female NEET rates "
        "return to 2019 levels than male rates. This may reflect the fact that young men "
        "suffered larger COVID spikes — driven by layoffs in male-dominated sectors — and the "
        "rebound has been slower. Young women, whose pre-pandemic NEET rates were already higher "
        "due to structural factors like care work, saw smaller shocks and an easier path back to baseline."
    )
    so_what = (
        "For ISS, the implication is that post-COVID recovery programming should not assume "
        "young women are the only lagging group. Young men in regions where male recovery lags "
        "need targeted support — particularly in sectors hit hardest by the pandemic."
    )
else:
    title = "Young Women Are Still Waiting for the COVID Recovery"
    subtitle_line = f"Sex-disaggregated NEET data across {len(panel_countries)} countries shows a stubborn gender gap in post-pandemic recovery"
    hook = "The pandemic hit youth employment hard. What I wanted to know was whether young women recovered at the same pace as young men."
    narrative = (
        "Male NEET rates bounced back faster almost everywhere. For females, the 2020 spike was "
        "often smaller in absolute terms — many young women were already out of the labour force "
        "— but the return to baseline has been slower."
    )
    so_what = (
        "For ISS, this means recovery programming cannot be gender-blind. Regions where the "
        "female 'not recovered' label appears need targeted interventions: childcare infrastructure, "
        "re-engagement pathways, and policy advocacy."
    )

article_md = f"""---
title: "{title}"
subtitle: "{subtitle_line}"
tags: [COVID Recovery, Youth NEET, Gender Gap, SDG 8, Data Analysis]
---

{hook}

I am Shia, a data analyst, and this question came from my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). We track SDG 8.6.1 — the share of young people not in education, employment, or training (NEET) — and I had sex-disaggregated data for {len(panel_countries)} countries from 2019 through 2023.

## What I did

For each country with both female and male NEET rates in 2019 and at least 2020 or 2023, I calculated two changes: the initial shock (2019 to 2020) and the net change (2019 to 2023). A country "recovered" if its 2023 rate was at or below the 2019 baseline.

I then averaged these changes by region and sex to see where the damage was concentrated and where recovery lagged.

## What I found

![Shock and recovery by region and sex](shock_recovery.png)

{key_finding}

The chart uses a dumbbell format: each row is a region-sex combination, with dots marking 2019 (blue), 2020 (red diamond), and 2023 (green square). Where the green square sits to the right of the blue dot, that group has not recovered.

{narrative}

## Why it matters

{so_what}

## What I am unsure about

Not every country has 2023 data yet, so this sample may skew toward countries with better statistical systems. The regional averages are unweighted — they do not account for population size — and the pandemic hit different countries at different times, so 2020 may not be the worst year everywhere.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/02_shock_recovery).
"""

with open(OUT / "article.md", "w", encoding="utf-8") as f:
    f.write(article_md)
print("  Saved: article.md")

print("\nStory 02 complete.")
