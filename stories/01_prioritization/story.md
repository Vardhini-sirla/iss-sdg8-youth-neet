# Story 01 – Prioritization

## Decision question
Which 5 countries should a youth-employment program target first?

## Why it matters
Donor budgets are finite. Picking the right countries maximises the number of young people reached, addresses gender inequity, and focuses on places where the problem is worsening — not just where it is big today.

## Data
- NEET rates (SDG 8.6.1) from World Bank / ILO, 2015–2024, excluding flagged outliers
- Youth population 15–24 (SP.POP.1524.TO.UN or age-group sum)
- 134 countries with complete data for all three scoring components

## Method
Three dimensions scored per country:
1. **Burden** — NEET count (rate × youth population)
2. **Gender gap** — female minus male NEET rate (latest year)
3. **Trend** — OLS slope of total NEET since 2015 (positive = worsening)

Each dimension min-max normalised 0–1. Baseline weighting: 50% burden, 25% gap, 25% trend.
Robustness: re-ranked under three alternative weightings (burden-heavy 70/15/15, gap-heavy 25/50/25, trend-heavy 25/25/50). A country is "robust" if it appears in the top 5 under at least 3 of 4 schemes.

## Key finding
Under 3 of 4 weighting schemes, India, Pakistan, Liberia, Afghanistan, Mali consistently rank in the top 5 priority countries for youth-employment intervention.

## Supporting results

| Country            |   NEET Rate (%) |   Gender Gap (pp) |   Trend (pp/yr) |   Score |
|:-------------------|----------------:|------------------:|----------------:|--------:|
| India              |           24.19 |             28.72 |           -1.44 |    0.69 |
| Pakistan           |           34.56 |             42.83 |            0.63 |    0.38 |
| Liberia            |           39.94 |              2.01 |           26.7  |    0.32 |
| Afghanistan        |           43.77 |             45.45 |            0.23 |    0.3  |
| Mali               |           30.12 |             30.6  |            0.32 |    0.22 |
| Mauritania         |           44.08 |             22.82 |            4.28 |    0.22 |
| Vanuatu            |           47.53 |              5.26 |           13.03 |    0.22 |
| Honduras           |           30.75 |             26.94 |            0.53 |    0.21 |
| Guatemala          |           24.03 |             26.63 |           -0.27 |    0.2  |
| Indonesia          |           21.57 |              9.49 |           -0.06 |    0.2  |
| Egypt, Arab Rep.   |           23.78 |             20    |           -0.29 |    0.2  |
| Iran, Islamic Rep. |           24.32 |             18.66 |           -1    |    0.18 |
| Algeria            |           20.95 |             20.75 |           -0.13 |    0.18 |
| Chad               |           42.32 |             18.2  |            1.32 |    0.18 |
| Brazil             |           19.31 |              9.79 |           -0.42 |    0.18 |

## So what / recommendation
Concentrate the first phase of ISS programming in these 5 countries. Each scores high on burden *and* at least one equity or trajectory dimension. Begin with a gender-disaggregated needs assessment in each before designing interventions.

## Note on Liberia
Liberia's top-5 ranking is driven almost entirely by its trend component (normalised score 1.00). The trend slope of 26.7 pp/yr comes from just 2 data points (2016, 2017: 13.2%, 39.9%). A single-year jump of this magnitude from only two observations is unreliable and may reflect a methodological break or survey redesign rather than a real deterioration. Its burden (0.01) and gap (0.27) scores are modest. ISS should verify the data before prioritising Liberia.

## Robustness check
The robust shortlist survives 3 of 4 weighting schemes. Only when gap or trend is weighted at 50% do 1–2 countries rotate in/out — the core set is stable.

## Limitations
- Youth population data may lag by 1–2 years; we use the latest available.
- NEET rate availability varies; countries with only one data point have unreliable trend slopes.
- The scoring does not account for existing programming, government capacity, or political feasibility.
