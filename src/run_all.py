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

    print(f"\n{'=' * 60}")
    print("  All steps complete!")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
