# Youth NEET and the Promise We Didn't Keep
## A Data Story on SDG 8.6.1 | Podcast Script (~6-7 min)

---

Hi, I'm Shia, a Data Analytics and Research Intern at the International Sibling Society. This is my first cycle project, and I want to tell you about a number that describes millions of young lives — and a promise the world made but didn't keep.

[pause]

The number is called the NEET rate — that's the share of young people aged 15 to 24 who are Not in Education, Employment, or Training. If you're NEET, you're not in school, you don't have a job, and you're not learning a trade. You're stuck. And in 2015, the United Nations set a target under Sustainable Development Goal 8.6: substantially reduce youth NEET by 2020.

So — did we?

[pause]

To find out, I pulled data from the World Bank's World Development Indicators, which compiles ILO modeled estimates for almost every country. I tracked three NEET indicators — total, female, and male — across 2015 to 2024. That gave me roughly 3,800 data points covering 169 countries after cleaning.

But here's the first thing I learned: you can't just average all countries together. The number of countries reporting data changes every year — 95 in 2015, 119 in 2019, back to 97 in 2024. If India suddenly appears in your sample with a 31 percent NEET rate and 1.4 billion people, your average jumps — not because the world got worse, but because your sample changed. That's composition bias.

[pause]

So I built three trend lines. The first is a simple unweighted mean — every country counts the same. The second is population-weighted — bigger countries count more. And the third is a balanced panel: 64 countries that have data for every single year from 2015 to 2024. Same countries, every year, no compositional tricks. That panel is the cleanest signal.

Here's what the balanced panel shows. In 2015, the average NEET rate was 15.9 percent. By 2020 — the SDG target year — it was still 15.9 percent. Zero change. The world did not meet the target. Not even close.

[pause]

But the story doesn't end there. After 2020, something interesting happened. The rate dropped — to 14.8 percent in 2021, then 13.0 in 2023, and 12.8 in 2024. That's a 3.1 percentage point decline over the full decade, with almost all of it happening after the target deadline had already passed.

Now let's talk about COVID. On the balanced panel, the NEET rate jumped from 14.3 percent in 2019 to 15.9 percent in 2020 — a 1.5 percentage point spike in a single year. Lockdowns, school closures, economic contraction — they hit young people hard. But by 2021 it was already recovering. The pandemic was a shock, not a permanent shift.

[pause]

The gender gap is stubborn. In 2024, the female NEET rate averaged 18.9 percent compared to 14.0 for males — a gap of nearly 5 percentage points. That gap has narrowed slightly since 2017, when it was almost 8 points, but it's still enormous. In South Asia and the Middle East, young women are two to three times more likely to be NEET than young men, often because of unpaid care work and social norms that keep them out of the labor force entirely.

[pause]

Regional differences are stark. Population-weighted, South Asia sits at 23.2 percent, the Middle East and North Africa at 22.9, and Sub-Saharan Africa at 20.7. At the other end, Europe and Central Asia are at 11.5 and North America at 11.7. The gap between the highest and lowest region is more than 11 percentage points.

At the country level, the range is even wider. Vanuatu reported a 47.5 percent NEET rate in 2020. Iceland reported 4.0 percent in 2024. The biggest improver was Armenia, which cut its rate by 15 points. The biggest worsener was Lao PDR, which rose by nearly 16.

[pause]

I should be honest about the limitations. The balanced panel of 64 countries skews toward richer nations with better statistical infrastructure. Many Sub-Saharan African and small-island countries are missing data entirely. The ILO fills gaps with modeled estimates, which are projections — not survey observations. And the NEET indicator doesn't tell you about the quality of a job or whether someone is in meaningful education. A young person in exploitative informal work is not counted as NEET, even though their situation may be just as precarious.

I also flagged eight country-years as outliers — values above 50 percent that likely reflect measurement problems rather than reality. Belarus at 65.7 percent in 2024, for example, is almost certainly a classification anomaly.

[pause]

So what does this mean for the International Sibling Society? Our work centers on young people and the systems around them. This data tells us that the global architecture meant to protect youth — SDG 8.6 — fell short. Progress is happening now, but it's uneven, it's late, and it's leaving behind the most vulnerable: young women, young people in South Asia and Africa, and those in countries too under-resourced to even show up in the data.

[pause]

That's the number. 15.9 to 15.9 — zero progress where it was promised. And 12.8 today — real progress, but only after the deadline passed and only in the countries we can see.

Thanks for listening.

---

*Script by Shia | ISS Internship, Cycle 1 | SDG 8.6.1 Analysis*
