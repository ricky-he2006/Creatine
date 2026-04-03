"""Pre/post comparison plots for all metrics."""

import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))

# Plot definitions: (column_root, ylabel, filename)
PLOTS = [
    ("bench_press_1rm_kg", "Bench press 1RM (kg)", "14_bench_prepost.png"),
    ("squat_1rm_kg", "Squat 1RM (kg)", "15_squat_prepost.png"),
    ("repetitions_bench", "Bench repetitions", "16_reps_prepost.png"),
    ("memory_score", "Memory score", "17_memory_prepost.png"),
    ("reaction_time_ms", "Reaction time (ms)", "13_reaction_time_prepost.png"),
]


def plot_prepost(df, col_root, ylabel, filename, png_dir=None):
    """Generate paired pre vs post comparison plot for a single metric.

    Args:
        df: DataFrame with data
        col_root: Column name root (e.g., "bench_press_1rm_kg" for columns ending in _pre/_post)
        ylabel: Y-axis label
        filename: Output filename
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR
    cr = df[df["group"] == "Creatine"].copy()

    pre = cr[f"{col_root}_pre"].to_numpy()
    post = cr[f"{col_root}_post"].to_numpy()
    rng = np.random.RandomState(0)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Paired dot plot
    x0 = rng.rand(len(pre)) * 0.05 - 0.025
    x1 = 1 + rng.rand(len(post)) * 0.05 - 0.025
    for a, b, xp, xq in zip(pre, post, x0, x1):
        ax1.plot([xp, xq], [a, b], color="#1D9E75", alpha=0.25, linewidth=1.2)
    ax1.scatter(x0, pre, color="#888780", alpha=0.75, s=40, label="Pre", zorder=3)
    ax1.scatter(x1, post, color="#1D9E75", alpha=0.75, s=40, label="Post", zorder=3)
    ax1.plot([0, 1], [pre.mean(), post.mean()], color="#111", linewidth=2.8, zorder=4)
    ax1.scatter([0, 1], [pre.mean(), post.mean()], color="#111", s=65, zorder=4)
    ax1.set(xticks=[0, 1], xticklabels=["Pre", "Post"], ylabel=ylabel)
    ax1.set_title("Creatine — paired pre vs post", fontweight="bold")
    ax1.legend(frameon=False)
    ax1.grid(axis="y", alpha=0.18)
    for sp in ["top", "right"]:
        ax1.spines[sp].set_visible(False)

    # Violin + box
    parts = ax2.violinplot([pre, post], positions=[0, 1], showmeans=False, showextrema=False, widths=0.7)
    for i, pc in enumerate(parts["bodies"]):
        pc.set_facecolor(["#888780", "#1D9E75"][i])
        pc.set_alpha(0.25)
    ax2.boxplot([pre, post], positions=[0, 1], widths=0.28, patch_artist=True, showfliers=False,
                boxprops=dict(facecolor="#fff", edgecolor="#333"),
                medianprops=dict(color="#111", linewidth=2),
                whiskerprops=dict(color="#333"), capprops=dict(color="#333"))
    ax2.set(xticks=[0, 1], xticklabels=["Pre", "Post"], ylabel=ylabel)
    ax2.set_title("Creatine — distribution shift", fontweight="bold")
    ax2.grid(axis="y", alpha=0.18)
    for sp in ["top", "right"]:
        ax2.spines[sp].set_visible(False)

    plt.suptitle(f"{ylabel} — creatine group", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig(png_dir / filename, dpi=150)
    plt.close()


def main(df, png_dir=None):
    """Generate all pre/post comparison plots.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR
    for col_root, ylabel, filename in PLOTS:
        plot_prepost(df, col_root, ylabel, filename, png_dir)
