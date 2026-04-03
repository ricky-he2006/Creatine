import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def cohens_d(a, b):
    """Calculate Cohen's d effect size."""
    pooled_sd = np.sqrt((a.std(ddof=1)**2 + b.std(ddof=1)**2) / 2)
    return (a.mean() - b.mean()) / pooled_sd


def main(df, png_dir=None):
    """Generate Cohen's d effect size chart.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR

    df = df.copy()
    cr = df[df["group"] == "Creatine"]
    pl = df[df["group"] == "Placebo"]
    cr["reaction_time_pct_faster"] = (
        (cr["reaction_time_ms_pre"] - cr["reaction_time_ms_post"]) / cr["reaction_time_ms_pre"] * 100
    )
    pl["reaction_time_pct_faster"] = (
        (pl["reaction_time_ms_pre"] - pl["reaction_time_ms_post"]) / pl["reaction_time_ms_pre"] * 100
    )

    metrics = ["Bench press", "Squat", "Bench reps", "Memory score", "Reaction time (% faster)"]
    d_vals = [
        cohens_d(cr["bench_press_change_kg"], pl["bench_press_change_kg"]),
        cohens_d(cr["squat_change_kg"], pl["squat_change_kg"]),
        cohens_d(cr["repetitions_bench_change"], pl["repetitions_bench_change"]),
        cohens_d(cr["memory_score_change"], pl["memory_score_change"]),
        cohens_d(cr["reaction_time_pct_faster"], pl["reaction_time_pct_faster"]),
    ]

    colors = ["#085041" if d > 5 else "#1D9E75" if d > 3 else "#5DCAA5" for d in d_vals]

    fig, ax = plt.subplots(figsize=(11.5, 6.5))
    bars = ax.barh(metrics, d_vals, color=colors, height=0.55)
    ax.axvline(x=0.8, color="#D85A30", linewidth=1.2, linestyle="--", label="Large effect threshold (d=0.8)")
    ax.axvline(x=0.5, color="#EF9F27", linewidth=1.0, linestyle=":", label="Medium effect (d=0.5)")

    for bar, val in zip(bars, d_vals):
        ax.text(val + 0.1, bar.get_y() + bar.get_height() / 2, f"d = {val:.2f}",
                va="center", fontsize=10, fontweight="bold", color="#085041")

    ax.set_xlabel("Cohen's d (standardised effect size)", fontsize=11)
    ax.set_title("Effect size — creatine vs placebo (Cohen's d)", fontsize=13, fontweight="bold")
    ax.legend(fontsize=10, loc="upper left", bbox_to_anchor=(1.01, 1.0), frameon=False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", alpha=0.3)
    ax.set_axisbelow(True)

    plt.tight_layout(rect=[0, 0, 0.84, 1])
    plt.savefig(png_dir / "05_cohens_d.png", dpi=150)
    plt.close()