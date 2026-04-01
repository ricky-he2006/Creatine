"""
Creatine vs Placebo Performance Radar Chart
==========================================

Creates a radar chart comparing average performance improvements between
creatine and placebo groups across key metrics.

This repo uses:
- Δ metrics (post−pre) for bench/squat/reps/memory
- Reaction time expressed as % faster (positive is better)
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


CSV_FILE = "creatine.csv"
CHART_TITLE = "Creatine vs Placebo: Average Performance Improvements"
# OUTFILE is set by generate_pngs.py
if not "OUTFILE" in globals():
    OUTFILE = "21_radar.png"


def load_and_process_data(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath).copy()

    required_cols = [
        "group",
        "bench_press_change_kg",
        "squat_change_kg",
        "repetitions_bench_change",
        "memory_score_change",
        "reaction_time_ms_pre",
        "reaction_time_ms_post",
    ]
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df["reaction_time_pct_faster"] = (
        (df["reaction_time_ms_pre"] - df["reaction_time_ms_post"]) / df["reaction_time_ms_pre"] * 100
    )
    return df


def calculate_metrics(df: pd.DataFrame) -> dict[str, dict[str, float]]:
    creatine_df = df[df["group"] == "Creatine"]
    placebo_df = df[df["group"] == "Placebo"]
    if creatine_df.empty or placebo_df.empty:
        raise ValueError("Dataset must contain both 'Creatine' and 'Placebo' groups.")

    return {
        "Bench Press\nΔ (kg)": {
            "Creatine": float(creatine_df["bench_press_change_kg"].mean()),
            "Placebo": float(placebo_df["bench_press_change_kg"].mean()),
        },
        "Squat\nΔ (kg)": {
            "Creatine": float(creatine_df["squat_change_kg"].mean()),
            "Placebo": float(placebo_df["squat_change_kg"].mean()),
        },
        "Repetitions\nΔ (Bench)": {
            "Creatine": float(creatine_df["repetitions_bench_change"].mean()),
            "Placebo": float(placebo_df["repetitions_bench_change"].mean()),
        },
        "Memory\nΔ": {
            "Creatine": float(creatine_df["memory_score_change"].mean()),
            "Placebo": float(placebo_df["memory_score_change"].mean()),
        },
        "Reaction Time\n(% faster)": {
            "Creatine": float(creatine_df["reaction_time_pct_faster"].mean()),
            "Placebo": float(placebo_df["reaction_time_pct_faster"].mean()),
        },
    }


def create_radar_chart(metrics_data: dict[str, dict[str, float]], title: str):
    metrics = list(metrics_data.keys())
    creatine_values = np.array([metrics_data[m]["Creatine"] for m in metrics], dtype=float)
    placebo_values = np.array([metrics_data[m]["Placebo"] for m in metrics], dtype=float)

    # Normalize per metric to 0–100 scale across both groups (like your script).
    max_values = np.maximum(np.maximum(creatine_values, placebo_values), 1e-6)
    creatine_norm = (creatine_values / max_values) * 100
    placebo_norm = (placebo_values / max_values) * 100

    angles = np.linspace(0, 2 * np.pi, len(metrics), endpoint=False).tolist()
    angles += angles[:1]
    creatine_radar = np.append(creatine_norm, creatine_norm[0])
    placebo_radar = np.append(placebo_norm, placebo_norm[0])

    fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(polar=True))

    ax.plot(angles, creatine_radar, "o-", linewidth=2.5, label="Creatine", color="#1D9E75")
    ax.fill(angles, creatine_radar, alpha=0.25, color="#1D9E75")

    ax.plot(angles, placebo_radar, "o-", linewidth=2.5, label="Placebo", color="#888780")
    ax.fill(angles, placebo_radar, alpha=0.18, color="#888780")

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(metrics, fontsize=12, fontweight="bold", color="#111")
    ax.tick_params(axis="x", pad=18)
    ax.set_ylim(0, 100)
    ax.set_yticks([20, 40, 60, 80, 100])
    ax.set_yticklabels(["20", "40", "60", "80", "100"], fontsize=9, color="#666")
    ax.grid(True, linestyle="--", alpha=0.6)

    plt.title(title, size=16, fontweight="bold", y=1.08)
    plt.legend(loc="upper right", bbox_to_anchor=(1.25, 1.02), fontsize=12, frameon=False)

    # Raw value annotations (Creatine only for clarity).
    for i, (c_val, p_val) in enumerate(zip(creatine_values, placebo_values)):
        angle = angles[i]

        # Push labels slightly outside the polygon so they don't collide with points.
        c_r = min(98, creatine_norm[i] + 7)

        ax.text(
            angle,
            c_r,
            f"{c_val:.1f}",
            ha="center",
            va="center",
            fontsize=12,
            color="#085041",
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#1D9E75", lw=1.1, alpha=0.95),
        )

    # Extra room for outer axis labels so they are fully visible.
    plt.subplots_adjust(top=0.88, bottom=0.08, left=0.08, right=0.92)
    return fig


def print_summary(metrics_data: dict[str, dict[str, float]]) -> None:
    print("\n" + "=" * 68)
    print("CREATINE vs PLACEBO — PERFORMANCE SUMMARY")
    print("=" * 68)
    print(f"{'Metric':<22} {'Creatine':>12} {'Placebo':>12} {'Δ vs PL':>12}")
    print("-" * 68)

    for metric, values in metrics_data.items():
        c = values["Creatine"]
        p = values["Placebo"]
        delta = c - p
        print(f"{metric.replace(chr(10),' '):<22} {c:>12.2f} {p:>12.2f} {delta:>12.2f}")

    print("=" * 68)


def main() -> None:
    df = load_and_process_data(CSV_FILE)
    metrics_data = calculate_metrics(df)
    fig = create_radar_chart(metrics_data, CHART_TITLE)
    print_summary(metrics_data)
    fig.savefig(OUTFILE, dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()

