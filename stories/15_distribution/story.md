# Story 15 -- Distribution

## What it shows
The full distribution of country-level NEET rates for each year from 2015 to 2024, as a ridgeline plot. Each ridge is a kernel density estimate of that year's distribution; a vertical line marks the median. The 2020 ridge is highlighted in orange.

## Design decisions
- **Chart type**: Ridgeline (joy plot) -- shows the shape of the distribution, not just summary statistics. Alternatives considered: box plots (too sparse), violin plots (used in the interactive version), histograms (hard to stack legibly).
- **Colour**: All ridges in the project's primary blue except 2020 (accent orange), to draw the eye to the COVID year. I rejected a year-gradient because temporal order is already conveyed by vertical position.
- **Encoding**: x-axis = NEET rate, vertical stacking = year (most recent at bottom). Median line + dot provides the central tendency.
- **What I removed**: Individual country labels (too many), mean line (redundant with median for skewed distributions), legend (colour is explained in the title).
- **Spread annotation**: A text box in the top-right reports the standard deviation change, so the reader does not have to eyeball whether the ridges got wider or narrower.

## Key insight
The median country NEET rate fell from 17.8% (2015) to 14.3% (2024), and the cross-country spread narrowed from 8.9 to 8.6 pp (std dev).

## How to read it
Each ridge is one year's distribution of NEET rates across countries. The median (vertical line) shows the typical country. The width of the ridge shows how many countries cluster at each rate. A flatter, wider ridge means more variation; a taller, narrower ridge means more countries are alike.

**[Live interactive version (violin plot)](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/15_distribution.html)**

## Limitations
- Each country counts equally regardless of population; this is a distribution of rates, not of young people.
- Kernel density estimation smooths the distribution; the exact shape depends on the bandwidth parameter.
- Countries enter and exit the sample across years, so the distributions are not perfectly comparable.
