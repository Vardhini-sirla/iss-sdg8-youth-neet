# Story 04 – Gender Gap Trend

## Decision question
Where is the gender gap in youth NEET closing, where is it widening, and where is it stuck?

## Why it matters
A persistent gender gap means structural barriers — care work, social norms, early marriage — are keeping young women out of education and work at higher rates than young men. Knowing where the gap is moving (and where it is not) tells ISS where gender-targeted interventions are most needed.

## Data
- NEET rates by sex (SDG 8.6.1), 2015–latest, excluding flagged outliers
- Gender gap = female NEET − male NEET (pp)
- 125 countries with ≥3 observations

## Method
- OLS slope of gender gap on year for each country (positive = widening)
- Classified into: closing (5 most negative slopes), widening (5 most positive), stuck (gap >10 pp and |slope| < 0.5 pp/yr, top 5 by gap level)

## Key finding
Of 125 countries, 25 still have a gender gap above 10 pp; 9 of these are stuck (slope < 0.5 pp/yr), and 6 countries are seeing the gap actively widen.

## Supporting results

| Group    | Country          |   Slope (pp/yr) |   Latest Gap (pp) |
|:---------|:-----------------|----------------:|------------------:|
| Closing  | Venezuela, RB    |           -7.61 |            -13.94 |
| Closing  | Bangladesh       |           -3.98 |              8.85 |
| Closing  | Tuvalu           |           -1.93 |              2.24 |
| Closing  | Guinea-Bissau    |           -1.92 |              3.98 |
| Closing  | Samoa            |           -1.87 |              5.11 |
| Widening | Paraguay         |            1.95 |             17.31 |
| Widening | Mali             |            1.02 |             30.6  |
| Widening | Egypt, Arab Rep. |            0.88 |             20    |
| Widening | Armenia          |            0.87 |              6.04 |
| Widening | Kenya            |            0.65 |             12.56 |
| Stuck    | Pakistan         |           -0.45 |             42.83 |
| Stuck    | Senegal          |            0.1  |             17.02 |
| Stuck    | Ecuador          |           -0.18 |             16.89 |
| Stuck    | Guyana           |           -0.19 |             15.76 |
| Stuck    | Zimbabwe         |            0.15 |             14.28 |

## So what / recommendation
ISS should prioritise gender-specific programming in the "stuck" and "widening" countries. In stuck countries, existing interventions are not moving the needle — a different approach (e.g., care infrastructure, norm-change campaigns) is needed. In widening countries, the situation is actively deteriorating.

## Robustness check
Using a minimum of 4 observations instead of 3 reduces the sample but does not change the top-5 lists materially. The stuck category is robust to varying the slope threshold between 0.3 and 0.7 pp/yr.

## Limitations
- The slope is a linear fit and may miss non-linear dynamics (e.g., a gap that closed then reopened).
- Countries with data only in recent years may have unreliable slopes.
- The gap measures rates, not absolute numbers — a country with a 5 pp gap but a large youth population may have more affected women than a country with a 15 pp gap.
