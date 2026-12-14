"""
analyze.py – Compute key statistics for NEET analysis.

Excludes rows flagged is_outlier from all averages, rankings and charts data.
Computes unweighted, population-weighted, and balanced-panel global averages.
Computes all 7 WB regions from country-level data, population-weighted.
"""

import json, pathlib
import pandas as pd
import numpy as np

BASE = pathlib.Path(__file__).resolve().parent.parent
CLEAN = BASE / "data" / "clean"
OUT = BASE / "outputs"

ALL_YEARS = set(range(2015, 2025))  # 2015-2024 inclusive


def _weighted_mean(df, rate_col, weight_col):
    """Population-weighted mean, dropping rows missing either value."""
    valid = df.dropna(subset=[rate_col, weight_col])
    if valid.empty or valid[weight_col].sum() == 0:
        return np.nan
    return np.average(valid[rate_col], weights=valid[weight_col])


def main():
    long = pd.read_csv(CLEAN / "neet_long.csv")
    wide = pd.read_csv(CLEAN / "neet_wide.csv")

    results = {}

    # Separate countries from aggregates, exclude outliers for analysis
    c_long = long[(long["is_aggregate"] == False) & (long["is_outlier"] == False)].copy()
    c_wide = wide[(wide["is_aggregate"] == False) & (wide["is_outlier"] == False)].copy()

    # Collect outlier info for summary
    outlier_df = long[(long["is_outlier"] == True) & (long["is_aggregate"] == False) &
                      (long["sex"] == "Total")].copy()
    results["outliers"] = outlier_df[["country", "iso3", "year", "neet_rate", "outlier_reason"]].to_dict("records")

    # --- Balanced panel: countries with Total data for every year 2015-2024 ---
    total = c_long[c_long["sex"] == "Total"]
    years_by_country = total.groupby("iso3")["year"].apply(set)
    balanced_isos = sorted(years_by_country[years_by_country.apply(lambda s: ALL_YEARS.issubset(s))].index)
    balanced_n = len(balanced_isos)
    balanced = total[total["iso3"].isin(balanced_isos)]
    results["balanced_panel_n"] = balanced_n
    results["balanced_panel_isos"] = balanced_isos

    balanced_trend = balanced.groupby("year")["neet_rate"].mean().reset_index().sort_values("year")
    balanced_trend["neet_rate"] = balanced_trend["neet_rate"].round(2)
    results["world_trend_balanced"] = balanced_trend.to_dict("records")

    print(f"   BALANCED PANEL: {balanced_n} countries with data for all 10 years")
    if len(balanced_trend) >= 2:
        bf, bl = balanced_trend.iloc[0], balanced_trend.iloc[-1]
        print(f"   Balanced trend:   {int(bf['year'])} = {bf['neet_rate']:.1f}%  ->  "
              f"{int(bl['year'])} = {bl['neet_rate']:.1f}%  "
              f"(change: {bl['neet_rate'] - bf['neet_rate']:+.1f} pp)")

    # --- 1. World trend: unweighted AND weighted ---
    global_unwt = total.groupby("year")["neet_rate"].mean().reset_index().sort_values("year")
    global_unwt["neet_rate"] = global_unwt["neet_rate"].round(2)
    results["world_trend"] = global_unwt.to_dict("records")

    # Population-weighted
    global_wt = (total.groupby("year")
                 .apply(lambda g: round(_weighted_mean(g, "neet_rate", "population"), 2),
                        include_groups=False)
                 .reset_index(name="neet_rate_weighted")).sort_values("year")
    results["world_trend_weighted"] = global_wt.to_dict("records")

    if len(global_unwt) >= 2:
        first_u, last_u = global_unwt.iloc[0], global_unwt.iloc[-1]
        print(f"\n1. WORLD TREND (unweighted mean): {int(first_u['year'])} = {first_u['neet_rate']:.1f}%  ->  "
              f"{int(last_u['year'])} = {last_u['neet_rate']:.1f}%  "
              f"(change: {last_u['neet_rate'] - first_u['neet_rate']:+.1f} pp)")
    if len(global_wt) >= 2:
        first_w, last_w = global_wt.iloc[0], global_wt.iloc[-1]
        print(f"   WORLD TREND (pop-weighted):    {int(first_w['year'])} = {first_w['neet_rate_weighted']:.1f}%  ->  "
              f"{int(last_w['year'])} = {last_w['neet_rate_weighted']:.1f}%  "
              f"(change: {last_w['neet_rate_weighted'] - first_w['neet_rate_weighted']:+.1f} pp)")
    n_countries = total.groupby("year")["iso3"].nunique()
    print(f"   (Country count per year: {n_countries.min()}-{n_countries.max()}, outliers excluded)")

    # --- Composition bias: who entered the weighted sample around 2018? ---
    in_2017 = set(total[total["year"] == 2017]["iso3"])
    in_2018 = set(total[total["year"] == 2018]["iso3"])
    entered_2018 = sorted(in_2018 - in_2017)
    # Get their pop and neet for context
    entrants_info = []
    for iso3 in entered_2018:
        rows = total[total["iso3"] == iso3]
        row18 = rows[rows["year"] == 2018]
        if row18.empty:
            continue
        r = row18.iloc[0]
        entrants_info.append({
            "country": r["country"], "iso3": iso3,
            "population": r.get("population", 0),
            "neet_2018": r["neet_rate"],
        })
    entrants_info.sort(key=lambda x: x.get("population", 0) or 0, reverse=True)
    results["entrants_2018"] = entrants_info
    print(f"\n   Countries entering sample in 2018: {len(entered_2018)}")
    for e in entrants_info[:5]:
        pop_m = (e['population'] or 0) / 1e6
        print(f"     {e['country']:30s}  pop={pop_m:8.1f}M  neet={e['neet_2018']:.1f}%")

    # --- 2. Global gender gap over time ---
    global_female = (c_long[c_long["sex"] == "Female"]
                     .groupby("year")["neet_rate"].mean().reset_index()
                     .rename(columns={"neet_rate": "neet_female"}))
    global_male = (c_long[c_long["sex"] == "Male"]
                   .groupby("year")["neet_rate"].mean().reset_index()
                   .rename(columns={"neet_rate": "neet_male"}))
    gap_data = global_female.merge(global_male, on="year")
    gap_data["gender_gap"] = (gap_data["neet_female"] - gap_data["neet_male"]).round(2)
    gap_data["neet_female"] = gap_data["neet_female"].round(2)
    gap_data["neet_male"] = gap_data["neet_male"].round(2)
    gap_data = gap_data.sort_values("year")
    results["gender_gap"] = gap_data.to_dict("records")

    if len(gap_data) >= 1:
        g = gap_data.iloc[-1]
        print(f"\n2. GENDER GAP (latest, {int(g['year'])}): Female {g['neet_female']:.1f}% vs "
              f"Male {g['neet_male']:.1f}% -> gap = {g['gender_gap']:.1f} pp")

    # --- 3. Regional comparison: ALL 7 WB regions, pop-weighted from country data ---
    # The 'region' column in country data already maps to WB regions.
    # WB renamed MENA to "Middle East, North Africa, Afghanistan & Pakistan" but we
    # shorten it for display.
    REGION_DISPLAY = {
        "East Asia & Pacific": "East Asia & Pacific",
        "Europe & Central Asia": "Europe & Central Asia",
        "Latin America & Caribbean": "Latin America & Caribbean",
        "Middle East, North Africa, Afghanistan & Pakistan": "Middle East & North Africa",
        "North America": "North America",
        "South Asia": "South Asia",
        "Sub-Saharan Africa": "Sub-Saharan Africa",
    }
    reg_data = total[total["region"].isin(REGION_DISPLAY.keys())].copy()
    reg_data["region_display"] = reg_data["region"].map(REGION_DISPLAY)

    reg_rows = []
    for region_display, grp in reg_data.groupby("region_display"):
        for yr_label, yr_val in [("2015", 2015)]:
            sub = grp[grp["year"] == yr_val]
            if not sub.empty:
                wm = _weighted_mean(sub, "neet_rate", "population")
                reg_rows.append({"region_name": region_display, "neet_2015": round(wm, 1) if not np.isnan(wm) else None})
        latest_yr = grp["year"].max()
        sub_latest = grp[grp["year"] == latest_yr]
        if not sub_latest.empty:
            wm = _weighted_mean(sub_latest, "neet_rate", "population")
            # find existing row or create
            existing = [r for r in reg_rows if r["region_name"] == region_display]
            if existing:
                existing[0]["neet_latest"] = round(wm, 1) if not np.isnan(wm) else None
                existing[0]["latest_year"] = int(latest_yr)
            else:
                reg_rows.append({"region_name": region_display, "neet_2015": None,
                                 "neet_latest": round(wm, 1) if not np.isnan(wm) else None,
                                 "latest_year": int(latest_yr)})

    reg_comp = pd.DataFrame(reg_rows)
    if "neet_2015" in reg_comp.columns and "neet_latest" in reg_comp.columns:
        reg_comp["change"] = reg_comp["neet_latest"] - reg_comp["neet_2015"]
    reg_comp = reg_comp.sort_values("neet_latest", ascending=False)
    results["regions"] = reg_comp.to_dict("records")
    print(f"\n3. REGIONAL COMPARISON (pop-weighted, all 7 WB regions):")
    for _, r in reg_comp.iterrows():
        v2015 = f"{r['neet_2015']:.1f}" if pd.notna(r.get('neet_2015')) else "N/A"
        vlatest = f"{r['neet_latest']:.1f}" if pd.notna(r.get('neet_latest')) else "N/A"
        ly = int(r['latest_year']) if pd.notna(r.get('latest_year')) else "?"
        print(f"   {r['region_name']:40s}  2015: {v2015:>5s}%  {ly}: {vlatest:>5s}%")

    # --- 4. Top 10 / Bottom 10 (outliers excluded) ---
    recent = c_wide[c_wide["year"] >= 2020].copy()
    idx = recent.groupby("iso3")["year"].idxmax()
    latest_by_country = recent.loc[idx].dropna(subset=["neet_total"]).copy()
    latest_by_country = latest_by_country.sort_values("neet_total", ascending=False)

    top10 = latest_by_country.head(10)[["country", "iso3", "year", "neet_total"]].to_dict("records")
    bottom10 = latest_by_country.tail(10).sort_values("neet_total")[
        ["country", "iso3", "year", "neet_total"]].to_dict("records")

    results["top10"] = top10
    results["bottom10"] = bottom10
    print(f"\n4. TOP 10 HIGHEST NEET (2020+, outliers excluded):")
    for r in top10:
        print(f"   {r['country']:35s} ({int(r['year'])}) {r['neet_total']:.1f}%")
    print(f"\n   BOTTOM 10 LOWEST NEET (2020+):")
    for r in bottom10:
        print(f"   {r['country']:35s} ({int(r['year'])}) {r['neet_total']:.1f}%")

    # --- 5. Biggest improvers and worseners (outliers excluded) ---
    has_2015 = c_wide[c_wide["year"] == 2015][["iso3", "country", "neet_total"]].rename(
        columns={"neet_total": "neet_2015"}).dropna()
    latest_rows = []
    for iso3 in has_2015["iso3"].unique():
        sub = c_wide[(c_wide["iso3"] == iso3) & (c_wide["neet_total"].notna())]
        if len(sub) > 0:
            latest_rows.append(sub.sort_values("year").iloc[-1])
    if latest_rows:
        has_latest = pd.DataFrame(latest_rows)[["iso3", "year", "neet_total"]].rename(
            columns={"neet_total": "neet_latest", "year": "latest_year"})
        change = has_2015.merge(has_latest, on="iso3").dropna(subset=["neet_2015", "neet_latest"])
        change["change_pp"] = change["neet_latest"] - change["neet_2015"]

        improvers = change.nsmallest(10, "change_pp").to_dict("records")
        worseners = change.nlargest(10, "change_pp").to_dict("records")
        results["improvers"] = improvers
        results["worseners"] = worseners

        print(f"\n5. BIGGEST IMPROVERS (2015 -> latest, outliers excluded):")
        for r in improvers:
            print(f"   {r['country']:35s}  {r['neet_2015']:.1f}% -> {r['neet_latest']:.1f}% ({r['change_pp']:+.1f} pp)")
        print(f"\n   BIGGEST WORSENERS:")
        for r in worseners:
            print(f"   {r['country']:35s}  {r['neet_2015']:.1f}% -> {r['neet_latest']:.1f}% ({r['change_pp']:+.1f} pp)")

    # --- 6. COVID spike (balanced panel) ---
    covid_years = [2019, 2020, 2021]
    covid_balanced = balanced[balanced["year"].isin(covid_years)]
    covid_data = covid_balanced.groupby("year")["neet_rate"].mean().reset_index()
    covid_data["neet_rate"] = covid_data["neet_rate"].round(2)
    results["covid"] = covid_data.to_dict("records")
    print(f"\n6. COVID SPIKE (balanced panel, {balanced_n} countries):")
    for _, r in covid_data.iterrows():
        print(f"   {int(r['year'])}: {r['neet_rate']:.1f}%")
    if len(covid_data) >= 2:
        c19 = covid_data[covid_data["year"] == 2019]["neet_rate"].values
        c20 = covid_data[covid_data["year"] == 2020]["neet_rate"].values
        if len(c19) > 0 and len(c20) > 0:
            print(f"   COVID impact: {c20[0] - c19[0]:+.1f} pp in one year")

    # --- 7. SDG 8.6 verdict (based on balanced panel) ---
    bp = balanced_trend
    bp2015 = bp[bp["year"] == 2015]["neet_rate"].values
    bp2020 = bp[bp["year"] == 2020]["neet_rate"].values
    bp_latest = bp.iloc[-1]["neet_rate"]
    bp_latest_yr = int(bp.iloc[-1]["year"])

    verdict_parts = []
    if len(bp2015) > 0 and len(bp2020) > 0:
        change_2020 = bp2020[0] - bp2015[0]
        verdict_parts.append(
            f"Using a balanced panel of {balanced_n} countries tracked every year from 2015 to {bp_latest_yr}: "
            f"the mean NEET rate went from {bp2015[0]:.1f}% in 2015 to {bp2020[0]:.1f}% in 2020 "
            f"({change_2020:+.1f} pp), then to {bp_latest:.1f}% in {bp_latest_yr} "
            f"({bp_latest - bp2015[0]:+.1f} pp overall)."
        )
        if change_2020 > -2:
            verdict_parts.append(
                "The world did NOT meet SDG target 8.6's goal to 'substantially reduce' "
                "youth NEET by 2020."
            )
        else:
            verdict_parts.append(
                "There was a notable reduction by 2020, though many regions still lag behind."
            )
    verdict = " ".join(verdict_parts)
    results["sdg_verdict"] = verdict
    print(f"\n7. SDG 8.6 VERDICT:\n   {verdict}")

    results["methodology_note"] = (
        "Global trends are shown three ways: (1) unweighted country mean (varying sample), "
        f"(2) population-weighted mean using SP.POP.TOTL, and (3) a balanced panel of "
        f"{balanced_n} countries with Total NEET data for every year 2015-2024. "
        "Regional comparisons are population-weighted from country-level data. "
        "The World Bank does not publish a 'World' NEET aggregate."
    )

    # Save results
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "analysis_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, default=str)
    print(f"\nSaved analysis results to outputs/analysis_results.json")
    print("\n=== analyze.py complete ===")


if __name__ == "__main__":
    main()
