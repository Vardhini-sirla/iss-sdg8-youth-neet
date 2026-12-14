---
title: "Where Should a Youth-Employment Program Start? A Data-Driven Shortlist"
subtitle: "Scoring 134 countries on burden, gender gap, and trajectory to find the 5 that need it most"
tags: [Youth Employment, NEET, SDG 8, Data Analysis, International Development]
---

If you had one programme and five slots, which countries would you pick?

That is the question I set out to answer during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). We focus on SDG 8.6.1 — the share of young people (15–24) not in education, employment, or training, known as the NEET rate. The global data covers 134 countries, but donor budgets cover far fewer. So I built a scoring framework to narrow the field.

## The approach

I combined three dimensions into a single priority score:

1. **Burden** — how many young people are affected (NEET rate × youth population aged 15–24). A 30% rate in a country of 50 million youth is a bigger absolute problem than 40% in a country of 2 million.
2. **Gender gap** — the difference between female and male NEET rates. A wide gap signals structural barriers — often unpaid care work or social norms — that a programme must address.
3. **Trend** — the slope of the NEET rate since 2015. Countries where the rate is rising deserve attention before the problem deepens.

Each dimension was min-max normalised to a 0–1 scale, then combined with weights of 50% burden, 25% gap, and 25% trend. I re-ran the ranking under three alternative weightings to check robustness.

## What I found

![Top 15 countries by priority score](prioritization.png)

Under 3 of 4 weighting schemes, India, Pakistan, Liberia, Afghanistan, Mali consistently rank in the top 5 priority countries for youth-employment intervention.

The chart shows the top 15 countries by baseline score, with the robust top 5 highlighted in orange. The inset table shows how often each country appears in the top 5 across all four weighting schemes.

What makes this list robust is that the same countries keep surfacing regardless of whether you emphasise sheer numbers, gender inequity, or worsening trends. That is not always the case — some high-burden countries have stable or improving rates, and some countries with severe gender gaps have small youth populations.

## What it means for ISS

If ISS launches a first-phase youth-employment programme, these 5 countries are the defensible starting point. Each one scores high on burden *and* at least one equity or trajectory dimension.

But a priority score is a starting line, not a finish line. The next step is a gender-disaggregated needs assessment in each country, because the score tells you *where* to look, not *what* to do. A country that ranks high on the gender gap, for instance, may need care-infrastructure investment more than a traditional skills programme.

## A note on Liberia

Liberia's top-5 ranking is driven almost entirely by its trend component (normalised score 1.00). The trend slope of 26.7 pp/yr comes from just 2 data points (2016, 2017: 13.2%, 39.9%). A single-year jump of this magnitude from only two observations is unreliable and may reflect a methodological break or survey redesign rather than a real deterioration. Its burden (0.01) and gap (0.27) scores are modest. ISS should verify the data before prioritising Liberia.

## What I am unsure about

Youth population figures can lag by a year or two, and NEET data coverage varies — some countries have only one or two data points, which makes trend estimation shaky. The score also does not factor in existing programming, government capacity, or political will, all of which matter for implementation.

The full analysis, code, and data are available in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/01_prioritization).
