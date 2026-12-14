# Decision Stories Plan

Ten decision-focused analyses + five visualization stories for the ISS SDG 8.6.1 NEET project.

| # | Slug | Decision question / visualization | Status |
|---|------|-----------------------------------|--------|
| 1 | 01_prioritization | Which 5 countries should a youth-employment program target? | DONE |
| 2 | 02_shock_recovery | How did COVID-19 affect youth NEET by sex and region, and who recovered? | DONE |
| 3 | 03_unemp_vs_inactivity | Is high NEET driven by unemployment or inactivity? | DONE |
| 4 | 04_gender_gap_trend | Where is the gender gap closing, widening, or stuck? | DONE |
| 5 | 05_positive_deviance | Which countries beat expectations given their income level? | DONE |
| 6 | 06_convergence | Are high-NEET countries catching up? | DONE |
| 7 | 07_leading_indicator | Does GDP growth predict NEET changes, and at what lag? | DONE |
| 8 | 08_cross_goal | Does school completion reduce NEET beyond what income explains? | DONE |
| 9 | 09_forecast_2030 | Which countries risk NEET above 20% in 2030? | DONE |
| 10 | 10_data_risk | Does missing data bias the global NEET average? | DONE |
| 11 | 11_animated_map | Animated choropleth of NEET by country and year | DONE |
| 12 | 12_gapminder_bubbles | Gapminder bubble chart: GDP vs NEET vs population | DONE |
| 13 | 13_heatmap | Trajectory heatmap of 40 highest-NEET countries | DONE |
| 14 | 14_bump_chart | Regional NEET rankings bump chart | DONE |
| 15 | 15_distribution | Ridgeline distribution of country NEET rates by year | DONE |

## Structure

Each story lives in `stories/NN_slug/` and contains:
- `analysis.py` — reproducible analysis script
- One or more chart PNGs (spec-defined)
- `medium_cover.png` — 1200x675 header image
- `story.md` — structured decision brief
- `article.md` — Medium-ready draft (700-900 words)

Shared helpers: `src/story_common.py`

## Session log

- **Session 1** (2026-12-14): Stories 1-5 complete. Key findings:
  1. Afghanistan, Pakistan, India, Sudan, Malawi rank top 5 under 3+ weighting schemes (trend requires ≥3 data points spanning 4+ years)
  2. 69% of countries recovered female NEET to pre-COVID levels vs 54% for males by 2023
  3. Median 76% of youth NEET is inactivity, not unemployment; 20 countries inactivity-driven
  4. 25 countries have gender gap >10 pp; 9 stuck, 6 widening
  5. Income explains only 35% of NEET variation (R²=0.35); Burundi and Vanuatu are extreme residuals
- **Session 2** (2026-12-14): Stories 6-10 complete. Key findings:
  6. Beta convergence slope = -0.25; high-NEET countries are catching up. Sigma narrowing at 0.07 pp/yr
  7. 1 pp GDP growth => 0.20 pp NEET decrease same year (p<0.001, 145-country FE panel); no lagged effect
  8. Completion-NEET link not significant after income control (partial r=0.11, p=0.16)
  9. 37 countries have >50% chance of NEET above 20% in 2030; 32 have >75% probability
  10. 60/217 countries missing data; imputation shifts global avg by only +0.1 pp
- **Session 3** (2026-12-14): Visualization stories 11-15 complete. Key insights:
  11. Animated map: 81% of 75 countries with 2015+2024 data improved; median fell 17.8% to 14.3%
  12. Gapminder bubbles: 30/97 countries still above 20% NEET in 2024 despite wide income variation
  13. Heatmap: 5 of 40 highest-NEET countries show visible COVID spike; clustering reveals trajectory groups
  14. Bump chart: South Asia shifted 2 rank positions (largest regional reshuffle)
  15. Distribution (balanced panel, 64 countries): Median NEET fell 14.3% to 11.8% (−2.5 pp); spread narrowed 7.5 to 6.2 pp
