"""
charts.py – Generate publication-quality PNG charts for the NEET analysis.

Reads outputs/analysis_results.json and data/clean/*.csv.
Saves charts to outputs/charts/ at 150 dpi.
"""

import json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import pandas as pd
import numpy as np

BASE = pathlib.Path(__file__).resolve().parent.parent
CLEAN = BASE / "data" / "clean"
OUT = BASE / "outputs"
CHARTS = OUT / "charts"

SOURCE = "Source: World Bank WDI / ILO, SDG 8.6.1"

# Color palette
C = {
    "primary": "#1b4f72",
    "female": "#c0392b",
    "male": "#2471a3",
    "accent": "#e67e22",
    "balanced": "#27ae60",
    "light": "#aed6f1",
    "gap": "#f5b7b1",
    "grid": "#ecf0f1",
    "bar1": "#1b4f72",
    "bar2": "#aed6f1",
    "improve": "#27ae60",
    "worsen": "#c0392b",
}


def _style(ax, title):
    ax.set_title(title, fontsize=13, fontweight="bold", pad=12)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_facecolor("white")
    ax.figure.patch.set_facecolor("white")


def _source(fig):
    fig.text(0.02, 0.01, SOURCE, fontsize=7, color="grey", style="italic")


def _pct_axis(ax, axis="y"):
    """Set clean 0, 5, 10, ... % ticks."""
    fmt = mtick.FuncFormatter(lambda x, _: f"{x:.0f}%")
    if axis == "y":
        ax.yaxis.set_major_formatter(fmt)
        ax.yaxis.set_major_locator(mtick.MultipleLocator(5))
    else:
        ax.xaxis.set_major_formatter(fmt)
        ax.xaxis.set_major_locator(mtick.MultipleLocator(5))


def chart_world_trend(results):
    data = pd.DataFrame(results["world_trend"])
    wt = pd.DataFrame(results.get("world_trend_weighted", []))
    bp = pd.DataFrame(results.get("world_trend_balanced", []))
    bp_n = results.get("balanced_panel_n", "?")

    fig, ax = plt.subplots(figsize=(10, 5.5))

    # Unweighted mean
    ax.plot(data["year"], data["neet_rate"], marker="o", color=C["primary"],
            linewidth=2.5, markersize=5, zorder=3, label="Unweighted mean")

    # Population-weighted mean
    if not wt.empty:
        ax.plot(wt["year"], wt["neet_rate_weighted"], marker="s", color=C["accent"],
                linewidth=2.5, markersize=5, zorder=3, label="Pop-weighted mean")

    # Balanced panel
    if not bp.empty:
        ax.plot(bp["year"], bp["neet_rate"], marker="D", color=C["balanced"],
                linewidth=2.5, markersize=5, zorder=3,
                label=f"Balanced panel ({bp_n} countries)")

    # Mark 2020
    ax.axvline(2020, color="grey", linestyle="--", alpha=0.4, label="SDG 2020 target year")

    # Data labels for each series
    for _, r in data.iterrows():
        ax.annotate(f'{r["neet_rate"]:.1f}', (r["year"], r["neet_rate"]),
                    textcoords="offset points", xytext=(0, 7), ha="center",
                    fontsize=6.5, color=C["primary"])
    if not wt.empty:
        for _, r in wt.iterrows():
            ax.annotate(f'{r["neet_rate_weighted"]:.1f}', (r["year"], r["neet_rate_weighted"]),
                        textcoords="offset points", xytext=(0, -11), ha="center",
                        fontsize=6.5, color=C["accent"])
    if not bp.empty:
        for _, r in bp.iterrows():
            ax.annotate(f'{r["neet_rate"]:.1f}', (r["year"], r["neet_rate"]),
                        textcoords="offset points", xytext=(0, 7), ha="center",
                        fontsize=6.5, color=C["balanced"])

    _pct_axis(ax)
    ax.set_xlabel("Year")
    ax.set_ylabel("Youth NEET Rate (%)")
    ax.set_xticks(data["year"])
    ax.legend(fontsize=8, loc="upper right")
    _style(ax, "Global Youth NEET Rate (15-24), 2015-2024")
    _source(fig)
    fig.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(CHARTS / "01_world_trend.png", dpi=150)
    plt.close(fig)
    print("  01_world_trend.png")


