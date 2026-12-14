# Story 15 -- Distribution (Balanced Panel)

## What it shows
The full distribution of country-level NEET rates for each year from 2015 to 2024, as a ridgeline plot built on a **balanced panel of 64 countries** with data for every year. Each ridge is a kernel density estimate of that year's distribution; a vertical line marks the median. The 2020 ridge is highlighted in orange.

## Why a balanced panel
The unbalanced sample shows a median drop from 17.8% to 14.3%, but this mixes a real decline with composition bias: different countries report in different years, and countries with better statistical capacity (and often lower NEET) are over-represented in later years. The balanced panel eliminates this bias by tracking the same 64 countries throughout.

## Design decisions
- **Chart type**: Ridgeline (joy plot) -- shows the shape of the distribution, not just summary statistics. Alternatives considered: box plots (too sparse), violin plots (used in the interactive version), histograms (hard to stack legibly).
- **Colour**: All ridges in the project's primary blue except 2020 (accent orange), to draw the eye to the COVID year. I rejected a year-gradient because temporal order is already conveyed by vertical position.
- **Encoding**: x-axis = NEET rate, vertical stacking = year (most recent at bottom). Median line + dot provides the central tendency.
- **What I removed**: Individual country labels (too many), mean line (redundant with median for skewed distributions), legend (colour is explained in the title).
- **Spread annotation**: A text box in the top-right reports the standard deviation change, so the reader does not have to eyeball whether the ridges got wider or narrower.

## Key insight
On the balanced panel (64 countries with data every year), the median NEET rate fell from 14.3% (2015) to 11.8% (2024) (-2.5 pp), and the cross-country spread narrowed from 7.5 to 6.2 pp (std dev).

## How to read it
Each ridge is one year's distribution of NEET rates across the same 64 countries. The median (vertical line) shows the typical country. The width of the ridge shows how many countries cluster at each rate. A flatter, wider ridge means more variation; a taller, narrower ridge means more countries are alike.

**[Live interactive version (violin plot)](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/15_distribution.html)**

## Limitations
- Each country counts equally regardless of population; this is a distribution of rates, not of young people.
- Kernel density estimation smooths the distribution; the exact shape depends on the bandwidth parameter.
- The balanced panel (64 countries) skews toward higher-income countries with better statistical capacity; low-income countries are under-represented.
