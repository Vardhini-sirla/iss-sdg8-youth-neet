# Decision Stories Plan

Ten decision-focused analyses for the ISS SDG 8.6.1 NEET project.

| # | Slug | Decision question | Status |
|---|------|-------------------|--------|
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
  1. Pakistan, Liberia, India, Afghanistan, Mali consistently rank top 5 under 3+ weighting schemes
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
