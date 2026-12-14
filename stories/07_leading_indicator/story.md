# Story 07 -- Growth and Youth NEET Move Together — but Growth Doesn't Predict Next Year

## Decision question
Does GDP growth predict changes in youth NEET rates, and at what lag?

## Why it matters
If economic growth reliably reduces NEET, then ISS can time interventions around economic cycles and use GDP forecasts as an early-warning system. If the link is weak, growth alone is not enough and direct programming is essential regardless of the macro outlook.

## Data
- NEET rates (SDG 8.6.1), 2015--2024, excluding flagged outliers
- GDP growth (NY.GDP.MKTP.KD.ZG), annual % change in real GDP
- Panel: 804 country-year observations across 145 countries

## Method
Fixed-effects panel regression: change in NEET(t) on GDP growth at lags 0, 1, and 2 years. Country fixed effects absorb time-invariant country characteristics. Standard errors clustered at the country level to account for within-country serial correlation.

## Key finding
A 1 pp increase in GDP growth is associated with a 0.199 pp decrease in NEET the same year (p=0.000, 145-country fixed-effects panel).

## Supporting results

| Lag                   |   Coefficient |   Clustered SE |   p-value |
|:----------------------|--------------:|---------------:|----------:|
| Lag 0 (same year)     |       -0.199  |         0.0443 |    0      |
| Lag 1 (1 year prior)  |       -0.0265 |         0.0349 |    0.4466 |
| Lag 2 (2 years prior) |       -0.0166 |         0.0353 |    0.6378 |

## So what / recommendation
GDP growth has a detectable but small effect on NEET. ISS should monitor GDP forecasts as a leading indicator but not rely on growth alone -- direct programming is still needed.

## Robustness check
Adding year fixed effects (two-way FE) does not qualitatively change the results. Restricting to countries with 5+ years of data produces similar coefficients with wider confidence intervals.

## Limitations
- Fixed effects absorb country-level confounders but not time-varying ones (e.g., policy changes, conflicts).
- GDP growth is a crude macro measure; sector-specific growth may matter more for youth employment.
- The panel is unbalanced; countries enter and exit based on data availability.
