"""
fetch.py – Download NEET indicator data from the World Bank API v2.

Indicators:
  SL.UEM.NEET.ZS      Youth NEET rate (% of youth, total)
  SL.UEM.NEET.FE.ZS   Youth NEET rate (% of youth, female)
  SL.UEM.NEET.MA.ZS   Youth NEET rate (% of youth, male)

Also fetches the country metadata (region, income level, aggregate flag).
Saves raw JSON and CSV to data/raw/.
"""

import json, pathlib, sys, time
import pandas as pd
import requests

BASE = pathlib.Path(__file__).resolve().parent.parent
RAW = BASE / "data" / "raw"

INDICATORS = {
    "SL.UEM.NEET.ZS": "total",
    "SL.UEM.NEET.FE.ZS": "female",
    "SL.UEM.NEET.MA.ZS": "male",
}

# Total population as weight proxy (no 15-24 pop indicator in WDI)
POP_INDICATOR = "SP.POP.TOTL"

WB_DATA_URL = (
    "https://api.worldbank.org/v2/country/all/indicator/{code}"
    "?date=2015:2024&format=json&per_page=20000"
)
WB_COUNTRY_URL = "https://api.worldbank.org/v2/country?format=json&per_page=400"


def _get_json(url: str, retries: int = 3) -> list | None:
    for attempt in range(retries):
        try:
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            data = r.json()
            if isinstance(data, list) and len(data) >= 2:
                return data
            print(f"  Unexpected response structure from {url}")
            return None
        except Exception as e:
            print(f"  Attempt {attempt+1} failed: {e}")
            if attempt < retries - 1:
                time.sleep(3)
    return None


def fetch_indicator(code: str, label: str) -> pd.DataFrame:
    print(f"Fetching {code} ({label})...")
    url = WB_DATA_URL.format(code=code)
    data = _get_json(url)
    if data is None:
        print(f"  WARNING: Could not fetch {code}")
        return pd.DataFrame()

    # Save raw JSON
    with open(RAW / f"{code}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    records = data[1]
    rows = []
    for rec in records:
        rows.append({
            "country": rec["country"]["value"],
            "iso3": rec["countryiso3code"],
            "year": int(rec["date"]),
            "sex": label.capitalize(),
            "neet_rate": rec["value"],
            "indicator_code": code,
        })
    df = pd.DataFrame(rows)
    df.to_csv(RAW / f"{code}.csv", index=False)
    print(f"  Got {len(df)} records, {df['neet_rate'].notna().sum()} non-null")
    return df


def fetch_countries() -> pd.DataFrame:
    print("Fetching country metadata...")
    data = _get_json(WB_COUNTRY_URL)
    if data is None:
        print("  WARNING: Could not fetch country metadata")
        return pd.DataFrame()

    with open(RAW / "countries.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    rows = []
    for rec in data[1]:
        rows.append({
            "iso3": rec["id"],
            "country": rec["name"],
            "region": rec["region"]["value"],
            "income_level": rec["incomeLevel"]["value"],
            "is_aggregate": rec["region"]["value"] == "Aggregates",
        })
    df = pd.DataFrame(rows)
    df.to_csv(RAW / "countries.csv", index=False)
    print(f"  Got {len(df)} countries/aggregates")
    return df


def main():
    RAW.mkdir(parents=True, exist_ok=True)

    # Fetch all three indicators
    frames = []
    for code, label in INDICATORS.items():
        df = fetch_indicator(code, label)
        frames.append(df)

    if all(f.empty for f in frames):
        print("\nAPI fetch failed for all indicators.")
        # Check for fallback UN file
        fallback = RAW / "SL_TLF_NEET.csv"
        if fallback.exists():
            print(f"Using fallback file: {fallback}")
        else:
            print(
                "No fallback file found. Please download the UN SDG Global Database CSV "
                "for indicator 8.6.1 (series SL_TLF_NEET) and place it at:\n"
                f"  {fallback}"
            )
            sys.exit(1)
    else:
        combined = pd.concat(frames, ignore_index=True)
        combined.to_csv(RAW / "neet_all_raw.csv", index=False)
        print(f"\nSaved combined raw data: {len(combined)} rows")

    # Fetch youth population
    print(f"\nFetching {POP_INDICATOR} (total population for weighting)...")
    pop_url = WB_DATA_URL.format(code=POP_INDICATOR)
    pop_data = _get_json(pop_url)
    if pop_data is not None:
        with open(RAW / f"{POP_INDICATOR}.json", "w", encoding="utf-8") as f:
            json.dump(pop_data, f, indent=2)
        pop_rows = []
        for rec in pop_data[1]:
            pop_rows.append({
                "iso3": rec["countryiso3code"],
                "year": int(rec["date"]),
                "population": rec["value"],
            })
        pop_df = pd.DataFrame(pop_rows)
        pop_df.to_csv(RAW / f"{POP_INDICATOR}.csv", index=False)
        print(f"  Got {len(pop_df)} records, {pop_df['population'].notna().sum()} non-null")
    else:
        print("  WARNING: Could not fetch population data")

    # Fetch country metadata
    countries = fetch_countries()
    if countries.empty:
        print("WARNING: Country metadata not available; clean.py will work without it.")

    print("\n=== fetch.py complete ===")


if __name__ == "__main__":
    main()