def chart_gender_gap(results):
    data = pd.DataFrame(results["gender_gap"])
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(data["year"], data["neet_female"], marker="o", color=C["female"],
            linewidth=2, label="Female")
    ax.plot(data["year"], data["neet_male"], marker="s", color=C["male"],
            linewidth=2, label="Male")
    ax.fill_between(data["year"], data["neet_male"], data["neet_female"],
                    alpha=0.15, color=C["gap"], label="Gender gap")
    _pct_axis(ax)
    ax.set_xlabel("Year")
    ax.set_ylabel("Youth NEET Rate (%)")
    ax.set_xticks(data["year"])
    ax.legend(fontsize=9)
    _style(ax, "Youth NEET by Sex - Global, 2015-2024")
    _source(fig)
    fig.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(CHARTS / "02_gender_gap.png", dpi=150)
    plt.close(fig)
    print("  02_gender_gap.png")


def chart_regions(results):
    data = pd.DataFrame(results["regions"])
    # Include all regions, even those missing 2015
    data = data.sort_values("neet_latest", ascending=True).reset_index(drop=True)
    y = np.arange(len(data))
    fig, ax = plt.subplots(figsize=(10, 5.5))
    bar_h = 0.35

    has_2015 = data["neet_2015"].notna()
    ax.barh(y[has_2015] + bar_h / 2, data.loc[has_2015, "neet_2015"], bar_h,
            label="2015", color=C["bar2"])
    ax.barh(y - bar_h / 2, data["neet_latest"], bar_h,
            label="Latest", color=C["bar1"])

    # Value labels
    for i, (_, r) in enumerate(data.iterrows()):
        if pd.notna(r.get("neet_latest")):
            ax.text(r["neet_latest"] + 0.3, i - bar_h / 2,
                    f'{r["neet_latest"]:.1f}%', va="center", fontsize=8, color=C["bar1"])
        if pd.notna(r.get("neet_2015")):
            ax.text(r["neet_2015"] + 0.3, i + bar_h / 2,
                    f'{r["neet_2015"]:.1f}%', va="center", fontsize=8, color="#555555")

    ax.set_yticks(y)
    ax.set_yticklabels(data["region_name"], fontsize=9)
    _pct_axis(ax, axis="x")
    ax.set_xlabel("Youth NEET Rate (%)")
    ax.legend(fontsize=9)
    _style(ax, "Youth NEET by World Bank Region: 2015 vs Latest (pop-weighted)")
    _source(fig)
    fig.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(CHARTS / "03_regions_2015_vs_latest.png", dpi=150)
    plt.close(fig)
    print("  03_regions_2015_vs_latest.png")


def chart_top_bottom(results):
    top10 = pd.DataFrame(results["top10"])
    bottom10 = pd.DataFrame(results["bottom10"])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5))

    # Top 10 — add year to label
    top10 = top10.sort_values("neet_total", ascending=True)
    labels_top = [f'{r["country"]} ({int(r["year"])})' for _, r in top10.iterrows()]
    ax1.barh(labels_top, top10["neet_total"].values, color=C["worsen"])
    for i, (_, r) in enumerate(top10.iterrows()):
        ax1.text(r["neet_total"] + 0.3, i, f'{r["neet_total"]:.1f}%', va="center", fontsize=8)
    _pct_axis(ax1, axis="x")
    _style(ax1, "Top 10 Highest NEET Rates (2020+)")

    # Bottom 10 — add year to label
    bottom10 = bottom10.sort_values("neet_total", ascending=False)
    labels_bot = [f'{r["country"]} ({int(r["year"])})' for _, r in bottom10.iterrows()]
    ax2.barh(labels_bot, bottom10["neet_total"].values, color=C["improve"])
    for i, (_, r) in enumerate(bottom10.iterrows()):
        ax2.text(r["neet_total"] + 0.1, i, f'{r["neet_total"]:.1f}%', va="center", fontsize=8)
    _pct_axis(ax2, axis="x")
    _style(ax2, "Top 10 Lowest NEET Rates (2020+)")

    _source(fig)
    fig.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(CHARTS / "04_top_bottom_countries.png", dpi=150)
    plt.close(fig)
    print("  04_top_bottom_countries.png")


