import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def pct_vs_placebo(creatine_mean: float, placebo_mean: float) -> float | None:
    """Calculate percent difference relative to placebo mean."""
    if abs(placebo_mean) < 1e-9:
        return None
    return (creatine_mean - placebo_mean) / placebo_mean * 100


def label_vs_placebo(metric_label: str, creatine_mean: float, placebo_mean: float) -> str:
    """Generate label for percent vs placebo comparison."""
    if metric_label.startswith("RT"):
        return f"Δ vs PL\n{(creatine_mean - placebo_mean):+.1f} pp"

    pct = pct_vs_placebo(creatine_mean, placebo_mean)
    if pct is None or abs(placebo_mean) < 0.25:
        return f"Δ vs PL\n{(creatine_mean - placebo_mean):+.2f}"
    return f"Δ vs PL\n{pct:+.0f}%"


def main(df, png_dir=None):
    """Generate gender outcomes chart.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR

    df = df.copy()
    df["reaction_time_pct_faster"] = (
        (df["reaction_time_ms_pre"] - df["reaction_time_ms_post"]) / df["reaction_time_ms_pre"] * 100
    )

    metrics = [
        ("Bench Δ (kg)", "bench_press_change_kg"),
        ("Squat Δ (kg)", "squat_change_kg"),
        ("Reps Δ", "repetitions_bench_change"),
        ("Memory Δ", "memory_score_change"),
        ("RT (% faster)", "reaction_time_pct_faster"),
    ]

    female_cr = []
    female_pl = []
    male_cr = []
    male_pl = []

    for _, col in metrics:
        female_cr.append(df[(df["gender"] == "F") & (df["group"] == "Creatine")][col].mean())
        female_pl.append(df[(df["gender"] == "F") & (df["group"] == "Placebo")][col].mean())
        male_cr.append(df[(df["gender"] == "M") & (df["group"] == "Creatine")][col].mean())
        male_pl.append(df[(df["gender"] == "M") & (df["group"] == "Placebo")][col].mean())

    x = np.arange(len(metrics))
    cluster_gap = 0.28
    bar_w = 0.18

    female_center = x - cluster_gap
    male_center = x + cluster_gap

    male_creatine_color = "#378ADD"
    male_placebo_color = "#A9CCF6"
    female_creatine_color = "#D4537E"
    female_placebo_color = "#F3B4C6"

    fig, ax = plt.subplots(figsize=(14, 6.5))

    b_fc = ax.bar(female_center - bar_w / 2, female_cr, bar_w, color=female_creatine_color, label="Female · Creatine")
    b_fp = ax.bar(female_center + bar_w / 2, female_pl, bar_w, color=female_placebo_color, label="Female · Placebo")
    b_mc = ax.bar(male_center - bar_w / 2, male_cr, bar_w, color=male_creatine_color, label="Male · Creatine")
    b_mp = ax.bar(male_center + bar_w / 2, male_pl, bar_w, color=male_placebo_color, label="Male · Placebo")

    for bars in (b_fc, b_fp, b_mc, b_mp):
        for bar in bars:
            h = bar.get_height()
            ax.annotate(
                f"{h:.2f}",
                xy=(bar.get_x() + bar.get_width() / 2, h),
                xytext=(0, 3),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=9,
                color="#1a1a1a",
            )

    ax.set_xticks(x)
    ax.set_xticklabels([m[0] for m in metrics], fontsize=11)
    ax.set_ylabel("Mean Δ (post−pre)", fontsize=11)
    ax.set_title("Outcome changes by gender — Creatine vs Placebo", fontsize=14, fontweight="bold")
    ax.grid(axis="y", alpha=0.22)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    for i in range(len(metrics)):
        ax.text(female_center[i], -0.06, "F", ha="center", va="top", fontsize=10, color="#666", transform=ax.get_xaxis_transform())
        ax.text(male_center[i], -0.06, "M", ha="center", va="top", fontsize=10, color="#666", transform=ax.get_xaxis_transform())

    for i in range(len(metrics)):
        f_top = max(female_cr[i], female_pl[i])
        m_top = max(male_cr[i], male_pl[i])

        ax.text(
            female_center[i],
            f_top + (abs(f_top) * 0.06 + 0.15),
            label_vs_placebo(metrics[i][0], female_cr[i], female_pl[i]),
            ha="center",
            va="bottom",
            fontsize=9,
            color="#1a1a1a",
        )
        ax.text(
            male_center[i],
            m_top + (abs(m_top) * 0.06 + 0.15),
            label_vs_placebo(metrics[i][0], male_cr[i], male_pl[i]),
            ha="center",
            va="bottom",
            fontsize=9,
            color="#1a1a1a",
        )

    ax.legend(frameon=False, ncol=2, fontsize=10, loc="upper left")

    plt.tight_layout()
    plt.savefig(png_dir / "20_gender_outcomes.png", dpi=150)
    plt.close()
