"""
export.py – Create Tableau-ready CSV and multi-sheet Excel workbook.

Outputs:
  outputs/tableau/neet_tableau.csv
  outputs/tableau/neet_workbook.xlsx  (sheets: long, wide, regions, coverage)
"""

import json, pathlib
import pandas as pd

BASE = pathlib.Path(__file__).resolve().parent.parent
CLEAN = BASE / "data" / "clean"
OUT = BASE / "outputs"
TAB = OUT / "tableau"


def main():
    TAB.mkdir(parents=True, exist_ok=True)

    long = pd.read_csv(CLEAN / "neet_long.csv")
    wide = pd.read_csv(CLEAN / "neet_wide.csv")
    coverage = pd.read_csv(CLEAN / "coverage.csv")

    # Load region comparison from analysis
    results_path = OUT / "analysis_results.json"
    regions = pd.DataFrame()
    if results_path.exists():
        with open(results_path, encoding="utf-8") as f:
            results = json.load(f)
        if "regions" in results:
            regions = pd.DataFrame(results["regions"])

    # Tableau CSV – clean column names
    tableau = long.copy()
    tableau.columns = [c.replace("_", " ").title() for c in tableau.columns]
    tableau.to_csv(TAB / "neet_tableau.csv", index=False)
    print(f"Tableau CSV: {len(tableau)} rows → outputs/tableau/neet_tableau.csv")

    # Outliers sheet
    outliers_path = CLEAN / "outliers.csv"
    outliers = pd.read_csv(outliers_path) if outliers_path.exists() else pd.DataFrame()

    # Excel workbook
    xlsx_path = TAB / "neet_workbook.xlsx"
    with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
        long.to_excel(writer, sheet_name="long", index=False)
        wide.to_excel(writer, sheet_name="wide", index=False)
        if not regions.empty:
            regions.to_excel(writer, sheet_name="regions", index=False)
        coverage.to_excel(writer, sheet_name="coverage", index=False)
        if not outliers.empty:
            outliers.to_excel(writer, sheet_name="outliers", index=False)
    print(f"Excel workbook: {xlsx_path}")

    print("\n=== export.py complete ===")


if __name__ == "__main__":
    main()
