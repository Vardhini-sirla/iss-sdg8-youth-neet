---
title: "Income Isn't Destiny: Which Countries Beat the NEET-GDP Curve?"
subtitle: "An OLS regression across 169 countries shows income explains only 35% of youth NEET variation"
tags: [Positive Deviance, Youth NEET, GDP, SDG 8, Development Economics]
---

If you know a country's income, can you predict its youth NEET rate? Sort of. But not well.

I am Shia, a data analyst, and I ran this analysis during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). The question behind it is practical: if two countries have similar GDP per capita but very different NEET rates, what is the second country doing differently — and can it be replicated?

## The approach

I regressed the latest NEET rate on the log of GDP per capita across 169 countries. The log transformation accounts for the diminishing returns of income — the difference between $1,000 and $2,000 matters more than the difference between $50,000 and $51,000.

The result: income explains only 35% of the variation in NEET rates (R² = 0.35). That means 65% of the variation comes from something else — policy, culture, institutions, demographics.

## Who beats the curve

![NEET vs GDP per capita](positive_deviance.png)

Burundi has a NEET rate 24.8 pp lower than predicted by its income, while Vanuatu is 24.5 pp higher — income explains only 35% of variation.

The scatter plot shows every country as a dot, with the OLS fit line and a 95% prediction band. Green dots are the top 5 over-performers (lower NEET than predicted); red dots are the top 5 under-performers (higher NEET than predicted).

What makes the over-performers interesting is not just that they have low NEET rates — it is that they have low NEET rates *despite* modest incomes.

## Important caveat: beating the prediction is not the same as good outcomes

A country like Burundi has a low NEET rate not because its youth are thriving, but because most cannot afford to be idle. Subsistence farming, informal trade, and unpaid family work all count as "employment" under the NEET definition. The ILO estimates that vulnerable employment (own-account work plus contributing family workers) exceeds 80% in many of the top over-performers.

Vulnerable employment (own-account + unpaid family work) among the top over-performers: Burundi (84%), Cambodia (53%), Nigeria (67%), Guinea-Bissau (75%), Tanzania (84%). High vulnerable employment means many youth counted as 'employed' are in subsistence or informal work with no security, benefits, or pathway to decent work.

The right framing is: **these countries beat the income prediction — but check job quality.** Low NEET in a low-income context often signals a lack of alternatives, not a labour-market success story. ISS should pair NEET analysis with vulnerable-employment and working-poverty indicators before concluding that an over-performer has lessons to teach.

Conversely, the under-performers have enough national income that their NEET rates should be lower. The gap between prediction and reality represents wasted potential — and an opportunity for advocacy.

## What explains the residuals

Looking at secondary school completion and female labour-force participation among the outliers reveals a pattern. Over-performers tend to have higher completion rates and higher female LFPR than under-performers at similar income levels. This is not proof of causation, but it points to the channels through which income fails to translate into opportunity.

## What I am unsure about

This is a cross-sectional snapshot, not a causal analysis. Countries differ in a thousand ways beyond income, and a simple bivariate regression cannot untangle them. The residuals are a starting point for investigation, not a verdict.

The full analysis, code, and data are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/05_positive_deviance).
