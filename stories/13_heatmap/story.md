# Story 13 -- Heatmap

## What it shows
A heatmap of NEET rates for the 40 countries with the highest average NEET, with years as columns and countries as rows. Rows are ordered by hierarchical clustering on their trajectory (Ward's method), so countries with similar patterns sit together.

## Design decisions
- **Chart type**: Heatmap -- the best way to show how 40 countries evolve across 10 years simultaneously. A line chart for 40 series is unreadable; a heatmap uses colour pre-attentively.
- **Colour**: Sequential YlOrRd, 0--50% fixed range. I rejected a diverging palette because there is no meaningful midpoint.
- **Encoding**: Colour intensity encodes NEET rate. Cell annotations show the numeric value for precision. Missing data is white.
- **Row ordering**: Hierarchical clustering (Ward, Euclidean) instead of alphabetical or by average. This reveals groups of countries with similar trajectories -- e.g., persistently high vs recently worsening.
- **What I removed**: Gridlines (the cell boundaries serve the same purpose). Country flags (visual clutter).
- **2020 marker**: Dashed vertical lines mark the COVID year so the reader's eye is drawn to the pandemic column.

## Key insight
Among the 40 highest-average-NEET countries, 5 show a visible COVID spike (>2 pp rise in 2020); trajectory clustering reveals two groups -- persistently high and recently worsening.

## How to read it
Rows are countries, columns are years. Darker = higher NEET. Countries are sorted so similar trajectories are adjacent. Look for horizontal bands (persistent high NEET), vertical bands (year effects like COVID), and clusters of similar colour patterns.

**[Live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/13_heatmap.html)**

## Limitations
- Only the top 40 by average NEET are shown; countries with high but short-lived NEET may be excluded.
- Missing data is imputed (row mean) for clustering only; displayed as white in the static chart.
- Clustering is sensitive to the distance metric and linkage method.
