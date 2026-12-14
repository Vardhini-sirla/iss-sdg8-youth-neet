---
title: "Most Young NEETs Aren't Unemployed — They've Stopped Looking"
subtitle: "In 159 countries, inactivity explains more youth NEET than unemployment. That changes what programmes should do."
tags: [Youth NEET, Unemployment, Inactivity, SDG 8, Programme Design]
---

When we hear "youth not in education, employment, or training," most of us picture young people who want a job but cannot find one. That picture is incomplete — and acting on it alone wastes money.

I am Shia, a data analyst, and this finding came from my work as a Data Analytics & Research Intern at the International Sibling Society (ISS). I wanted to know: of the young people counted as NEET, how many are actually looking for work (unemployed) versus how many have dropped out of the labour force entirely (inactive)?

## How I decomposed NEET

NEET captures two distinct groups:
- **Unemployed youth**: in the labour force, actively seeking work, but without a job.
- **Inactive youth**: not in the labour force at all — not working, not looking, and not in school.

Using youth unemployment rates and labour-force participation rates from the World Bank, I estimated each group's share of the total NEET rate for 159 countries. The arithmetic is straightforward: the inactive share equals the gap between 100% and the labour-force participation rate, divided by the NEET rate.

## What I found

![NEET decomposition by country](unemp_vs_inactivity.png)

Across 159 countries, a median 76% of youth NEET is explained by inactivity rather than unemployment; 20 countries have high NEET rates driven almost entirely by inactivity, not joblessness.

The left panel shows the top 20 NEET countries, with each bar split into the inactive share (orange) and the unemployed share (blue). The right panel breaks this down by sex for the top 10, showing that inactivity is an even larger share of female NEET in almost every case.

The countries where NEET is high but unemployment is low are the most striking. In these places, the problem is not a shortage of jobs — it is a shortage of participation. Young people, especially young women, are not entering the labour market at all.

## What it means for programme design

This matters because the solution depends on the diagnosis. In unemployment-driven countries, the answer is demand-side: employer partnerships, subsidised hiring, skills matching. In inactivity-driven countries, the answer is removing the barriers to participation: childcare, transportation, social norms around women's work, and re-engagement pathways for discouraged youth.

For ISS, the practical implication is that a one-size-fits-all jobs programme will underperform. The first step in any new country should be checking which side of the NEET equation dominates — and designing accordingly.

## What I am unsure about

The decomposition is an approximation. NEET data, unemployment data, and LFPR data may not come from the same survey year, and "inactivity" lumps together very different situations — a young woman caring for siblings, a young man who has given up after repeated rejection, and a person with a disability all count the same.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/03_unemp_vs_inactivity).
