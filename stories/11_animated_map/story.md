# Story 11 -- Animated Map

## What it shows
A choropleth of youth NEET rates (SDG 8.6.1) for every reporting country, animated from 2015 to 2024. Hover reveals total, female, and male rates. The static version shows four snapshot years as regional bar charts.

## Design decisions
- **Chart type**: Choropleth map -- geographic patterns (regional clustering, missing data) are invisible in bar charts or tables.
- **Colour**: Sequential YlOrRd with a fixed 0--50% range across all years, so colour meaning is stable over time. A diverging palette was rejected because there is no natural midpoint.
- **Encoding**: Colour encodes NEET rate; hover provides the sex breakdown without cluttering the map.
- **What I removed**: Country borders are thin and muted so they do not compete with the fill. No legend title -- the colour bar label "NEET %" is sufficient.
- **Static fallback**: Small-multiples of regional averages rather than a static map, because a single-frame choropleth at PNG resolution loses country-level detail.

## Key insight
The median country NEET rate fell from 17.8% in 2015 to 14.3% by 2024; 81% of the 75 countries with data in both years improved.

## How to read it
Press play or drag the slider to watch the global NEET landscape evolve. Dark red = high NEET (>30%); pale yellow = low (<10%). Grey countries have no data for that year. Hover any country for the exact number.

**[Live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/11_animated_map.html)**

## Limitations
- Countries without data appear grey, which can be mistaken for low NEET.
- Choropleth area is proportional to land mass, not population -- small high-NEET countries are hard to see.
- The fixed colour range (0--50%) compresses variation at the low end.
