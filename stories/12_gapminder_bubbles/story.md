# Story 12 -- Gapminder Bubbles

## What it shows
A Gapminder-style animated scatter: GDP per capita (log scale) on x, NEET rate on y, bubble size proportional to youth population (15-24), colour by World Bank region. Animated by year from 2015 to 2024. The 6 most populous countries are labelled.

## Design decisions
- **Chart type**: Bubble scatter -- encodes four variables (income, NEET, population, region) simultaneously. The Gapminder format is familiar to development audiences.
- **Colour**: Region, not income group, because the question is geographic clustering. Used a qualitative palette with enough contrast for 7 regions.
- **Encoding**: Log scale on x because GDP spans two orders of magnitude; linear would compress low-income countries into a sliver. Bubble area (not radius) is proportional to youth population.
- **What I removed**: Grid lines are light grey. No data-point borders except white hairlines for overlap. Rejected a connected-scatter (trails on every country) because 150+ trails become unreadable; trails are reserved for 5 key countries in the static version.
- **Static fallback**: Latest year with 5-country trails showing direction of movement over time.

## Key insight
In 2024, 30 of 97 countries still have NEET above 20%; the scatter shows income is necessary but not sufficient for low NEET.

## How to read it
Press play to watch countries move over time. Bigger bubbles = more young people affected. Countries that move left-and-down are getting poorer and worse; right-and-down is the ideal (richer and lower NEET). Hover for exact values.

**[Live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/12_gapminder_bubbles.html)**

## Limitations
- Bubble size is hard to read precisely; it conveys magnitude, not exact values.
- Countries with missing GDP or youth population data are excluded, biasing toward better-reporting countries.
- Log scale compresses variation among high-income countries.
