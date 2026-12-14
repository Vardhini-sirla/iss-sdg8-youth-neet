# Story 14 -- Bump Chart

## What it shows
World Bank regions ranked by population-weighted NEET each year from 2015 to 2024. Lines connect each region's rank over time; direct labels at both ends show the region name and NEET rate. The region with the biggest rank change (South Asia) is highlighted.

## Design decisions
- **Chart type**: Bump chart -- the best format for showing how rankings change over time. It answers "who moved?" at a glance, which a line chart of rates cannot.
- **Colour**: One colour per region, with the biggest mover in accent orange. Other regions are muted to avoid a rainbow effect. I rejected a single-colour scheme because distinguishing 7 overlapping lines requires colour.
- **Encoding**: y-axis is rank (inverted: 1 = highest NEET at top). Direct labels at both ends eliminate the need for a separate legend.
- **What I removed**: The rate values are in the labels, not on the y-axis. Grid lines are horizontal only (to aid rank reading). No data-point values on the lines -- hover provides them in the interactive version.

## Key insight
South Asia shifted 2 rank positions from 2015 to 2024 (NEET 26.6% -> 23.2%), the largest regional reshuffle in a decade.

## How to read it
Each line is a region. The y-axis shows rank (1 = highest NEET). Lines that cross indicate a rank swap. The highlighted region moved the most. Labels at left and right show the starting and ending NEET rates.

**[Live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/14_bump_chart.html)**

## Limitations
- Population-weighted averages are sensitive to large countries (e.g., India dominates South Asia).
- Rank changes can be driven by small rate changes if regions are close together.
- Some regions have few countries with data, making the weighted average volatile.
