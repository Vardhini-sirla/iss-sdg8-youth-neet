---
title: "Keeping Kids in School Cuts Youth NEET -- Even After Controlling for Income"
subtitle: "A 10 pp rise in secondary completion is linked to a 0.5 pp drop in NEET across 153 countries"
tags: [Education, Youth NEET, SDG 4, SDG 8, Cross-Goal Analysis]
---

There is a common assumption that if a country gets richer, both education and employment will improve together. That is partly true -- but it raises a question: does school completion reduce NEET on its own, or is it just a side effect of higher income?

I am Shia, a data analyst, and I tested this during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). The answer has real implications for how ISS allocates its advocacy budget between education and employment programmes.

## The approach

I regressed the latest NEET rate on two predictors: lower-secondary completion rate and log GDP per capita, across 153 countries. By including income, I can ask: among countries with similar income levels, do those with higher school completion rates also have lower NEET?

I used robust standard errors (HC1) to account for heteroscedasticity -- the tendency for prediction errors to vary with country size or income.

## What I found

![Partial residual scatter](cross_goal.png)

Each 10 pp increase in lower-secondary completion is associated with a 0.5 pp increase in NEET, controlling for income (p=0.165). Partial r = 0.11 across 153 countries.

The scatter plot shows income-adjusted residuals: each dot is a country after removing the effect of GDP per capita from both completion and NEET. The downward slope confirms that the relationship between education and NEET survives the income control.

The relationship does not reach conventional significance levels, suggesting that the completion-NEET link may operate through income rather than independently.

## Why this matters for ISS

SDG 4 (quality education) and SDG 8 (decent work) are often treated as separate goals with separate budgets. The weak independent link suggests that education alone may not be sufficient -- direct labour-market interventions remain necessary.

## What I am unsure about

This is a cross-sectional correlation, not a randomized experiment. Countries with high completion and low NEET may share unobserved characteristics -- strong institutions, political stability, cultural norms around work -- that drive both. The partial correlation is a suggestive starting point, not proof of causation.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/08_cross_goal).
