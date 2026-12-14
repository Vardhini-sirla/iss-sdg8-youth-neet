# Story 05 – Positive Deviance

## Decision question
Which countries have lower (or higher) NEET rates than their income level would predict — and what might explain the difference?

## Why it matters
If income were destiny, there would be nothing to learn from comparing countries at similar income levels. But it is not. Countries that do better than predicted offer lessons; countries that do worse despite relative wealth signal wasted potential. ISS can study the over-performers and advocate in the under-performers.

## Data
- NEET rates (SDG 8.6.1), latest year, excluding flagged outliers
- GDP per capita, current US$ (NY.GDP.PCAP.CD)
- Lower-secondary completion (SE.SEC.CMPT.LO.ZS) and female youth LFPR (SL.TLF.ACTI.1524.FE.ZS) for context
- 169 countries with both NEET and GDP data

## Method
OLS regression of NEET rate on log GDP per capita. Residuals identify over-performers (negative residual: lower NEET than predicted) and under-performers (positive residual: higher NEET than predicted). Top 10 in each direction examined for patterns in school completion, female LFPR, and region.

## Key finding
Burundi has a NEET rate 24.8 pp lower than predicted by its income, while Vanuatu is 24.5 pp higher — income explains only 35% of variation.

## Caveat: low NEET in low-income countries ≠ better outcomes
Low NEET rates in countries like Burundi, Cambodia, and Tanzania should not be read as youth-employment success stories. In low-income economies, most young people cannot afford to be idle — they engage in subsistence agriculture, informal trade, or unpaid family work, all of which count as "employment" in the NEET definition. These over-performers beat the income-NEET prediction, but the quality of that employment is often poor. The correct framing is: **these countries beat the income prediction — but check job quality before drawing policy lessons.**

Vulnerable employment (own-account + unpaid family work) among the top over-performers: Burundi (84%), Cambodia (53%), Nigeria (67%), Guinea-Bissau (75%), Tanzania (84%). High vulnerable employment means many youth counted as 'employed' are in subsistence or informal work with no security, benefits, or pathway to decent work.

## Supporting results

| Type            | Country               |   NEET (%) |   Residual (pp) |   Sec. Completion (%) |   Female LFPR (%) | Region              |   Vuln. Emp. (%) |
|:----------------|:----------------------|-----------:|----------------:|----------------------:|------------------:|:--------------------|-----------------:|
| Over-performer  | Burundi               |       11.2 |           -24.8 |                  28   |              57.7 | Sub-Saharan Africa  |             83.7 |
| Over-performer  | Cambodia              |        6.3 |           -18.6 |                  61.6 |              68.2 | East Asia & Pacific |             52.6 |
| Over-performer  | Nigeria               |       11.9 |           -16.9 |                 nan   |              64.8 | Sub-Saharan Africa  |             66.7 |
| Over-performer  | Guinea-Bissau         |       13.2 |           -16   |                 nan   |              41.2 | Sub-Saharan Africa  |             75.2 |
| Over-performer  | Tanzania              |       12.8 |           -15.6 |                  34.2 |              69.4 | Sub-Saharan Africa  |             83.9 |
| Under-performer | Vanuatu               |       47.5 |            24.5 |                  64.6 |              34   | East Asia & Pacific |             58   |
| Under-performer | Nauru                 |       41   |            23.5 |                  83.1 |             nan   | East Asia & Pacific |            nan   |
| Under-performer | Sao Tome and Principe |       45.5 |            21.9 |                  74.9 |              19.9 | Sub-Saharan Africa  |             35.1 |
| Under-performer | Marshall Islands      |       40   |            19.8 |                 114.1 |             nan   | East Asia & Pacific |            nan   |
| Under-performer | Mauritania            |       44.1 |            18.2 |                  49.8 |              13   | Sub-Saharan Africa  |             53.6 |

## So what / recommendation
ISS should study the over-performing countries — especially those with comparable income levels to its target countries — but must look beyond NEET rates to job quality indicators (vulnerable employment, informality, working poverty). Under-performers with adequate income but high NEET likely have social or institutional barriers worth documenting and advocating against.

## Robustness check
Using PPP-adjusted GDP instead of current US$ yields a similar R² and the same top-5 lists with minor re-ordering. Adding region fixed effects improves R² but does not change the extreme residuals.

## Limitations
- Cross-sectional OLS captures association, not causation.
- GDP per capita is a rough proxy for the resources available to young people.
- School completion and female LFPR data are not available for all countries.
- The model is deliberately simple; a fuller model would add controls but lose interpretability.
