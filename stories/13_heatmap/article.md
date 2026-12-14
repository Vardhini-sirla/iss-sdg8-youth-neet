---
title: "40 Countries, 10 Years, One Heatmap: How Youth NEET Trajectories Cluster"
subtitle: "Hierarchical clustering on NEET trajectories reveals which countries move together -- and which stand alone"
tags: [Heatmap, Data Visualization, Youth NEET, Clustering, SDG 8]
---

Among the 40 highest-average-NEET countries, 5 show a visible COVID spike (>2 pp rise in 2020); trajectory clustering reveals two groups -- persistently high and recently worsening.

That pattern emerges from a heatmap -- 40 rows, 10 columns, each cell coloured by NEET rate. I am Shia, a data analyst, and I designed this chart during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS).

## Why a heatmap

The first version was a spaghetti line chart: 40 lines on a single axis. It was technically correct and completely unreadable. The eye could not follow any single country, and the overall pattern was invisible behind the tangle.

A heatmap solves this by encoding the value as colour rather than position. The eye processes colour pre-attentively -- you do not need to trace a line; you see the pattern at a glance. Dark red cells cluster visually, and the brain does the grouping automatically.

## Clustering matters

Alphabetical ordering would scatter similar countries across the chart. Instead, I used hierarchical clustering (Ward's method on Euclidean distance) to sort the rows so that countries with similar trajectories sit next to each other. This reveals structure: a block of persistently high-NEET countries in one part of the chart, a block of countries that spiked in 2020 in another.

The 2020 column is marked with dashed lines. It is the visual anchor -- the reader's eye jumps there first, sees the spike, then scans up and down to see which countries were affected and which were not.

## Design choices

The colour scale is sequential (YlOrRd) with a fixed 0-50% range. I tried a binary colour scheme (above/below 20%) but it threw away too much information -- the difference between 25% and 45% matters. Cell annotations show the exact number for anyone who wants precision beyond colour.

Missing data appears as white cells. I considered imputing visually (grey?) but white is honest -- it says "we do not know."

## How to read it

Rows are countries, columns are years. Darker = higher NEET. Similar trajectories are adjacent. Look for: (1) horizontal bands of persistent colour; (2) the vertical brightening/darkening in 2020; (3) countries that break from their cluster.

**[Open the live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/13_heatmap.html)** -- hover for exact values.

## What I am unsure about

Clustering is sensitive to method. Ward's minimises within-cluster variance, which is reasonable for trajectories, but single-linkage or complete-linkage would produce different orderings. The choice is a judgement call, not a proof.

The full code and data are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/13_heatmap).
