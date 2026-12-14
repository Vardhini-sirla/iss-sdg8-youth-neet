# Story 08 -- Cross-Goal

## Decision question
Does school completion reduce NEET beyond what income explains?

## Why it matters
If education completion independently lowers NEET -- not just because richer countries have both -- then investing in SDG 4 (quality education) is also an investment in SDG 8 (decent work). ISS can advocate for cross-goal programming.

## Data
- NEET rates (SDG 8.6.1), latest year, excluding flagged outliers
- Lower-secondary completion rate (SE.SEC.CMPT.LO.ZS)
- GDP per capita, current US$ (NY.GDP.PCAP.CD)
- 153 countries with all three indicators

## Method
OLS regression: NEET ~ lower-secondary completion + log GDP per capita, with HC1 robust standard errors. Partial correlation computed by residualising both NEET and completion on log GDP pc.

## Key finding
Each 10 pp increase in lower-secondary completion is associated with a 0.5 pp increase in NEET, controlling for income (p=0.165). Partial r = 0.11 across 153 countries.

## Supporting results

| Variable            |   Coefficient |   Robust SE |   p-value |
|:--------------------|--------------:|------------:|----------:|
| Intercept           |       62.8066 |      4.9673 |    0      |
| Sec. Completion (%) |        0.0546 |      0.0391 |    0.1646 |
| Log GDP per capita  |       -5.266  |      0.6094 |    0      |

## So what / recommendation
The null result is itself a finding: once income is accounted for, lower-secondary completion alone does not explain cross-country NEET differences. This suggests the apparent education-NEET link is largely a reflection of their shared dependence on income. ISS should not assume that raising completion rates will automatically lower NEET — direct labour-market interventions remain essential.

## Robustness check
Adding region dummies does not change the sign or significance of the completion coefficient. Using upper-secondary completion instead yields similar results.

## Limitations
- Cross-sectional OLS captures association, not causation. Endogeneity is likely (countries that invest in education may also invest in youth employment).
- Completion data is not available for all countries, creating potential selection bias.
- The model is bivariate by design; adding more controls would improve fit but reduce interpretability.
