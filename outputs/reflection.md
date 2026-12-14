# Cycle 1 Reflection

For my first ISS internship cycle, I built an end-to-end data analysis of SDG indicator 8.6.1 — the youth NEET rate — using World Bank data from 2015 to 2024. The pipeline fetches raw data from the API, cleans and reshapes it, runs statistical analysis, generates six static charts and an interactive Plotly dashboard, exports Tableau-ready files, and writes a summary with real numbers. Everything runs with one command (`python src/run_all.py`).

The hardest challenge was realizing that a simple average doesn't tell a simple story. When I first computed a population-weighted global trend, it showed a sharp upward jump in 2018 that looked alarming — until I checked which countries entered the sample that year. India and Pakistan, with a combined population of 1.6 billion and NEET rates above 30%, appeared for the first time. The jump was composition bias, not a real worsening. Building a balanced panel of 64 countries with data for all 10 years solved this, and it taught me that how you define your denominator matters as much as the numerator.

Outlier handling was another lesson. Belarus showed a 65.7% NEET rate in 2024 — a figure that makes no sense for a European country. Rather than silently dropping it, I built explicit rules (rate above 50% or a spike exceeding 15 percentage points from both neighbours), flagged those rows with a reason column, and excluded them from analysis while keeping them in the clean files. That transparency felt important: data cleaning decisions should be visible, not buried.

I also ran into a mundane but instructive bug: the World Bank API returns "Sub-Saharan Africa " and "Latin America & Caribbean " with trailing whitespace. Two of my seven regions were silently dropped from the chart until I stripped the strings. It was a good reminder to never trust raw API output.

If I were doing a second cycle, I would add ILO microdata to validate the modeled estimates, weight by actual youth population (which isn't in WDI — I had to use total population as a proxy), and build a time-series decomposition to separate the COVID shock from the underlying trend. I'd also want to look at NEET by education level to understand whether the decline is driven by more people enrolling in school or more people finding jobs.

This project gave me confidence working with real-world messy data and taught me that the most important analytical decisions aren't technical — they're about honesty with the audience about what the numbers can and can't say.
