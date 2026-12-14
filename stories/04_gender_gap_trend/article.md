---
title: "The Gender Gap in Youth NEET: Where It's Closing, Widening, and Going Nowhere"
subtitle: "25 countries still have a gender NEET gap above 10 percentage points — and many are stuck"
tags: [Gender Gap, Youth NEET, SDG 8, Women's Employment, Data Analysis]
---

The gender gap in youth NEET rates is one of the clearest signals of structural inequality in the labour market. Where it is closing, something is working. Where it is not, something is blocking progress.

I am Shia, a data analyst, and I explored this question as a Data Analytics & Research Intern at the International Sibling Society (ISS). The gender gap here means the female NEET rate minus the male NEET rate — the number of percentage points by which young women's disengagement exceeds young men's.

## What I did

For each of the 125 countries with at least three years of sex-disaggregated NEET data, I estimated the trend in the gender gap using a simple linear slope. A negative slope means the gap is closing; a positive slope means it is widening. I then identified three groups:

1. **Closing fastest** — the 5 countries with the most negative slopes
2. **Widening fastest** — the 5 countries with the most positive slopes
3. **Stuck above 10 pp** — countries where the gap exceeds 10 percentage points and the slope is near zero (less than 0.5 pp per year in either direction)

## What I found

![Gender gap trends](gender_gap_trend.png)

Of 125 countries, 25 still have a gender gap above 10 pp; 9 of these are stuck (slope < 0.5 pp/yr), and 6 countries are seeing the gap actively widen.

The chart shows a slope for each of the 15 highlighted countries: a line from the earliest to the latest gap value, coloured by group. Green lines slope downward (closing), red lines slope upward (widening), and orange lines stay flat at a high level (stuck).

The stuck countries are arguably the most concerning. A widening gap at least generates urgency. A stuck gap suggests that whatever the country is doing — or not doing — has become normalised.

## What it means

For ISS, the actionable insight is about where to focus gender-specific programming. In stuck countries, the standard approach is not working — these places need a different intervention model, likely one that tackles the root causes of female inactivity: care work, early marriage, social norms around women's roles.

In widening countries, there may be an emerging crisis that requires rapid response. In closing countries, it is worth understanding what is working and whether it can be replicated.

## What I am unsure about

The slope is a linear summary of a potentially non-linear trajectory. A country might have seen its gap close and then reopen. The analysis also measures rates, not people — a small percentage-point gap in a large country can affect more young women than a wide gap in a small one.

The full analysis and code are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/04_gender_gap_trend).
