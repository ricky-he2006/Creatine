import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def main(df, png_dir=None):
    """Generate dosage × duration heatmap.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR

    df = df.copy()
    cr = df[df["group"] == "Creatine"].copy()

    metric_label = "Bench press Δ (kg)"
    metric_col = "bench_press_change_kg"

    pivot = cr.pivot_table(
        index="dosage_g_per_day",
        columns="duration_weeks",
        values=metric_col,
        aggfunc="mean",
    )

    dosages = pivot.index.to_list()
    durations = pivot.columns.to_list()
    mat = pivot.values

    fig, ax = plt.subplots(figsize=(10, 4.6))
    im = ax.imshow(mat, aspect="auto", cmap="YlGnBu")

    ax.set_xticks(range(len(durations)))
    ax.set_xticklabels([f"{d} wk" for d in durations], fontsize=10)
    ax.set_yticks(range(len(dosages)))
    ax.set_yticklabels([f"{d} g/day" for d in dosages], fontsize=10)

    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            v = mat[i, j]
            if np.isnan(v):
                ax.text(j, i, "—", ha="center", va="center", fontsize=10, color="#666")
            else:
                ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=10, color="#1a1a1a")

    ax.set_title(f"Creatine subgroup heatmap — {metric_label}\n(dosage × duration, mean)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Duration", fontsize=11)
    ax.set_ylabel("Dosage", fontsize=11)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)

    cbar = plt.colorbar(im, ax=ax, fraction=0.04, pad=0.03)
    cbar.set_label("Mean change", fontsize=10)

    plt.tight_layout()
    plt.savefig(png_dir / "11_dosage_duration_heatmap_bench.png", dpi=150)
    plt.close()
