import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def main(df, png_dir=None):
    """Generate slope graphs showing individual participant changes.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR

    df = df.copy()

    metrics = [
        ("Bench press 1RM (kg)", "bench_press_1rm_kg_pre", "bench_press_1rm_kg_post"),
        ("Squat 1RM (kg)", "squat_1rm_kg_pre", "squat_1rm_kg_post"),
        ("Bench reps", "repetitions_bench_pre", "repetitions_bench_post"),
        ("Memory score", "memory_score_pre", "memory_score_post"),
        ("Reaction time (ms)", "reaction_time_ms_pre", "reaction_time_ms_post"),
    ]

    colors = {"Creatine": "#1D9E75", "Placebo": "#888780"}

    fig, axes = plt.subplots(2, 3, figsize=(17, 10.5))
    axes = axes.flatten()

    for i, (title, pre_col, post_col) in enumerate(metrics):
        ax = axes[i]
        for group, gdf in df.groupby("group"):
            c = colors.get(group, "#444")
            x0 = 0 + (np.random.RandomState(0).rand(len(gdf)) - 0.5) * 0.03
            x1 = 1 + (np.random.RandomState(1).rand(len(gdf)) - 0.5) * 0.03
            for (xp, xq, pre, post) in zip(x0, x1, gdf[pre_col], gdf[post_col]):
                ax.plot([xp, xq], [pre, post], color=c, alpha=0.25, linewidth=1.2)
            ax.scatter([0, 1], [gdf[pre_col].mean(), gdf[post_col].mean()], color=c, s=55, zorder=3, label=group)
            ax.plot([0, 1], [gdf[pre_col].mean(), gdf[post_col].mean()], color=c, linewidth=2.6, alpha=0.9, zorder=3)

        ax.set_title(title, fontsize=12, fontweight="bold", pad=10)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["Pre", "Post"], fontsize=11)
        ax.grid(axis="y", alpha=0.15)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    axes[-1].axis("off")

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=2, frameon=False, fontsize=12, bbox_to_anchor=(0.5, 0.995))
    plt.suptitle("Before vs after — individual change (slope graphs)", fontsize=16, fontweight="bold", y=0.98)
    plt.subplots_adjust(left=0.06, right=0.98, top=0.90, bottom=0.07, wspace=0.25, hspace=0.34)
    plt.savefig(png_dir / "10_slope_graphs.png", dpi=150)
    plt.close()
