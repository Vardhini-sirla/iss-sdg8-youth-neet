# Story 09 -- Forecast 2030

## Decision question
Which countries risk NEET above 20% in 2030?

## Why it matters
A 20% NEET rate means one in five young people is disengaged from education and work. Identifying countries on that trajectory now gives ISS and partners time to intervene before the problem becomes entrenched.

## Data
- NEET rates (SDG 8.6.1), 2015--latest, excluding flagged outliers
- 125 countries with at least 3 observations for trend estimation

## Method
Per-country log-linear trend (log(NEET) on year). Bootstrap (2000 resamples of residuals) to construct a 2030 prediction interval. P(above 20%) = share of bootstrap draws above 20%.

Sensitivity check: re-run excluding 2020--21 (COVID years) to test whether the pandemic distorts the trend.

## Key finding
Of 125 countries, 37 have a >50% probability of NEET above 20% in 2030; 32 have a >75% probability. Excluding 2020-21 from the trend shifts median forecasts by a median of 0.3 pp.

## Supporting results

| Country       |   Latest NEET (%) |   Median 2030 (%) |   P(>20%) |
|:--------------|------------------:|------------------:|----------:|
| Botswana      |              38   |              45.4 |       100 |
| Colombia      |              23.2 |              27.2 |       100 |
| Honduras      |              30.8 |              35.1 |       100 |
| Namibia       |              31.6 |              30   |       100 |
| Mali          |              30.1 |              33.8 |       100 |
| Malawi        |              39.4 |              61.7 |       100 |
| Kenya         |              18.5 |              35.4 |       100 |
| Jordan        |              29.4 |              23.3 |       100 |
| Samoa         |              30.1 |              33.4 |       100 |
| Venezuela, RB |              37.1 |             173.1 |       100 |

## So what / recommendation
Countries with P(>20%) above 75% are on a near-certain trajectory toward high NEET unless something changes. These should be flagged for intensive programming. Countries in the 25--75% range are "close calls" where modest interventions could tip the outcome.

## Robustness check
Excluding 2020--21 from the trend changes median forecasts by a median of 0.3 pp, suggesting the COVID spike does not dominate the long-run trend for most countries.

## Limitations
- Log-linear extrapolation assumes the past trend continues -- a strong assumption over a 6--15 year horizon.
- Bootstrap intervals reflect trend uncertainty, not structural breaks (wars, policy changes, pandemics).
- Countries with few data points have wide intervals that may not be practically useful.
