---
title: "Growth and Youth NEET Move Together — but Growth Doesn't Predict Next Year"
subtitle: "A 145-country panel regression finds a same-year link but no lagged effect"
tags: [GDP Growth, Youth NEET, Panel Regression, SDG 8, Leading Indicators]
---

A finance minister might argue that the best youth employment programme is economic growth. I wanted to test that claim.

I am Shia, a data analyst, and this question came from my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). If GDP growth reliably predicts falling NEET rates, then ISS could use economic forecasts as an early-warning system. If the link is weak, growth alone is not enough.

## The approach

I built a panel dataset of 145 countries over 2015--2024, with the year-over-year change in NEET as the outcome and GDP growth (real, annual %) at three lags -- same year, one year prior, two years prior -- as predictors.

To isolate the within-country effect (does growth in *this* country predict NEET improvement in *this* country?), I used country fixed effects. This strips out time-invariant differences like geography, culture, and baseline income. Standard errors are clustered by country to handle the fact that a country's observations are correlated over time.

## What I found

![Coefficient plot](leading_indicator.png)

A 1 pp increase in GDP growth is associated with a 0.199 pp decrease in NEET the same year (p<0.001, 145-country fixed-effects panel).

The chart shows the coefficient estimate for each lag, with 95% confidence intervals. The orange point is statistically significant; grey points are not. The dashed line at zero is the null hypothesis: growth has no effect.

The effect is real but small. Even a large growth episode -- say 5 pp above trend -- would move NEET by less than half a percentage point. That is not nothing, but it is not a substitute for direct programming either.

## What it means for ISS

GDP forecasts can serve as a soft early-warning indicator. When a country enters recession, ISS should expect NEET to tick up and prepare accordingly. But growth alone will not solve the problem -- the effect is too small.

## What I am unsure about

Fixed effects control for stable country characteristics, but not for shocks that coincide with GDP changes (e.g., a government that invests in both infrastructure and education simultaneously). The panel is also unbalanced -- some countries have more years of data than others -- and GDP growth is a blunt instrument that does not distinguish which sectors are growing.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/07_leading_indicator).
