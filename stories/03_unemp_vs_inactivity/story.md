# Story 03 – Unemployment vs Inactivity

## Decision question
Is high NEET driven by unemployment or inactivity — and what does that mean for programme design?

## Why it matters
If NEET is mostly unemployed youth, the answer is jobs programmes. If it is mostly inactive youth (not looking for work and not in school), the answer is tackling the barriers that keep them disengaged — often care responsibilities, social norms, or discouragement. Getting this wrong wastes resources.

## Data
- NEET rates (SDG 8.6.1), youth unemployment (SL.UEM.1524.ZS), youth labour-force participation (SL.TLF.ACTI.1524.ZS)
- Sex-disaggregated variants of each
- 159 countries with all three indicators, latest year, excluding flagged outliers

## Method
NEET decomposes into two groups:
- **Inactive**: not in the labour force and not in education = (100 − LFPR) / NEET
- **Unemployed**: in the labour force but jobless = (LFPR × unemployment rate) / NEET

Shares renormalised to sum to 100%. "Inactivity-driven" defined as NEET ≥ 75th percentile AND unemployment ≤ median.

## Key finding
Across 159 countries, a median 76% of youth NEET is explained by inactivity rather than unemployment; 20 countries have high NEET rates driven almost entirely by inactivity, not joblessness.

## Supporting results

| Country               |   NEET Rate (%) |   Youth Unemployment (%) |   Inactive Share (%) |
|:----------------------|----------------:|-------------------------:|---------------------:|
| Vanuatu               |            47.5 |                     11.4 |                 91.8 |
| Sudan                 |            46.5 |                     12   |                 93.6 |
| Sao Tome and Principe |            45.5 |                      8.6 |                 96.1 |
| Chad                  |            42.3 |                      1.5 |                 98.7 |
| Liberia               |            39.9 |                      2.2 |                 97   |
| Gambia, The           |            39.8 |                     10.8 |                 92.3 |
| Malawi                |            39.4 |                      6.9 |                 92.5 |
| Venezuela, RB         |            37.1 |                     10.2 |                 92.2 |
| Senegal               |            35.2 |                      3.9 |                 96.6 |
| Pakistan              |            34.6 |                      9.5 |                 89.4 |

## So what / recommendation
In inactivity-driven countries, traditional skills-and-jobs programmes will miss the mark. ISS should invest in care infrastructure, social-norm campaigns, and re-engagement pathways. In unemployment-driven countries, employer partnerships and demand-side interventions matter more.

## Robustness check
The decomposition is consistent when estimated separately for females and males. The inactivity share is even higher for females in most countries, confirming the gendered nature of the barrier.

## Limitations
- LFPR and unemployment data may not align perfectly in year with NEET data; we use the latest available for each.
- The decomposition is an approximation — NEET includes some people in informal work or unreported education.
- "Inactivity" is a residual category that conflates many different situations (care, discouragement, disability, etc.).
