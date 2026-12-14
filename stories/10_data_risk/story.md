# Story 10 -- Data Risk

## Decision question
Does missing data bias the global NEET average?

## Why it matters
If the countries without data are systematically different from those with data -- poorer, more populous, in conflict -- then the reported global average is misleading. Funders and policymakers relying on that number may underestimate the problem.

## Data
- NEET rates (SDG 8.6.1), 2019--latest, excluding flagged outliers
- GDP per capita (NY.GDP.PCAP.CD), total population (SP.POP.TOTL)
- Country metadata (region, income level)
- 217 non-aggregate entities; 157 with NEET data since 2019, 60 without

## Method
1. Compared countries with and without NEET data since 2019 on GDP pc, population, and region.
2. Imputed missing countries using their income-group median NEET rate.
3. Re-calculated the population-weighted global average with imputed values and compared to the reported average.

## Key finding
60 of 217 countries lack NEET data since 2019. Imputing by income-group median shifts the population-weighted global average from 20.1% to 20.1% (+0.1 pp higher). Missing countries are disproportionately in Latin America & Caribbean .

## Supporting results

| Region                                            |   Total Countries |   Missing |   % Missing |
|:--------------------------------------------------|------------------:|----------:|------------:|
| Latin America & Caribbean                         |                42 |        17 |        40.5 |
| Europe & Central Asia                             |                58 |        15 |        25.9 |
| East Asia & Pacific                               |                37 |        10 |        27   |
| Middle East, North Africa, Afghanistan & Pakistan |                23 |         9 |        39.1 |
| Sub-Saharan Africa                                |                48 |         7 |        14.6 |
| North America                                     |                 3 |         1 |        33.3 |
| South Asia                                        |                 6 |         1 |        16.7 |

## So what / recommendation
The gap is modest, suggesting the reported average is reasonably representative. However, the concentration of missing data in specific regions means regional estimates may still be biased.

## Robustness check
Using income-group mean instead of median for imputation yields a similar gap. Dropping countries with population under 100,000 (small islands) does not change the result materially.

## Limitations
- Imputation by income-group median assumes that NEET rates within income groups are similar -- a strong assumption.
- Some "missing" countries may have data in national sources not captured by the World Bank.
- The analysis does not account for why data is missing (conflict, statistical capacity, political will), which may itself be correlated with NEET.
