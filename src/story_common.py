"""
story_common.py – Shared helpers for decision-story analyses.

Provides data loaders, World Bank API fetch, chart styling, and outlier filtering.
"""

import json, pathlib, time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import numpy as np
import pandas as pd
import requests

BASE = pathlib.Path(__file__).resolve().parent.parent
CLEAN = BASE / "data" / "clean"
RAW = BASE / "data" / "raw"
STORIES = BASE / "stories"

SOURCE = "Source: World Bank WDI / ILO, SDG 8.6.1"

# ── Colour palette (matches existing charts.py) ──────────────────────
C = {
    "primary": "#1b4f72",
    "female":  "#c0392b",
    "male":    "#2471a3",
    "accent":  "#e67e22",
    "balanced":"#27ae60",
    "light":   "#aed6f1",
    "gap":     "#f5b7b1",
    "grid":    "#ecf0f1",
    "grey":    "#bdc3c7",
    "dark":    "#2c3e50",
    "improve": "#27ae60",
    "worsen":  "#c0392b",
}

# ── Chart defaults ────────────────────────────────────────────────────
FIGSIZE = (16, 9)       # 1600×900 at 200 dpi
DPI = 200
COVER_SIZE = (12, 6.75) # 1200×675 at 200 dpi (but we set dpi=200 → double, so adjust)
FONT_FAMILY = "sans-serif"

plt.rcParams.update({
    "font.family": FONT_FAMILY,
    "axes.titlesize": 14,
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "savefig.bbox": "tight",
})


def style_ax(ax, title=""):
    """Apply standard styling to an axis."""
    ax.set_title(title, fontsize=14, fontweight="bold", pad=12)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_facecolor("white")
    ax.figure.patch.set_facecolor("white")
    return ax


def add_source(fig, text=SOURCE):
    """Add source footnote to bottom-left of figure."""
    fig.text(0.02, 0.01, text, fontsize=7, color="grey", style="italic")


def save_chart(fig, path, dpi=DPI):
    """Save a figure and close it."""
    fig.savefig(path, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  Saved: {path}")


def make_cover(key_number, finding, path):
    """Create a 1200×675 Medium cover image with the key number big."""
    fig, ax = plt.subplots(figsize=(12, 6.75))
    ax.axis("off")
    ax.text(0.5, 0.55, key_number, transform=ax.transAxes,
            fontsize=72, fontweight="bold", ha="center", va="center",
            color=C["primary"])
    ax.text(0.5, 0.25, finding, transform=ax.transAxes,
            fontsize=18, ha="center", va="center", color=C["dark"],
            wrap=True, style="italic")
    fig.text(0.02, 0.02, SOURCE, fontsize=7, color="grey", style="italic")
    fig.patch.set_facecolor("white")
    save_chart(fig, path, dpi=100)  # 1200×675 at 100 dpi from 12×6.75


# ── Data loaders ──────────────────────────────────────────────────────

def load_long(exclude_outliers=True, exclude_aggregates=True):
    """Load neet_long.csv with standard filters."""
    df = pd.read_csv(CLEAN / "neet_long.csv")
    df["is_aggregate"] = df["is_aggregate"].astype(bool)
    df["is_outlier"] = df["is_outlier"].fillna(False).astype(bool)
    if exclude_aggregates:
        df = df[~df["is_aggregate"]].copy()
    if exclude_outliers:
        df = df[~df["is_outlier"]].copy()
    return df


def load_wide(exclude_outliers=True, exclude_aggregates=True):
    """Load neet_wide.csv with standard filters."""
    df = pd.read_csv(CLEAN / "neet_wide.csv")
    df["is_aggregate"] = df["is_aggregate"].astype(bool)
    df["is_outlier"] = df["is_outlier"].fillna(False).astype(bool)
    if exclude_aggregates:
        df = df[~df["is_aggregate"]].copy()
    if exclude_outliers:
        df = df[~df["is_outlier"]].copy()
    return df


def load_countries():
    """Load country metadata."""
    return pd.read_csv(RAW / "countries.csv")


# ── World Bank API fetch ─────────────────────────────────────────────

WB_URL = (
    "https://api.worldbank.org/v2/country/all/indicator/{code}"
    "?date=2015:2024&format=json&per_page=20000"
)


def _get_json(url, retries=3):
    for attempt in range(retries):
        try:
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            data = r.json()
            if isinstance(data, list) and len(data) >= 2:
                return data
            return None
        except Exception as e:
            print(f"  Attempt {attempt+1} failed: {e}")
            if attempt < retries - 1:
                time.sleep(3)
    return None


def fetch_wb_indicator(code, label=None, cache=True):
    """Fetch a World Bank indicator, caching to data/raw/.

    Returns a DataFrame with columns: iso3, year, {label or code}.
    """
    if label is None:
        label = code
    cache_path = RAW / f"{code}.csv"

    if cache and cache_path.exists():
        print(f"  Using cached {code}")
        df = pd.read_csv(cache_path)
        # Normalise column names – the raw pipeline stores different schemas
        if "population" in df.columns:
            value_col = "population"
        elif "value" in df.columns:
            value_col = "value"
        elif label in df.columns:
            value_col = label
        else:
            # Assume last numeric column is the value
            value_col = [c for c in df.columns if c not in ("iso3", "year", "country", "sex", "indicator_code", "neet_rate")][0] if len(df.columns) > 2 else df.columns[-1]
        out = df[["iso3", "year"]].copy()
        out[label] = df[value_col]
        return out

    print(f"  Fetching {code} from World Bank API...")
    url = WB_URL.format(code=code)
    data = _get_json(url)
    if data is None:
        print(f"  WARNING: Could not fetch {code}")
        return pd.DataFrame()

    # Save raw
    RAW.mkdir(parents=True, exist_ok=True)
    with open(RAW / f"{code}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    rows = []
    for rec in data[1]:
        rows.append({
            "iso3": rec["countryiso3code"],
            "year": int(rec["date"]),
            label: rec["value"],
        })
    df = pd.DataFrame(rows)
    df.to_csv(cache_path, index=False)
    print(f"  Got {len(df)} records, {df[label].notna().sum()} non-null")
    return df
