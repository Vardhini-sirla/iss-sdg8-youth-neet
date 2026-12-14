# SDG 8.6.1 - Youth NEET Analysis: Summary of Findings

**ISS Internship, Cycle 1 | Indicator 8.6.1 - Share of youth (15-24) not in education, employment or training (NEET)**

---

## Key Findings

1. **Modest global decline, but not "substantial."** Tracking a balanced panel of 64 countries with data for every year 2015-2024, the mean NEET rate fell from 15.9% to 12.8% (-3.1 pp). The unweighted all-country mean moved from 17.8% to 16.5% (-1.4 pp), and the population-weighted average from 18.6% to 18.6% (-0.1 pp). The weighted average is higher because large-population countries (India, Pakistan, Nigeria) have above-average NEET rates, pulling the global figure up.

2. **Persistent gender gap.** In 2024, the female NEET rate averaged 18.9% compared to 14.0% for males - a gap of 4.9 percentage points. Young women remain far more likely to be NEET, largely due to unpaid care work and cultural barriers to labor-force participation.

3. **COVID-19 spike.** On the balanced panel, the pandemic pushed the mean NEET rate from 14.3% in 2019 to 15.9% in 2020 (+1.5 pp). By 2021 it had recovered to 14.8%.

4. **Regional variation is stark.** South Asia and the Middle East & North Africa have the highest NEET rates (population-weighted), while North America and East Asia & Pacific are lowest. Sub-Saharan Africa's official rate understates the problem because informal employment is widespread.

5. **Highest and lowest countries.** Vanuatu had the highest recent NEET rate at 47.5% (2020), while Iceland had the lowest at 4.0% (2024).

6. **Biggest improver:** Armenia cut its NEET rate by 15.4 pp (from 35.6% to 20.2%). **Biggest worsener:** Lao PDR saw an increase of +15.7 pp.

7. **SDG Target 8.6 verdict.** Using a balanced panel of 64 countries tracked every year from 2015 to 2024: the mean NEET rate went from 15.9% in 2015 to 15.9% in 2020 (-0.0 pp), then to 12.8% in 2024 (-3.1 pp overall). The world did NOT meet SDG target 8.6's goal to 'substantially reduce' youth NEET by 2020.

8. **Data gaps matter.** Many low-income countries lack NEET data for recent years. The figures shown rely heavily on ILO modeled estimates, which may not capture informal economies accurately.

---

## Three Global Trend Lines Explained

The chart `01_world_trend.png` shows three global trend lines:

- **Unweighted mean** treats every country equally (Iceland = India). It answers: "What does the typical country look like?" The country count varies from ~94 to ~119 per year, so compositional shifts can distort the trend.
- **Population-weighted mean** weights each country by its total population (SP.POP.TOTL). It answers: "What does the typical young person experience?" It is consistently higher because large, high-NEET countries dominate.
- **Balanced panel (64 countries)** includes only countries with Total NEET data for all 10 years 2015-2024. It eliminates composition bias and gives the cleanest like-for-like trend.

### Why the pop-weighted line jumps around 2017-2018

The population-weighted series shows a visible upward jump around 2018. This is **composition bias**, not a real global worsening. Several large, high-NEET countries entered the sample that year for the first time:

  - India (pop 1375M, NEET 30.8%)
  - Pakistan (pop 227M, NEET 31.0%)
  - Burkina Faso (pop 20M, NEET 41.0%)
  - Chad (pop 16M, NEET 37.0%)
  - Sierra Leone (pop 8M, NEET 25.9%)
  - Namibia (pop 3M, NEET 31.9%)

India alone (1.37 billion people, 30.8% NEET) massively pulls the weighted average upward once it enters. The balanced panel, which holds the country set constant, shows no such jump and is the most reliable measure of true global change.

---

## Data Quality Notes

The following country-year observations were flagged as outliers and **excluded** from all averages, rankings, and charts. They remain in `neet_long.csv` and `neet_wide.csv` with `is_outlier=True` for transparency.

**Outlier rules:**
- NEET rate > 50% (implausibly high for a national statistic)
- Year-over-year jump > 15 pp from both neighbouring years (interior spike)

| Country | ISO3 | Year | NEET Rate | Reason |
|---------|------|------|-----------|--------|
| Afghanistan | AFG | 2020 | 53.8% | rate>50% |
| Belarus | BLR | 2024 | 65.7% | rate>50% |
| Djibouti | DJI | 2017 | 51.0% | rate>50% |
| Kiribati | KIR | 2019 | 52.0% | rate>50% |
| Kiribati | KIR | 2020 | 53.7% | rate>50% |
| Nauru | NRU | 2024 | 50.4% | rate>50% |
| Niger | NER | 2017 | 68.7% | rate>50% |
| Somalia, Fed. Rep. | SOM | 2022 | 51.0% | rate>50% |

