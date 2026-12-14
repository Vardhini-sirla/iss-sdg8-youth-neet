---
title: "Are the Worst-Off Countries Catching Up on Youth NEET?"
subtitle: "Beta and sigma convergence tests across 89 countries tell a cautiously hopeful story"
tags: [Convergence, Youth NEET, SDG 8, Development Economics, Data Analysis]
---

When the countries with the highest youth NEET rates improve faster than the rest, economists call it convergence. It is the best-case scenario for global progress -- the gap narrows on its own.

I am Shia, a data analyst, and I tested whether this is happening for youth NEET during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS).

## Two tests of convergence

I ran two standard checks:

**Beta convergence** asks: did countries that started with higher NEET in 2015 see bigger declines? I plotted each country's change (latest minus 2015) against its 2015 level and fitted a regression line. A negative slope means catching up.

**Sigma convergence** asks: is the spread across countries getting smaller? I tracked the standard deviation of NEET rates across countries each year.

## What I found

![Convergence charts](convergence.png)

Beta convergence slope is -0.25 (catching up): countries starting with higher NEET in 2015 saw larger declines. Cross-country spread (sigma) is narrowing at 0.07 pp/year.

The left panel shows the beta scatter: each dot is a country, with 2015 NEET on the x-axis and the change since then on the y-axis. The downward slope confirms that higher-NEET countries tended to improve more. The right panel tracks sigma (cross-country spread) year by year.

Together, the two tests paint a cautiously hopeful picture. There is some natural regression toward the mean -- but the convergence is slow.

## What it means for ISS

Convergence provides a tailwind, but it is not fast enough to meet SDG targets. ISS programming in high-NEET countries can amplify an existing trend rather than starting from scratch.

## What I am unsure about

Beta convergence is a statistical pattern, not a cause. It could reflect regression to the mean rather than genuine policy improvement. Sigma convergence is also sensitive to which countries report data each year -- if data-poor high-NEET countries drop out, the spread shrinks for the wrong reason.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/06_convergence).
