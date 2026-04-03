import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def main(df, png_dir=None):
    """Generate parallel coordinates plot for creatine participants.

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

    cols = {
        "Bench Δ": "bench_press_change_kg",
        "Squat Δ": "squat_change_kg",
        "Reps Δ": "repetitions_bench_change",
        "Memory Δ": "memory_score_change",
        "RT (% faster)": "reaction_time_pct_faster",
    }

    data = cr[[v for v in cols.values()]].copy()
    data.columns = list(cols.keys())

    norm = (data - data.min()) / (data.max() - data.min())
    overall = norm.mean(axis=1)

    teal_cmap = mcolors.LinearSegmentedColormap.from_list("teal", ["#9FE1CB", "#1D9E75", "#085041"])

    fig, ax = plt.subplots(figsize=(11, 6))

    axes_names = list(cols.keys())
    x_pos = range(len(axes_names))

    for idx, row in norm.iterrows():
        color = teal_cmap(overall[idx])
        ax.plot(x_pos, row.values, color=color, alpha=0.55, linewidth=1.3)

    mean_profile = norm.mean(axis=0).values
    ax.plot(x_pos, mean_profile, color="#111111", linewidth=3.0, alpha=0.85, zorder=5)

    for xi in x_pos:
        ax.axvline(xi, color="#cccccc", linewidth=0.8, zorder=0)
        ax.text(xi, -0.06, axes_names[xi], ha="center", va="top", fontsize=11, transform=ax.get_xaxis_transform())
        raw_min = data.iloc[:, xi].min()
        raw_max = data.iloc[:, xi].max()
        ax.text(xi, 0.01, f"{raw_min:.1f}", ha="center", va="bottom", fontsize=8, color="#888780")
        ax.text(xi, 0.99, f"{raw_max:.1f}", ha="center", va="top", fontsize=8, color="#888780")

    sm = plt.cm.ScalarMappable(cmap=teal_cmap, norm=plt.Normalize(0, 1))
    sm.set_array([])
    cbar = plt.colorbar(sm, ax=ax, fraction=0.025, pad=0.02)
    cbar.set_label("Overall score (normalised)", fontsize=10)

    ax.set_xlim(-0.1, len(axes_names) - 0.9)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("Parallel coordinates — individual creatine participants", fontsize=13, fontweight="bold")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.spines["left"].set_visible(False)

    plt.tight_layout()
    plt.savefig(png_dir / "09_parallel_coords.png", dpi=150)
    plt.close()
