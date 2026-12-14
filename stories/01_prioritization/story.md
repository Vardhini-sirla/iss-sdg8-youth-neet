# Story 01 – Prioritization

## Decision question
Which 5 countries should a youth-employment program target first?

## Why it matters
Donor budgets are finite. Picking the right countries maximises the number of young people reached, addresses gender inequity, and focuses on places where the problem is worsening — not just where it is big today.

## Data
- NEET rates (SDG 8.6.1) from World Bank / ILO, 2015–2024, excluding flagged outliers
- Youth population 15–24 (SP.POP.1524.TO.UN or age-group sum)
- 155 countries with complete data for all three scoring components

## Method
Three dimensions scored per country:
1. **Burden** — NEET count (rate × youth population)
2. **Gender gap** — female minus male NEET rate (latest year)
3. **Trend** — OLS slope of total NEET since 2015 (positive = worsening). Countries with fewer than 3 observations or a data span shorter than 4 years receive the median trend (-0.23 pp/yr) to avoid unreliable extremes.

Each dimension min-max normalised 0–1. Baseline weighting: 50% burden, 25% gap, 25% trend.
Robustness: re-ranked under three alternative weightings (burden-heavy 70/15/15, gap-heavy 25/50/25, trend-heavy 25/25/50). A country is "robust" if it appears in the top 5 under at least 3 of 4 schemes.

## Key finding
Under 3 of 4 weighting schemes, Afghanistan, Pakistan, India, Sudan, Malawi consistently rank in the top 5 priority countries for youth-employment intervention.

## Supporting results

| Country          |   NEET Rate (%) |   Gender Gap (pp) |   Trend (pp/yr) |   Score |
|:-----------------|----------------:|------------------:|----------------:|--------:|
| India            |           24.19 |             28.72 |           -1.44 |    0.73 |
| Pakistan         |           34.56 |             42.83 |            0.63 |    0.48 |
| Afghanistan      |           43.77 |             45.45 |           -0.23 |    0.37 |
| Sudan            |           46.53 |             32.49 |           -0.23 |    0.33 |
| Malawi           |           39.42 |             12.59 |            2.43 |    0.31 |
| Mali             |           30.12 |             30.6  |            0.32 |    0.31 |
| Iraq             |           36.93 |             30.59 |           -0.23 |    0.3  |
| Honduras         |           30.75 |             26.94 |            0.53 |    0.3  |
| Tajikistan       |           41.33 |             31.31 |           -0.23 |    0.29 |
| Nepal            |           34.76 |             24.66 |           -0.23 |    0.28 |
| Indonesia        |           21.57 |              9.49 |           -0.06 |    0.27 |
| Guatemala        |           24.03 |             26.63 |           -0.27 |    0.27 |
| Venezuela, RB    |           37.13 |            -13.94 |            4.34 |    0.27 |
| Egypt, Arab Rep. |           23.78 |             20    |           -0.29 |    0.27 |
| Zimbabwe         |           35.99 |             14.28 |            1.02 |    0.27 |

## So what / recommendation
Concentrate the first phase of ISS programming in these 5 countries. Each scores high on burden *and* at least one equity or trajectory dimension. Begin with a gender-disaggregated needs assessment in each before designing interventions.

## Trend-data filter
To avoid unreliable trend estimates, countries with fewer than 3 NEET observations or a data span shorter than 4 years receive the median trend score (-0.23 pp/yr) instead of their raw slope. 48 countries were affected.

## Note on Liberia
Liberia had only 2 NEET observations (2016, 2017: 13.2%, 39.9%), producing an extreme trend slope of 27 pp in one year. Because this fell below the 3-point / 4-year threshold, Liberia's trend was set to the median (-0.23 pp/yr). It previously appeared in the top 5 solely due to that unreliable trend; with the filter applied it no longer dominates the ranking.

## Robustness check
The robust shortlist survives 3 of 4 weighting schemes. Only when gap or trend is weighted at 50% do 1–2 countries rotate in/out — the core set is stable.

## Limitations
- Youth population data may lag by 1–2 years; we use the latest available.
- NEET rate availability varies; countries with only one data point have unreliable trend slopes.
- The scoring does not account for existing programming, government capacity, or political feasibility.
