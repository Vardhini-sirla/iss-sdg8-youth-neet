---
title: "Who Moved? A Bump Chart of Regional NEET Rankings Over a Decade"
subtitle: "South Asia shifted 2 positions -- the biggest reshuffle in youth NEET rankings"
tags: [Bump Chart, Data Visualization, Regional Rankings, Youth NEET, SDG 8]
---

South Asia shifted 2 rank positions from 2015 to 2024 (NEET 26.6% -> 23.2%), the largest regional reshuffle in a decade.

Rankings tell a different story from rates. A region can improve its NEET rate and still fall in rank if others improve faster. I am Shia, a data analyst, and I built this bump chart during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS).

## Why a bump chart

The first version was a grouped bar chart: each region's population-weighted NEET rate, one cluster per year. It showed rates accurately but buried the ranking story. You had to visually sort seven bars in each cluster to figure out who was first.

A bump chart eliminates that cognitive work. The y-axis *is* the rank. When lines cross, you see it immediately. The highlighted region draws the eye to the biggest story.

## Design choices

Colour distinguishes regions, but I deliberately muted all lines except the biggest mover. Seven saturated colours competing for attention would produce a rainbow chart -- colourful but directionless. The muted palette lets the reader see the overall pattern (stability or chaos) while the highlight answers the first question: who moved most?

Direct labels at both ends replace a separate legend. Each label includes the region name and its NEET rate, so the reader gets both the ranking and the magnitude without hovering or cross-referencing.

The y-axis is inverted (rank 1 at top) because "highest NEET" is the most concerning position, and placing it at the top matches the intuition that "top of the chart = most important."

## What I rejected

A slope chart (only start and end years) was simpler but hid the mid-decade dynamics -- particularly the COVID-era reshuffling. The bump chart preserves the year-by-year movement.

## How to read it

Each line is a region. Where lines cross, ranks swap. The orange line is the biggest mover. Labels at left and right show starting and ending NEET rates.

**[Open the live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/14_bump_chart.html)** -- hover for the exact rate in any year.

## What I am unsure about

Population weighting means India dominates South Asia and Nigeria dominates Sub-Saharan Africa. A single country's movement can reshuffle regional ranks. The chart is honest about this (it shows what it shows), but the reader should know that "South Asia improved" may really mean "India improved."

The full code and data are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/14_bump_chart).
