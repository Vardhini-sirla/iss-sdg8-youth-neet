"""
run_all.py – Execute the full NEET analysis pipeline.

Usage:  python src/run_all.py
"""

import subprocess, sys, pathlib, os

# Force UTF-8 output on Windows
os.environ["PYTHONIOENCODING"] = "utf-8"

BASE = pathlib.Path(__file__).resolve().parent.parent
SRC = BASE / "src"

STEPS = [
    ("fetch.py", "Fetching data from World Bank API"),
    ("clean.py", "Cleaning and reshaping data"),
    ("analyze.py", "Running analysis"),
    ("charts.py", "Generating charts"),
    ("export.py", "Exporting Tableau-ready files"),
    ("summary.py", "Writing summary"),
    ("dashboard.py", "Building interactive dashboard"),
]

# Decision stories (each is self-contained and re-uses data/clean)
STORY_STEPS = [
    ("stories/01_prioritization/analysis.py", "Story 01: Prioritization"),
    ("stories/02_shock_recovery/analysis.py", "Story 02: Shock & Recovery"),
    ("stories/03_unemp_vs_inactivity/analysis.py", "Story 03: Unemployment vs Inactivity"),
    ("stories/04_gender_gap_trend/analysis.py", "Story 04: Gender Gap Trend"),
    ("stories/05_positive_deviance/analysis.py", "Story 05: Positive Deviance"),
    ("stories/06_convergence/analysis.py", "Story 06: Convergence"),
    ("stories/07_leading_indicator/analysis.py", "Story 07: Leading Indicator"),
    ("stories/08_cross_goal/analysis.py", "Story 08: Cross-Goal"),
    ("stories/09_forecast_2030/analysis.py", "Story 09: Forecast 2030"),
    ("stories/10_data_risk/analysis.py", "Story 10: Data Risk"),
    ("stories/11_animated_map/analysis.py", "Story 11: Animated Map"),
    ("stories/12_gapminder_bubbles/analysis.py", "Story 12: Gapminder Bubbles"),
    ("stories/13_heatmap/analysis.py", "Story 13: Heatmap"),
    ("stories/14_bump_chart/analysis.py", "Story 14: Bump Chart"),
    ("stories/15_distribution/analysis.py", "Story 15: Distribution"),
]


def main():
    print("=" * 60)
    print("  ISS SDG 8.6.1 NEET Analysis Pipeline")
    print("=" * 60)

    for script, desc in STEPS:
        print(f"\n{'-' * 50}")
        print(f">> {desc} ({script})")
        print(f"{'-' * 50}")
        result = subprocess.run(
            [sys.executable, str(SRC / script)],
            cwd=str(BASE),
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        if result.returncode != 0:
            print(f"\n** {script} failed with return code {result.returncode}")
            sys.exit(result.returncode)

    # Run decision stories
    print(f"\n{'=' * 60}")
    print("  Decision Stories")
    print(f"{'=' * 60}")
    for script, desc in STORY_STEPS:
        print(f"\n{'-' * 50}")
        print(f">> {desc}")
        print(f"{'-' * 50}")
        result = subprocess.run(
            [sys.executable, str(BASE / script)],
            cwd=str(BASE),
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        if result.returncode != 0:
            print(f"\n** {script} failed with return code {result.returncode}")
            sys.exit(result.returncode)

    print(f"\n{'=' * 60}")
    print("  All steps complete!")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
