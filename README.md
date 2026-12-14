# Youth NEET — SDG 8.6.1 Analysis (2015–2024)

**A data-driven look at youth not in education, employment, or training across 180+ countries, with a 64-country balanced panel to cut through composition bias.**

*Includes 10 decision-focused analyses: prioritization, decomposition, panel regression, forecasting with uncertainty and missing-data analysis. Plus 5 interactive visualization stories with live Plotly charts on GitHub Pages.*

[![Live Dashboard](https://img.shields.io/badge/Live_Dashboard-GitHub_Pages-blue)](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-3.1-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.11-11557c)
![Plotly](https://img.shields.io/badge/Plotly-7.2-3F4F75?logo=plotly&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

> **[Live dashboard →](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/)**

---

## The Question

SDG Target 8.6 called on the world to **"substantially reduce the proportion of youth not in education, employment or training"** by 2020. Did it happen?

## Key Findings

1. **No substantial reduction by the 2020 deadline.** Tracking a balanced panel of 64 countries with data for every year 2015–2024, the mean NEET rate was **15.9% in both 2015 and 2020** (0.0 pp change). Progress came _after_ the target year — falling to **12.8% by 2024** (−3.1 pp overall).

2. **Persistent gender gap.** In 2024, the female NEET rate averaged **18.9%** compared to **14.0%** for males — a gap of **4.9 percentage points**. Young women remain far more likely to be NEET, largely due to unpaid care work and cultural barriers to labor-force participation.

3. **COVID-19 spike and recovery.** The pandemic pushed the balanced-panel mean from 14.4% in 2019 to 15.9% in 2020 (+1.5 pp). By 2021 it had recovered to 14.8%.

4. **Regional variation is stark.** South Asia (23.2%) and Middle East & North Africa (22.9%) have the highest population-weighted NEET rates; Europe & Central Asia (11.5%) and North America (11.7%) the lowest.

5. **Biggest mover: Armenia** cut its NEET rate by 15.4 pp (35.6% → 20.2%). **Biggest worsener: Lao PDR** saw a +15.7 pp increase.

![Global Youth NEET Trend](outputs/charts/01_world_trend.png)
*Three trend lines expose composition bias: the pop-weighted mean jumps in 2018 when India (1.37B people, 30.8% NEET) enters the sample. The balanced panel (green) is the cleanest like-for-like comparison.*

![Gender Gap](outputs/charts/02_gender_gap.png)
*The female–male NEET gap has narrowed slightly but remains ~5 pp in 2024.*

![Regions 2015 vs Latest](outputs/charts/03_regions_2015_vs_latest.png)
*Every World Bank region improved, but Sub-Saharan Africa's official rate likely understates the problem due to widespread informal employment.*

![COVID Impact](outputs/charts/06_covid_spike.png)
*The balanced panel isolates COVID's true impact: a +1.5 pp spike in 2020, fully recovered by 2022.*

---

## 10 Decision Stories

Each story answers a decision a nonprofit (ISS) would face, backed by reproducible analysis and a Medium-ready article draft. Code, charts, and write-ups live in `stories/NN_slug/`.

| # | Decision Question | Key Finding | Method | Links |
|---|-------------------|-------------|--------|-------|
| 1 | Which 5 countries should a youth-employment programme target? | Afghanistan, Pakistan, India, Sudan, Malawi rank top 5 under 3 of 4 weighting schemes | Min-max scoring on burden, gender gap, trend (≥3 pts / 4 yr minimum); 4 robustness weightings | [story](stories/01_prioritization/story.md) · [article](stories/01_prioritization/article.md) |
| 2 | How did COVID-19 affect NEET by sex, and who recovered? | 69% of countries recovered female NEET to pre-COVID levels vs 54% for males by 2023 | 2019-2020-2023 change by sex and region across 102 countries | [story](stories/02_shock_recovery/story.md) · [article](stories/02_shock_recovery/article.md) |
| 3 | Is high NEET driven by unemployment or inactivity? | Median 76% of youth NEET is inactivity, not unemployment; 20 countries are inactivity-driven | NEET decomposition via youth unemployment + LFPR, 159 countries | [story](stories/03_unemp_vs_inactivity/story.md) · [article](stories/03_unemp_vs_inactivity/article.md) |
| 4 | Where is the gender gap closing, widening, or stuck? | 25 countries have a gender gap above 10 pp; 9 are stuck, 6 are widening | Per-country OLS slope of gender gap 2015-latest, 125 countries | [story](stories/04_gender_gap_trend/story.md) · [article](stories/04_gender_gap_trend/article.md) |
| 5 | Which countries beat expectations given their income? | Income explains only 35% of NEET variation (R²=0.35); Burundi is 24.8 pp below prediction | OLS of NEET on log GDP pc, 169 countries | [story](stories/05_positive_deviance/story.md) · [article](stories/05_positive_deviance/article.md) |
| 6 | Are high-NEET countries catching up? | Beta convergence slope = -0.25; high-NEET countries saw larger declines since 2015 | Beta convergence (change vs level) + sigma convergence (std dev over time) | [story](stories/06_convergence/story.md) · [article](stories/06_convergence/article.md) |
| 7 | Growth and youth NEET move together — but growth doesn't predict next year | 1 pp GDP growth associated with 0.20 pp NEET decrease same year (p<0.001); no lagged effect | Country fixed-effects panel regression, 145 countries, clustered SEs | [story](stories/07_leading_indicator/story.md) · [article](stories/07_leading_indicator/article.md) |
| 8 | Does school completion reduce NEET beyond income? | Partial r = 0.11 (p=0.16); completion-NEET link not significant after income control | OLS with HC1 robust SEs: NEET ~ completion + log GDP pc, 153 countries | [story](stories/08_cross_goal/story.md) · [article](stories/08_cross_goal/article.md) |
| 9 | Which countries risk NEET above 20% in 2030? | 37 countries have >50% probability of exceeding 20% NEET in 2030 | Log-linear trend + 2,000-draw bootstrap per country; COVID sensitivity check | [story](stories/09_forecast_2030/story.md) · [article](stories/09_forecast_2030/article.md) |
| 10 | Does missing data bias the global NEET average? | 60 of 217 countries lack data; imputing by income-group median shifts the global average by only +0.1 pp | Comparison of reporting vs non-reporting countries; income-group median imputation | [story](stories/10_data_risk/story.md) · [article](stories/10_data_risk/article.md) |

### Selected Charts

![Prioritization: Top 15 countries by composite score](stories/01_prioritization/prioritization.png)
*Robust top 5 (orange) appear in the top 5 under at least 3 of 4 weighting schemes.*

![Leading Indicator: GDP growth effect on NEET](stories/07_leading_indicator/leading_indicator.png)
*Growth and youth NEET move together the same year, but growth doesn't predict next year's NEET.*

![Forecast 2030: Bootstrap intervals for closest calls](stories/09_forecast_2030/forecast_2030.png)
*20 countries where the 2030 outcome is most uncertain, coloured by probability of exceeding 20%.*

---

## Visual Gallery

Five visualization stories with interactive Plotly charts hosted on GitHub Pages. Each includes a static PNG, a design write-up (`story.md`), and a Medium article draft (`article.md`).

| | |
|---|---|
| [![Animated Map](stories/11_animated_map/animated_map.png)](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/11_animated_map.html) | **11. Animated Map** — Choropleth of NEET by country, 2015–2024, with year slider. 81% of countries improved. [Live](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/11_animated_map.html) · [story](stories/11_animated_map/story.md) · [article](stories/11_animated_map/article.md) |
| [![Gapminder Bubbles](stories/12_gapminder_bubbles/gapminder_bubbles.png)](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/12_gapminder_bubbles.html) | **12. Gapminder Bubbles** — GDP pc vs NEET, bubble = population, animated by year. 30 of 97 countries still above 20%. [Live](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/12_gapminder_bubbles.html) · [story](stories/12_gapminder_bubbles/story.md) · [article](stories/12_gapminder_bubbles/article.md) |
| [![Heatmap](stories/13_heatmap/heatmap.png)](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/13_heatmap.html) | **13. Heatmap** — 40 highest-NEET countries, clustered by trajectory. 2020 column marked. [Live](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/13_heatmap.html) · [story](stories/13_heatmap/story.md) · [article](stories/13_heatmap/article.md) |
| [![Bump Chart](stories/14_bump_chart/bump_chart.png)](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/14_bump_chart.html) | **14. Bump Chart** — Regional NEET rankings over time. South Asia shifted 2 positions. [Live](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/14_bump_chart.html) · [story](stories/14_bump_chart/story.md) · [article](stories/14_bump_chart/article.md) |
| [![Distribution](stories/15_distribution/distribution.png)](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/15_distribution.html) | **15. Distribution** — Ridgeline of country NEET distributions by year (balanced panel, 64 countries). Median fell 14.3% to 11.8%; spread narrowed. [Live](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/15_distribution.html) · [story](stories/15_distribution/story.md) · [article](stories/15_distribution/article.md) |

---

## Methods

| Item | Detail |
|------|--------|
| **Data source** | World Bank World Development Indicators (WDI) via API v2 (no key required); underlying data from ILO modeled estimates |
| **Indicators** | `SL.UEM.NEET.ZS` (total), `.FE.ZS` (female), `.MA.ZS` (male), `SP.POP.TOTL` (population weight) |
| **Period** | 2015–2024 |
| **Balanced panel** | 64 countries with Total NEET data for all 10 years — eliminates composition bias from countries entering/exiting the sample |
| **Three averages** | Unweighted mean (every country equal), population-weighted mean (weights by SP.POP.TOTL), balanced-panel mean |
| **Regional analysis** | Population-weighted from country-level data for all 7 World Bank regions |
| **Outlier rules** | NEET rate > 50% or year-over-year spike > 15 pp from both neighbors → **flagged, not deleted** (kept with `is_outlier=True` for transparency). 8 country-years flagged. |

## Limitations

- The 64-country balanced panel skews toward upper-middle and high-income countries with better statistical capacity; low-income countries are under-represented.
- Population weights use total population (`SP.POP.TOTL`) as a proxy — no standalone 15–24 population indicator is available in WDI.
- NEET ignores job quality: a youth in precarious informal work counts as "employed."
- Many Sub-Saharan African and small-island countries lack recent NEET data entirely.

---

## Project Structure

```
iss-sdg8-youth-neet/
├── data/
│   ├── raw/              # Raw API responses (gitignored, re-fetch via src/fetch.py)
│   └── clean/            # Cleaned long & wide tables, coverage, outliers
├── outputs/
│   ├── charts/           # 6 PNG charts at 150 dpi
│   ├── tableau/          # Tableau-ready CSV + Excel workbook
│   ├── dashboard.html    # Interactive Plotly dashboard (self-contained)
│   ├── summary.md        # Detailed findings write-up
│   └── analysis_results.json
├── stories/              # 10 decision analyses + 5 visualization stories
│   ├── 01_prioritization/  # analysis.py, chart PNGs, story.md, article.md
│   ├── ...
│   ├── 10_data_risk/
│   ├── 11_animated_map/    # + interactive HTML in docs/viz/
│   ├── ...
│   └── 15_distribution/
├── docs/
│   ├── index.html        # GitHub Pages (copy of dashboard.html)
│   └── viz/              # Interactive Plotly charts (11-15)
├── src/
│   ├── run_all.py        # Pipeline orchestrator (includes stories)
│   ├── story_common.py   # Shared helpers for decision stories
│   ├── fetch.py          # World Bank API data download
│   ├── clean.py          # Data cleaning, outlier flagging, reshaping
│   ├── analyze.py        # Statistical analysis
│   ├── charts.py         # Chart generation (matplotlib)
│   ├── dashboard.py      # Interactive dashboard (Plotly)
│   ├── export.py         # Tableau/Excel export
│   └── summary.py        # Summary report writer
├── STORIES_PLAN.md       # Story tracker with status and session log
├── requirements.txt
├── LICENSE
└── README.md
```

## How to Run

```bash
# Clone and set up
git clone https://github.com/Vardhini-sirla/iss-sdg8-youth-neet.git
cd iss-sdg8-youth-neet
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# Install and run
pip install -r requirements.txt
python src/run_all.py
```

This fetches data from the World Bank API, cleans it, runs the analysis, generates charts, exports Tableau-ready files, writes a summary, and builds the interactive dashboard — all in one command.

---

## Context

Completed as a **Data Analytics & Research Intern** at **International Sibling Society** (Fall 2026).

---

## Decisions Made During Repo Preparation

- `data/raw/` is gitignored — it's fully re-downloadable via `src/fetch.py` (World Bank API, no key required).
- `data/clean/` is committed (all files < 1 MB) so the repo is usable without running the pipeline.
- `dashboard.py` was added to `run_all.py` so the full pipeline now includes dashboard generation.
- `plotly` and `numpy` were added to `requirements.txt` (used by `dashboard.py` and `clean.py` respectively but previously unlisted).
- All dependency versions pinned to the versions used during development.

## License

[MIT](LICENSE) — Vardhini Sirla, 2026
