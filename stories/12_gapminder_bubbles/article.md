---
title: "Income Buys Progress, But Not Everywhere: A Gapminder View of Youth NEET"
subtitle: "Animated bubbles across 97 countries show that money is necessary but not sufficient"
tags: [Gapminder, Data Visualization, Youth NEET, GDP, Interactive Charts]
---

In 2024, 30 of 97 countries still have NEET above 20%; the scatter shows income is necessary but not sufficient for low NEET.

That is the story a Gapminder-style bubble chart tells when you press play and watch a decade of data animate across the screen. I am Shia, a data analyst, and I built this visualization during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS).

## Why bubbles

The first version was a simple scatter of NEET vs GDP -- the same chart from Story 05 (positive deviance). It was fine for a regression, but it treated every country as an equal-sized dot. India and Tuvalu got the same visual weight.

Scaling bubble area by youth population changes the conversation. India's bubble dominates the chart, and rightly so -- it represents hundreds of millions of young people. The audience immediately understands that the problem's scale is not just about rates.

## Design choices

The x-axis uses a log scale because GDP per capita spans from under $500 to over $100,000. On a linear scale, low-income countries would be compressed into an unreadable sliver on the left. Log scale gives every income bracket equal visual real estate.

Colour encodes World Bank region rather than income group. I tried income-group colouring, but it was redundant with the x-axis (income countries cluster left, high-income right). Region reveals something new: geographic clustering. The South Asia and MENA bubbles sit higher than their income would predict, confirming the positive-deviance story.

I label the 6 most populous countries because they drive the global aggregate. When India moves, the world average moves. The labels follow each country across frames so you can track their trajectory.

## What I rejected

A connected scatter (trails on every country) looked beautiful in a 10-country prototype but became spaghetti with 150+. Trails are reserved for 5 key countries in the static PNG version.

## How to read it

Press play or drag the slider. Bigger bubbles = more young people. Countries moving right-and-down are improving (richer, lower NEET). Countries moving left-and-up are in trouble. Hover for exact values.

**[Open the live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/12_gapminder_bubbles.html)**

## What I am unsure about

Bubble size is imprecise -- humans are bad at comparing circle areas. The chart conveys *magnitude* (India is big) but not *exact population*. That is a known trade-off with bubble charts, and hover text compensates.

The full code and data are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/12_gapminder_bubbles).
