import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def main(df, png_dir=None):
    """Generate duration breakdown chart.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR

    df = df.copy()
    cr = df[df["group"] == "Creatine"].copy()
    cr["reaction_time_pct_faster"] = (
        (cr["reaction_time_ms_pre"] - cr["reaction_time_ms_post"]) / cr["reaction_time_ms_pre"] * 100
    )

    metrics = [
        ("Bench press Δ (kg)", "bench_press_change_kg"),
        ("Squat Δ (kg)", "squat_change_kg"),
        ("Bench reps Δ", "repetitions_bench_change"),
        ("Memory score Δ", "memory_score_change"),
        ("Reaction time (% faster)", "reaction_time_pct_faster"),
    ]

    durations = sorted(cr["duration_weeks"].unique())
    x = np.arange(len(metrics))
    width = min(0.18, 0.8 / max(1, len(durations)))

    base = np.linspace(0.25, 1.0, len(durations))
    colors = [(0.114 * s, 0.620 * s, 0.459 * s, 1.0) for s in base]

    fig, ax = plt.subplots(figsize=(12.5, 6))
    for i, (dur, color) in enumerate(zip(durations, colors)):
        g = cr[cr["duration_weeks"] == dur]
        vals = [g[col].mean() for _, col in metrics]
        offset = (i - (len(durations) - 1) / 2) * width
        ax.bar(x + offset, vals, width, label=f"{dur} wk", color=color)

    ax.set_xticks(x)
    ax.set_xticklabels([m[0] for m in metrics], fontsize=11)
    ax.set_ylabel("Mean Δ (post−pre)", fontsize=11)
    ax.set_title("Duration breakdown — creatine group", fontsize=13, fontweight="bold")
    ax.legend(title="Duration", fontsize=9, title_fontsize=10, ncol=min(6, len(durations)))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.savefig(png_dir / "04_duration_breakdown.png", dpi=150)
    plt.close()