def chart_improvers_worseners(results):
    imp = pd.DataFrame(results["improvers"]).sort_values("change_pp")
    wor = pd.DataFrame(results["worseners"]).sort_values("change_pp", ascending=False)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5))

    # Improvers — labels inside the bars to avoid overlap
    ax1.barh(imp["country"], imp["change_pp"], color=C["improve"])
    for i, (_, r) in enumerate(imp.iterrows()):
        # Place text just inside the end of the bar
        ax1.text(r["change_pp"] + 0.2, i, f'{r["change_pp"]:+.1f} pp', va="center",
                 ha="left", fontsize=7.5)
    _style(ax1, "Top 10 Improvers (2015 -> Latest)")
    ax1.set_xlabel("Change in NEET rate (pp)")
    ax1.tick_params(axis="y", labelsize=8.5)

    # Worseners — labels outside to the right
    ax2.barh(wor["country"], wor["change_pp"], color=C["worsen"])
    for i, (_, r) in enumerate(wor.iterrows()):
        ax2.text(r["change_pp"] + 0.2, i, f'{r["change_pp"]:+.1f} pp', va="center",
                 ha="left", fontsize=7.5)
    _style(ax2, "Top 10 Worseners (2015 -> Latest)")
    ax2.set_xlabel("Change in NEET rate (pp)")
    ax2.tick_params(axis="y", labelsize=8.5)

    _source(fig)
    fig.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(CHARTS / "05_improvers_worseners.png", dpi=150)
    plt.close(fig)
    print("  05_improvers_worseners.png")


def chart_covid(results):
    data = pd.DataFrame(results["covid"])
    bp_n = results.get("balanced_panel_n", "?")

    fig, ax = plt.subplots(figsize=(7, 5))
    colors = [C["primary"], C["worsen"], C["accent"]]
    bars = ax.bar(data["year"].astype(str), data["neet_rate"], color=colors, width=0.6)

    # Value labels on bars
    for bar, (_, r) in zip(bars, data.iterrows()):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.15,
                f'{r["neet_rate"]:.1f}%', ha="center", fontsize=11, fontweight="bold")

    # pp change annotations between bars
    rates = data["neet_rate"].values
    years_str = data["year"].astype(str).values
    for i in range(len(rates) - 1):
        diff = rates[i + 1] - rates[i]
        mid_x = i + 0.5
        mid_y = max(rates[i], rates[i + 1]) + 0.8
        ax.annotate(f'{diff:+.1f} pp', xy=(mid_x, mid_y), ha="center", fontsize=9,
                    color="#333333", fontweight="bold")

    _pct_axis(ax)
    ax.set_ylabel("Youth NEET Rate (%)")
    ax.set_ylim(0, max(data["neet_rate"]) * 1.18)
    _style(ax, f"COVID-19 Impact on Youth NEET (balanced panel, {bp_n} countries)")
    _source(fig)
    fig.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(CHARTS / "06_covid_spike.png", dpi=150)
    plt.close(fig)
    print("  06_covid_spike.png")


def main():
    CHARTS.mkdir(parents=True, exist_ok=True)

    with open(OUT / "analysis_results.json", encoding="utf-8") as f:
        results = json.load(f)

    print("Generating charts...")
    chart_world_trend(results)
    chart_gender_gap(results)
    chart_regions(results)
    chart_top_bottom(results)
    chart_improvers_worseners(results)
    chart_covid(results)
    print("\n=== charts.py complete ===")


if __name__ == "__main__":
    main()
