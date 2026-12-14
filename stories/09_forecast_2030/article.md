---
title: "Which Countries Are on Track for 20%+ NEET in 2030?"
subtitle: "Log-linear forecasts across 125 countries flag 37 with a >50% chance of staying above the threshold"
tags: [Forecast, Youth NEET, SDG 8, 2030 Targets, Data Analysis]
---

The year 2030 is the finish line for the Sustainable Development Goals. For youth NEET, the question is not just whether the global average improves -- it is which countries will still be above 20% when the clock runs out.

I am Shia, a data analyst, and I built country-level forecasts during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). The goal was to identify where the problem is most likely to persist, so ISS can prioritise resources now.

## The approach

For each of 125 countries with at least three years of NEET data, I fitted a log-linear trend (log of NEET on year) and projected forward to 2030. To quantify uncertainty, I bootstrapped the prediction 2000 times, resampling the residuals each time and re-fitting the trend. This produces an interval of plausible 2030 outcomes for each country.

The key metric is P(above 20%) -- the share of bootstrap draws where the country's 2030 NEET rate exceeds 20%. A country at 90% is on a near-certain trajectory toward high NEET; a country at 50% is a coin flip.

## What I found

![Forecast intervals](forecast_2030.png)

Of 125 countries, 37 have a >50% probability of NEET above 20% in 2030; 32 have a >75% probability. Excluding 2020-21 from the trend shifts median forecasts by a median of 0.3 pp.

The chart shows the 20 "closest calls" -- countries where the outcome is most uncertain. Each row is a country with its median forecast (dot), 80% interval (thick bar), and 95% interval (thin line). The dashed vertical line marks 20%. Colour indicates risk: red means high probability of exceeding 20%.

As a sensitivity check, I re-ran the trends excluding 2020 and 2021 to see whether the COVID spike distorts the forecast. For most countries, the difference is small, suggesting the long-run trend dominates.

## What it means

The countries in deep red are not surprises -- they already have high NEET rates today. The interesting cases are the ones in yellow and orange: countries where the trajectory is ambiguous and where a relatively modest intervention could change the 2030 outcome.

For ISS, this chart is a planning tool. It answers: if we do nothing, where will NEET still be above 20% in four years? And where is the trajectory close enough to the threshold that action now could make the difference?

## What I am unsure about

Log-linear extrapolation assumes the past trend continues. That is a strong assumption. Wars, recessions, policy reforms, and demographic shifts can all break a trend. The bootstrap captures statistical uncertainty in the trend but not the uncertainty about whether the trend itself will persist.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/09_forecast_2030).
