---
title: "Young Men Are Still Waiting for the COVID Recovery"
subtitle: "Sex-disaggregated NEET data across 102 countries shows male youth lagged behind in post-pandemic recovery"
tags: [COVID Recovery, Youth NEET, Gender Gap, SDG 8, Data Analysis]
---

The pandemic hit youth employment hard. What surprised me was which sex recovered faster.

I am Shia, a data analyst, and this question came from my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). We track SDG 8.6.1 — the share of young people not in education, employment, or training (NEET) — and I had sex-disaggregated data for 102 countries from 2019 through 2023.

## What I did

For each country with both female and male NEET rates in 2019 and at least 2020 or 2023, I calculated two changes: the initial shock (2019 to 2020) and the net change (2019 to 2023). A country "recovered" if its 2023 rate was at or below the 2019 baseline.

I then averaged these changes by region and sex to see where the damage was concentrated and where recovery lagged.

## What I found

![Shock and recovery by region and sex](shock_recovery.png)

By 2023, 69% of countries had female NEET rates back to 2019 levels vs 54% for males -- young men's recovery has lagged behind young women's.

The chart uses a dumbbell format: each row is a region-sex combination, with dots marking 2019 (blue), 2020 (red diamond), and 2023 (green square). Where the green square sits to the right of the blue dot, that group has not recovered.

The pattern across regions shows that more countries have seen female NEET rates return to 2019 levels than male rates. This may reflect the fact that young men suffered larger COVID spikes — driven by layoffs in male-dominated sectors — and the rebound has been slower. Young women, whose pre-pandemic NEET rates were already higher due to structural factors like care work, saw smaller shocks and an easier path back to baseline.

## Why it matters

For ISS, the implication is that post-COVID recovery programming should not assume young women are the only lagging group. Young men in regions where male recovery lags need targeted support — particularly in sectors hit hardest by the pandemic.

## What I am unsure about

Not every country has 2023 data yet, so this sample may skew toward countries with better statistical systems. The regional averages are unweighted — they do not account for population size — and the pandemic hit different countries at different times, so 2020 may not be the worst year everywhere.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/02_shock_recovery).
