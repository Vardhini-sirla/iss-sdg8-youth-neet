"""
clean.py – Build tidy long and wide NEET tables from raw World Bank data.

Adds is_outlier flag for:
  - NEET rate > 50%
  - Year-over-year jump > 15 pp compared to both neighbouring years

Merges youth population (SP.POP.1524.TO.IN) for weighted averages.

Outputs:
  data/clean/neet_long.csv   – one row per country-year-sex (with is_outlier)
  data/clean/neet_wide.csv   – one row per country-year (with is_outlier)
  data/clean/outliers.csv    – just the flagged rows with reason
  data/clean/coverage.csv    – countries with data per year
"""

import pathlib
import pandas as pd
import numpy as np

BASE = pathlib.Path(__file__).resolve().parent.parent
RAW = BASE / "data" / "raw"
CLEAN = BASE / "data" / "clean"

OUTLIER_THRESHOLD = 50.0   # absolute rate cap
JUMP_THRESHOLD = 15.0      # pp jump vs both neighbours


def load_raw() -> pd.DataFrame:
    path = RAW / "neet_all_raw.csv"
    if not path.exists():
        raise FileNotFoundError(f"Raw data not found at {path}. Run fetch.py first.")
    return pd.read_csv(path)


def load_countries() -> pd.DataFrame:
    path = RAW / "countries.csv"
    if not path.exists():
        return pd.DataFrame()
    return pd.read_csv(path)


def load_population() -> pd.DataFrame:
    path = RAW / "SP.POP.TOTL.csv"
    if not path.exists():
        return pd.DataFrame()
    return pd.read_csv(path)


def flag_outliers(df_long: pd.DataFrame) -> pd.DataFrame:
    """Flag outliers using Total-sex rows only, then propagate to Female/Male.

    Rules (applied only to non-aggregate, sex=Total rows):
      1. NEET rate > 50%
      2. Year-over-year jump > 15 pp from BOTH neighbouring years (interior spike)
    """
    df = df_long.copy()
    df["is_outlier"] = False
    df["outlier_reason"] = ""

    # Work only on non-aggregate Total rows for detection
    total_mask = (~df["is_aggregate"]) & (df["sex"] == "Total")

    # Rule 1: absolute threshold > 50%
    mask_abs = total_mask & (df["neet_rate"] > OUTLIER_THRESHOLD)
    df.loc[mask_abs, "is_outlier"] = True
    df.loc[mask_abs, "outlier_reason"] = "rate>" + str(int(OUTLIER_THRESHOLD)) + "%; "

    # Rule 2: spike detection on Total sex only, interior points only
    for iso3, grp in df[total_mask].groupby("iso3"):
        grp = grp.sort_values("year")
        if len(grp) < 3:          # need at least 3 points to detect interior spike
            continue
        rates = grp["neet_rate"].values
        idxs = grp.index.values
        for i in range(1, len(rates) - 1):   # interior points only
            jump_prev = abs(rates[i] - rates[i - 1])
            jump_next = abs(rates[i] - rates[i + 1])
            if jump_prev > JUMP_THRESHOLD and jump_next > JUMP_THRESHOLD:
                idx = idxs[i]
                df.loc[idx, "is_outlier"] = True
                df.loc[idx, "outlier_reason"] = (
                    df.loc[idx, "outlier_reason"] +
                    f"spike(prev={jump_prev:.1f}pp,next={jump_next:.1f}pp); "
                )

    # Propagate: if Total row for a country-year is outlier, flag Female/Male too
    outlier_keys = df[df["is_outlier"]][["iso3", "year"]].drop_duplicates()
    if len(outlier_keys) > 0:
        df = df.merge(
            outlier_keys.assign(_flag=True),
            on=["iso3", "year"], how="left"
        )
        df["is_outlier"] = df["is_outlier"] | df["_flag"].fillna(False)
        df = df.drop(columns=["_flag"])
        # Fill reason for propagated rows
        df.loc[(df["is_outlier"]) & (df["outlier_reason"] == ""), "outlier_reason"] = "propagated from Total"

    return df


