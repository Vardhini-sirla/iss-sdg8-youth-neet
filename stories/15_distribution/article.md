---
title: "How the World's NEET Distribution Shifted in a Decade"
subtitle: "A balanced-panel ridgeline (64 countries) shows the median fell from 14% to 12% and the spread narrowed"
tags: [Ridgeline Plot, Distribution, Youth NEET, Data Visualization, SDG 8]
---

On the balanced panel (64 countries with data every year), the median NEET rate fell from 14.3% (2015) to 11.8% (2024) (-2.5 pp), and the cross-country spread narrowed from 7.5 to 6.2 pp (std dev).

Summary statistics -- means, medians, totals -- are useful but incomplete. They compress a distribution into a single number. I wanted to see the whole shape. I am Shia, a data analyst, and I built this ridgeline chart during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS).

## Why a balanced panel

The unbalanced sample shows a median drop from 17.8% to 14.3%, but this mixes a real decline with composition bias: different countries report in different years, and countries with better statistical capacity (and often lower NEET) are over-represented in later years. The balanced panel eliminates this bias by tracking the same 64 countries throughout.

By restricting to 64 countries with complete data, every ridge has the same membership. Changes in the distribution reflect real shifts, not sampling artefacts.

## Why a ridgeline

The first attempt was a series of box plots. They showed the median, quartiles, and outliers for each year, but the shape of the distribution was invisible. Were most countries clustered near the median, or was there a long tail of high-NEET countries? Box plots cannot answer that question.

A ridgeline plot (also called a joy plot) stacks kernel density estimates vertically, one per year. Each ridge shows the full shape of that year's distribution. The eye can compare shapes across years, spotting shifts in the median, the spread, and the tails simultaneously.

## Design choices

All ridges use the project's primary blue except 2020, which is highlighted in accent orange. The 2020 ridge is the visual anchor -- the reader sees it first, notices the rightward shift (the COVID spike), then compares it to the years before and after.

A vertical line marks the median on each ridge. I chose the median over the mean because NEET distributions are right-skewed (a few countries pull the mean up), and the median better represents the "typical" country.

The spread annotation in the top-right corner quantifies what the eye suspects: whether the ridges are getting narrower (convergence) or wider (divergence) over time. This complements Story 06's formal convergence test with a visual intuition.

## What I rejected

A violin plot (the interactive version uses violins) is good for individual years but hard to stack legibly for 10 years. Histograms suffer from the bin-width problem and do not overlap well. The ridgeline is the best compromise between shape visibility and temporal comparison.

## How to read it

Each ridge is one year. The x-axis is NEET rate. Taller ridges mean more countries cluster at that rate. The vertical line is the median. Compare the ridge shape and median position across years to see how the global distribution evolved.

**[Open the live interactive version (violin plot)](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/15_distribution.html)**

## What I am unsure about

Kernel density estimation is sensitive to bandwidth. A wider bandwidth smooths out features; a narrower one creates noise. I used a bandwidth of 0.3 (Scott's rule variant), which is a reasonable default but not optimal for every year. The balanced panel (64 countries) skews toward higher-income countries with better data infrastructure; low-income countries are under-represented.

The full code and data are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/15_distribution).
