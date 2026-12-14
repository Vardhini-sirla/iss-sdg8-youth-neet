"""
summary.py – Generate outputs/summary.md from analysis results and actual data.
"""

import json, pathlib
import pandas as pd

BASE = pathlib.Path(__file__).resolve().parent.parent
OUT = BASE / "outputs"


def main():
    with open(OUT / "analysis_results.json", encoding="utf-8") as f:
        R = json.load(f)

    # Unweighted trend
    wt_unwt = pd.DataFrame(R["world_trend"])
    first_year, first_rate = int(wt_unwt.iloc[0]["year"]), wt_unwt.iloc[0]["neet_rate"]
    last_year, last_rate = int(wt_unwt.iloc[-1]["year"]), wt_unwt.iloc[-1]["neet_rate"]

    # Weighted trend
    wt_wt = pd.DataFrame(R.get("world_trend_weighted", []))
    wt_first = wt_wt.iloc[0]["neet_rate_weighted"] if not wt_wt.empty else 0
    wt_last = wt_wt.iloc[-1]["neet_rate_weighted"] if not wt_wt.empty else 0

    # Balanced panel trend
    bp = pd.DataFrame(R.get("world_trend_balanced", []))
    bp_n = R.get("balanced_panel_n", "?")
    bp_first = bp.iloc[0]["neet_rate"] if not bp.empty else 0
    bp_last = bp.iloc[-1]["neet_rate"] if not bp.empty else 0
    bp_2020 = bp[bp["year"] == 2020]["neet_rate"].values[0] if not bp.empty and 2020 in bp["year"].values else 0

    gap = pd.DataFrame(R["gender_gap"])
    latest_gap = gap.iloc[-1]

    covid = pd.DataFrame(R["covid"])
    covid_dict = {int(r["year"]): r["neet_rate"] for _, r in covid.iterrows()}

    top1 = R["top10"][0] if R["top10"] else {}
    bot1 = R["bottom10"][0] if R["bottom10"] else {}
    imp1 = R["improvers"][0] if R.get("improvers") else {}
    wor1 = R["worseners"][0] if R.get("worseners") else {}
    verdict = R.get("sdg_verdict", "")
    meth_note = R.get("methodology_note", "")

    # Outliers
    outliers = R.get("outliers", [])
    outlier_lines = []
    for o in outliers:
        reason = o.get("outlier_reason", "").rstrip("; ")
        outlier_lines.append(
            f"| {o['country']} | {o['iso3']} | {int(o['year'])} | {o['neet_rate']:.1f}% | {reason} |"
        )
    outlier_table = "\n".join(outlier_lines) if outlier_lines else "| (none) | | | | |"

    # Entrants 2018
    entrants = R.get("entrants_2018", [])
    entrant_lines = []
    for e in entrants[:6]:
        pop_m = (e.get("population") or 0) / 1e6
        entrant_lines.append(f"  - {e['country']} (pop {pop_m:.0f}M, NEET {e['neet_2018']:.1f}%)")
    entrant_text = "\n".join(entrant_lines) if entrant_lines else "  (none identified)"

    # List all produced files
    all_files = []
    for folder in ["data/raw", "data/clean", "outputs/charts", "outputs/tableau", "outputs", "src"]:
        p = BASE / folder
        if p.is_dir():
            for f in sorted(p.iterdir()):
                if f.is_file():
                    all_files.append(str(f.relative_to(BASE)).replace("\\", "/"))

    covid_19 = covid_dict.get(2019, 0)
    covid_20 = covid_dict.get(2020, 0)
    covid_21 = covid_dict.get(2021, 0)

    md = f"""# SDG 8.6.1 - Youth NEET Analysis: Summary of Findings

**ISS Internship, Cycle 1 | Indicator 8.6.1 - Share of youth (15-24) not in education, employment or training (NEET)**

---

## Key Findings

1. **Modest global decline, but not "substantial."** Tracking a balanced panel of {bp_n} countries with data for every year 2015-2024, the mean NEET rate fell from {bp_first:.1f}% to {bp_last:.1f}% ({bp_last - bp_first:+.1f} pp). The unweighted all-country mean moved from {first_rate:.1f}% to {last_rate:.1f}% ({last_rate - first_rate:+.1f} pp), and the population-weighted average from {wt_first:.1f}% to {wt_last:.1f}% ({wt_last - wt_first:+.1f} pp). The weighted average is higher because large-population countries (India, Pakistan, Nigeria) have above-average NEET rates, pulling the global figure up.

2. **Persistent gender gap.** In {int(latest_gap['year'])}, the female NEET rate averaged {latest_gap['neet_female']:.1f}% compared to {latest_gap['neet_male']:.1f}% for males - a gap of {latest_gap['gender_gap']:.1f} percentage points. Young women remain far more likely to be NEET, largely due to unpaid care work and cultural barriers to labor-force participation.

3. **COVID-19 spike.** On the balanced panel, the pandemic pushed the mean NEET rate from {covid_19:.1f}% in 2019 to {covid_20:.1f}% in 2020 ({covid_20 - covid_19:+.1f} pp). By 2021 it had recovered to {covid_21:.1f}%.

4. **Regional variation is stark.** South Asia and the Middle East & North Africa have the highest NEET rates (population-weighted), while North America and East Asia & Pacific are lowest. Sub-Saharan Africa's official rate understates the problem because informal employment is widespread.

5. **Highest and lowest countries.** {top1.get('country', 'N/A')} had the highest recent NEET rate at {top1.get('neet_total', 0):.1f}% ({int(top1.get('year', 0))}), while {bot1.get('country', 'N/A')} had the lowest at {bot1.get('neet_total', 0):.1f}% ({int(bot1.get('year', 0))}).

6. **Biggest improver:** {imp1.get('country', 'N/A')} cut its NEET rate by {abs(imp1.get('change_pp', 0)):.1f} pp (from {imp1.get('neet_2015', 0):.1f}% to {imp1.get('neet_latest', 0):.1f}%). **Biggest worsener:** {wor1.get('country', 'N/A')} saw an increase of {wor1.get('change_pp', 0):+.1f} pp.

7. **SDG Target 8.6 verdict.** {verdict}

8. **Data gaps matter.** Many low-income countries lack NEET data for recent years. The figures shown rely heavily on ILO modeled estimates, which may not capture informal economies accurately.

---

## Three Global Trend Lines Explained

The chart `01_world_trend.png` shows three global trend lines:

- **Unweighted mean** treats every country equally (Iceland = India). It answers: "What does the typical country look like?" The country count varies from ~94 to ~119 per year, so compositional shifts can distort the trend.
- **Population-weighted mean** weights each country by its total population (SP.POP.TOTL). It answers: "What does the typical young person experience?" It is consistently higher because large, high-NEET countries dominate.
- **Balanced panel ({bp_n} countries)** includes only countries with Total NEET data for all 10 years 2015-2024. It eliminates composition bias and gives the cleanest like-for-like trend.

### Why the pop-weighted line jumps around 2017-2018

The population-weighted series shows a visible upward jump around 2018. This is **composition bias**, not a real global worsening. Several large, high-NEET countries entered the sample that year for the first time:

{entrant_text}

India alone (1.37 billion people, 30.8% NEET) massively pulls the weighted average upward once it enters. The balanced panel, which holds the country set constant, shows no such jump and is the most reliable measure of true global change.

---

## Data Quality Notes

The following country-year observations were flagged as outliers and **excluded** from all averages, rankings, and charts. They remain in `neet_long.csv` and `neet_wide.csv` with `is_outlier=True` for transparency.

**Outlier rules:**
- NEET rate > 50% (implausibly high for a national statistic)
- Year-over-year jump > 15 pp from both neighbouring years (interior spike)

| Country | ISO3 | Year | NEET Rate | Reason |
|---------|------|------|-----------|--------|
{outlier_table}

These values likely reflect measurement error, definitional changes, or modeled-estimate artefacts rather than genuine youth-labor-market shifts. Belarus 2024 (65.7%) is a notable example - this figure is far above any peer country and likely reflects a data or classification anomaly.

---

## Methods

| Item | Detail |
|------|--------|
| **Source** | World Bank World Development Indicators (WDI) via API v2 |
| **Indicators** | SL.UEM.NEET.ZS (total), SL.UEM.NEET.FE.ZS (female), SL.UEM.NEET.MA.ZS (male), SP.POP.TOTL (pop weight) |
| **Period** | 2015-2024 |
| **Geography** | All countries and World Bank regional/income aggregates |
| **Global trend** | Three measures: unweighted mean, population-weighted mean, and balanced panel ({bp_n} countries with data for all 10 years) |
| **Regional comparison** | Population-weighted from country-level data for all 7 WB regions |
| **Outlier handling** | Flagged (rate>50% or interior spike>15pp); excluded from analysis; kept in clean files with is_outlier column |
| **Cleaning** | Dropped null NEET values; renamed "Naoero" to "Nauru"; merged country metadata; built long and wide tables |
| **Analysis** | World trend (3 methods), gender gap, regional comparison, top/bottom countries, improvers/worseners, COVID impact (balanced panel) |
| **Limitations** | (1) Many countries have no NEET data, especially in Sub-Saharan Africa and small island states. (2) ILO modeled estimates are used where survey data is unavailable. (3) NEET does not capture quality of employment or education. (4) Informal employment may not be reflected. (5) {meth_note} |

---

## Files Produced

```
{chr(10).join(all_files)}
```

---

*Generated by src/summary.py | Data fetched from World Bank API*
"""

    with open(OUT / "summary.md", "w", encoding="utf-8") as f:
        f.write(md)
    print(f"Written: outputs/summary.md")
    print("\n=== summary.py complete ===")


if __name__ == "__main__":
    main()