These values likely reflect measurement error, definitional changes, or modeled-estimate artefacts rather than genuine youth-labor-market shifts. Belarus 2024 (65.7%) is a notable example - this figure is far above any peer country and likely reflects a data or classification anomaly.

---

## Methods

| Item | Detail |
|------|--------|
| **Source** | World Bank World Development Indicators (WDI) via API v2 |
| **Indicators** | SL.UEM.NEET.ZS (total), SL.UEM.NEET.FE.ZS (female), SL.UEM.NEET.MA.ZS (male), SP.POP.TOTL (pop weight) |
| **Period** | 2015-2024 |
| **Geography** | All countries and World Bank regional/income aggregates |
| **Global trend** | Three measures: unweighted mean, population-weighted mean, and balanced panel (64 countries with data for all 10 years) |
| **Regional comparison** | Population-weighted from country-level data for all 7 WB regions |
| **Outlier handling** | Flagged (rate>50% or interior spike>15pp); excluded from analysis; kept in clean files with is_outlier column |
| **Cleaning** | Dropped null NEET values; renamed "Naoero" to "Nauru"; merged country metadata; built long and wide tables |
| **Analysis** | World trend (3 methods), gender gap, regional comparison, top/bottom countries, improvers/worseners, COVID impact (balanced panel) |
| **Limitations** | (1) Many countries have no NEET data, especially in Sub-Saharan Africa and small island states. (2) ILO modeled estimates are used where survey data is unavailable. (3) NEET does not capture quality of employment or education. (4) Informal employment may not be reflected. (5) Global trends are shown three ways: (1) unweighted country mean (varying sample), (2) population-weighted mean using SP.POP.TOTL, and (3) a balanced panel of 64 countries with Total NEET data for every year 2015-2024. Regional comparisons are population-weighted from country-level data. The World Bank does not publish a 'World' NEET aggregate. |

---

## Files Produced

```
data/raw/countries.csv
data/raw/countries.json
data/raw/neet_all_raw.csv
data/raw/NY.GDP.MKTP.KD.ZG.csv
data/raw/NY.GDP.MKTP.KD.ZG.json
data/raw/NY.GDP.PCAP.CD.csv
data/raw/NY.GDP.PCAP.CD.json
data/raw/SE.SEC.CMPT.LO.ZS.csv
data/raw/SE.SEC.CMPT.LO.ZS.json
data/raw/SL.EMP.VULN.ZS.csv
data/raw/SL.EMP.VULN.ZS.json
data/raw/SL.TLF.ACTI.1524.FE.ZS.csv
data/raw/SL.TLF.ACTI.1524.FE.ZS.json
data/raw/SL.TLF.ACTI.1524.MA.ZS.csv
data/raw/SL.TLF.ACTI.1524.MA.ZS.json
data/raw/SL.TLF.ACTI.1524.ZS.csv
data/raw/SL.TLF.ACTI.1524.ZS.json
data/raw/SL.UEM.1524.FE.ZS.csv
data/raw/SL.UEM.1524.FE.ZS.json
data/raw/SL.UEM.1524.MA.ZS.csv
data/raw/SL.UEM.1524.MA.ZS.json
data/raw/SL.UEM.1524.ZS.csv
data/raw/SL.UEM.1524.ZS.json
data/raw/SL.UEM.NEET.FE.ZS.csv
data/raw/SL.UEM.NEET.FE.ZS.json
data/raw/SL.UEM.NEET.MA.ZS.csv
data/raw/SL.UEM.NEET.MA.ZS.json
data/raw/SL.UEM.NEET.ZS.csv
data/raw/SL.UEM.NEET.ZS.json
data/raw/SP.POP.1524.TO.UN.csv
data/raw/SP.POP.1524.TO.UN.json
data/raw/SP.POP.TOTL.csv
data/raw/SP.POP.TOTL.json
data/clean/coverage.csv
data/clean/neet_long.csv
data/clean/neet_wide.csv
data/clean/no_data_countries.csv
data/clean/outliers.csv
outputs/charts/01_world_trend.png
outputs/charts/02_gender_gap.png
outputs/charts/03_regions_2015_vs_latest.png
outputs/charts/04_top_bottom_countries.png
outputs/charts/05_improvers_worseners.png
outputs/charts/06_covid_spike.png
outputs/tableau/neet_tableau.csv
outputs/tableau/neet_workbook.xlsx
outputs/analysis_results.json
outputs/dashboard.html
outputs/podcast_script.md
outputs/reflection.md
outputs/summary.md
src/analyze.py
src/charts.py
src/clean.py
src/dashboard.py
src/export.py
src/fetch.py
src/run_all.py
src/story_common.py
src/summary.py
```

---

*Generated by src/summary.py | Data fetched from World Bank API*
