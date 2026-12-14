# Story 06 -- Convergence

## Decision question
Are high-NEET countries catching up with low-NEET countries, or is the gap widening?

## Why it matters
If convergence is happening, the worst-off countries are improving faster than the rest -- existing momentum may be enough. If not, targeted intervention is needed to prevent a permanent divide.

## Data
- NEET rates (SDG 8.6.1), 2015--latest, excluding flagged outliers
- 89 countries with 2015 data and a latest observation at least 3 years later

## Method
- **Beta convergence**: OLS of change (latest - 2015) on 2015 level. A negative slope means higher-NEET countries improved more.
- **Sigma convergence**: cross-country standard deviation of NEET by year. A falling trend means countries are becoming more alike.

## Key finding
Beta convergence slope is -0.25 (catching up): countries starting with higher NEET in 2015 saw larger declines. Cross-country spread (sigma) is narrowing at 0.07 pp/year.

## Supporting results

| Group           | Country                |   NEET 2015 (%) |   NEET Latest (%) |   Change (pp) |
|:----------------|:-----------------------|----------------:|------------------:|--------------:|
| Highest 2015    | Kiribati               |            46.9 |              35.4 |         -11.5 |
| Highest 2015    | Zambia                 |            41.4 |              26.7 |         -14.7 |
| Highest 2015    | Senegal                |            36.3 |              35.2 |          -1.1 |
| Highest 2015    | Armenia                |            35.6 |              20.2 |         -15.4 |
| Highest 2015    | Iran, Islamic Rep.     |            32.7 |              24.3 |          -8.4 |
| Largest decline | Armenia                |            35.6 |              20.2 |         -15.4 |
| Largest decline | Zambia                 |            41.4 |              26.7 |         -14.7 |
| Largest decline | Bosnia and Herzegovina |            28.3 |              14.3 |         -14   |
| Largest decline | Georgia                |            27.4 |              14.7 |         -12.7 |
| Largest decline | Kiribati               |            46.9 |              35.4 |         -11.5 |

## So what / recommendation
Convergence is real but modest. ISS can build on existing momentum in high-NEET countries, but should not assume the problem will solve itself.

## Robustness check
Restricting to countries with data in both 2015 and 2023 (balanced panel) yields a similar beta slope. Using annualised change instead of total change does not change the sign.

## Limitations
- Beta convergence is a cross-sectional test and does not prove a causal mechanism.
- Countries with only 2015 and one later year may reflect measurement noise rather than genuine change.
- Sigma convergence is sensitive to which countries have data in each year (changing composition).