def main():
    CLEAN.mkdir(parents=True, exist_ok=True)

    df = load_raw()
    countries = load_countries()
    pop = load_population()

    # Drop rows with no NEET rate
    df = df.dropna(subset=["neet_rate"])

    # Keep 2015-2024
    df = df[(df["year"] >= 2015) & (df["year"] <= 2024)].copy()

    # Merge country metadata
    if not countries.empty:
        meta = countries[["iso3", "region", "income_level", "is_aggregate"]].copy()
        df = df.merge(meta, on="iso3", how="left")
    else:
        df["region"] = ""
        df["income_level"] = ""
        df["is_aggregate"] = False

    # Normalize sex column
    df["sex"] = df["sex"].str.capitalize()

    # Fix known country-name issues from WB API
    df.loc[df["country"] == "Naoero", "country"] = "Nauru"

    # Strip trailing whitespace from region names (WB API artefact)
    if "region" in df.columns:
        df["region"] = df["region"].str.strip()

    # Merge youth population
    if not pop.empty:
        pop_clean = pop.dropna(subset=["population"])[["iso3", "year", "population"]].copy()
        pop_clean["year"] = pop_clean["year"].astype(int)
        df = df.merge(pop_clean, on=["iso3", "year"], how="left")
    else:
        df["population"] = np.nan

    # Select and order columns for long table
    long_cols = ["country", "iso3", "region", "income_level", "is_aggregate",
                 "year", "sex", "neet_rate", "population"]
    df_long = df[long_cols].sort_values(["country", "year", "sex"]).reset_index(drop=True)

    # Data types
    df_long["year"] = df_long["year"].astype(int)
    df_long["neet_rate"] = df_long["neet_rate"].astype(float)
    df_long["is_aggregate"] = df_long["is_aggregate"].astype(bool)

    # Flag outliers
    df_long = flag_outliers(df_long)

    # Print outlier summary
    outliers = df_long[(df_long["is_outlier"]) & (~df_long["is_aggregate"])].copy()
    n_outlier_points = len(outliers)
    n_outlier_cy = outliers[["iso3", "year"]].drop_duplicates().shape[0]
    print(f"Outliers flagged: {n_outlier_points} rows ({n_outlier_cy} country-year pairs)")
    if n_outlier_points > 0:
        summary = (outliers[outliers["sex"] == "Total"]
                   [["country", "iso3", "year", "neet_rate", "outlier_reason"]]
                   .sort_values("neet_rate", ascending=False))
        print(summary.to_string(index=False))
        outliers.to_csv(CLEAN / "outliers.csv", index=False)

    df_long.to_csv(CLEAN / "neet_long.csv", index=False)
    print(f"\nLong table: {len(df_long)} rows, {df_long['iso3'].nunique()} entities")
    print(f"  Columns & dtypes:\n{df_long.dtypes.to_string()}\n")

    # Wide table: pivot sex into columns
    # For wide, take the Total row's outlier status and population
    extra_cols = ["iso3", "year", "is_outlier", "outlier_reason", "population"]
    total_rows = df_long[df_long["sex"] == "Total"][extra_cols].copy()

    df_wide = df_long.pivot_table(
        index=["country", "iso3", "region", "income_level", "is_aggregate", "year"],
        columns="sex",
        values="neet_rate",
    ).reset_index()
    df_wide.columns.name = None

    # Rename pivoted columns
    rename = {}
    for col in ["Total", "Female", "Male"]:
        if col in df_wide.columns:
            rename[col] = f"neet_{col.lower()}"
    df_wide = df_wide.rename(columns=rename)

    # Merge outlier flag and population from total rows
    df_wide = df_wide.merge(
        total_rows[["iso3", "year", "is_outlier", "outlier_reason", "population"]],
        on=["iso3", "year"], how="left"
    )

    # Gender gap
    if "neet_female" in df_wide.columns and "neet_male" in df_wide.columns:
        df_wide["gender_gap"] = df_wide["neet_female"] - df_wide["neet_male"]

    df_wide.to_csv(CLEAN / "neet_wide.csv", index=False)
    print(f"Wide table: {len(df_wide)} rows")

    # Coverage table
    real = df_long[(~df_long["is_aggregate"]) & (~df_long["is_outlier"])].copy()
    coverage = real.groupby("year")["iso3"].nunique().reset_index()
    coverage.columns = ["year", "countries_with_data"]

    # Countries with no data at all
    all_countries = set()
    if not countries.empty:
        all_countries = set(countries[~countries["is_aggregate"]]["iso3"])
    countries_with_data = set(real["iso3"].unique())
    no_data = sorted(all_countries - countries_with_data)

    coverage.to_csv(CLEAN / "coverage.csv", index=False)
    print(f"\nCoverage by year (excluding outliers):\n{coverage.to_string(index=False)}")
    print(f"\nCountries with zero NEET data (2015-2024): {len(no_data)}")
    if no_data:
        pd.DataFrame({"iso3": no_data}).to_csv(CLEAN / "no_data_countries.csv", index=False)

    print("\n=== clean.py complete ===")


if __name__ == "__main__":
    main()
