---
title: "Mapping a Decade of Youth NEET: What 180 Countries Look Like in Motion"
subtitle: "An animated choropleth reveals where progress is real and where data gaps hide the story"
tags: [Data Visualization, Choropleth Map, Youth NEET, SDG 8, Interactive Charts]
---

The median country NEET rate fell from 17.8% in 2015 to 14.3% by 2024; 81% of the 75 countries with data in both years improved.

That is what an animated map of youth NEET rates reveals when you press play and watch a decade unfold. I am Shia, a data analyst, and I built this visualization during my work as a Data Analytics & Research Intern at the International Sibling Society (ISS).

## Why a map

The first version of this chart was a line chart of regional averages. It was accurate but lifeless. You could see that South Asia had high NEET and Europe had low NEET, but you could not see the geography -- the clusters of red across North Africa, the patchwork of data gaps in Sub-Saharan Africa, the way Central Asia sits between two very different neighbours.

A choropleth brings geography back into the conversation. When a funder asks "where is the problem worst?", a map answers the question before you finish speaking.

## Design choices

The colour scale is sequential (YlOrRd) with a fixed range of 0 to 50% across all years. I tried a diverging scale centred on the global median, but it made 20% and 10% look equally "good" when they are not -- 20% means one in five young people is disengaged. A sequential scale makes every shade of red feel urgent.

The range is fixed so that 2020's colours mean the same thing as 2015's. Without this, the animation would recolour the map each frame, and the audience would see motion that is just a shifting baseline.

Hover shows the sex breakdown (female and male rates) without cluttering the map. I considered adding a bivariate colour encoding for the gender gap, but it failed the "explain it in one sentence" test.

## How to read it

Press play or drag the year slider. Dark red means NEET above 30%; pale yellow means below 10%. Grey countries have no data for that year. Hover any country for the exact rate.

**[Open the live interactive version](https://vardhini-sirla.github.io/iss-sdg8-youth-neet/viz/11_animated_map.html)**

Watch for three things: (1) the COVID spike in 2020 -- a brief reddening across Latin America and South Asia; (2) the persistent red band from North Africa through South Asia; (3) the grey zone in Sub-Saharan Africa and the Pacific, where the data simply does not exist.

## What I am unsure about

Choropleth maps make large countries visually dominant. Russia looks enormous but has a moderate NEET rate; Bangladesh is a sliver but has tens of millions of young NEETs. I considered a cartogram (area proportional to population) but it is harder to read and less familiar.

The full code and data are in [the GitHub repository](https://github.com/vardhini-sirla/iss-sdg8-neet/tree/main/stories/11_animated_map).
