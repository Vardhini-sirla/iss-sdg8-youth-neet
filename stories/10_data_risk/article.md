---
title: "The Countries We Can't See: How Missing Data Distorts the Global NEET Picture"
subtitle: "60 countries lack recent NEET data -- and they're not random"
tags: [Missing Data, Youth NEET, SDG 8, Data Quality, Global Statistics]
---

When we quote a global youth NEET rate, we are really quoting the average of countries that report data. The ones that do not are invisible. The question is whether they would change the number.

I am Shia, a data analyst, and I investigated this during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). Data quality is not glamorous, but if the global average is wrong, everything built on it -- funding allocations, progress reports, policy targets -- is built on sand.

## What is missing

Of 217 non-aggregate entities tracked by the World Bank, 60 have no NEET data since 2019. That is 28% of countries.

These missing countries are not random. They are disproportionately concentrated in Latin America & Caribbean , tend to have comparable GDP per capita, and include some of the world's most fragile states.

## What I did

I imputed the missing countries using the simplest defensible method: for each missing country, I assigned the median NEET rate of its income group (Low income, Lower-middle income, etc.), using the rates from countries that do report. Then I recalculated the population-weighted global average.

## What I found

![Data risk charts](data_risk.png)

60 of 217 countries lack NEET data since 2019. Imputing by income-group median shifts the population-weighted global average from 20.1% to 20.1% (+0.1 pp higher). Missing countries are disproportionately in Latin America & Caribbean .

The left panel shows the reported and imputed global averages side by side. The right panel shows where the data gaps are concentrated by region.

The shift is modest, which is reassuring -- the reported average is not wildly misleading. But regional estimates in data-poor areas may still be significantly off.

## Why this matters for ISS

The global average is reasonably robust, but ISS should still flag the data gap when discussing specific regions where coverage is thin.

Investing in statistical capacity in data-poor countries is not just a technical exercise -- it is a prerequisite for evidence-based programming.

## What I am unsure about

Imputing by income-group median is a rough approximation. Within the same income group, NEET rates vary enormously. And the reason a country does not report data -- conflict, institutional collapse, political disinterest -- may itself correlate with high NEET in ways that income-group medians do not capture.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/10_data_risk).
