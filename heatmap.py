import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def main(df, png_dir=None):
    """Generate participant-level heatmap for all outcomes.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR

    df = df.copy()
    df["reaction_time_pct_faster"] = (
        (df["reaction_time_ms_pre"] - df["reaction_time_ms_post"]) / df["reaction_time_ms_pre"] * 100
    )

    cols = [
        "bench_press_change_kg",
        "squat_change_kg",
        "repetitions_bench_change",
        "memory_score_change",
        "reaction_time_pct_faster",
    ]
    labels = ["Bench Δ (kg)", "Squat Δ (kg)", "Reps Δ", "Memory Δ", "RT (% faster)"]

    data = df[cols].copy()
    norm_data = (data - data.min()) / (data.max() - data.min())

    cr_mask = df["group"] == "Creatine"
    pl_mask = df["group"] == "Placebo"

    cr_norm_df = norm_data[cr_mask].copy()
    pl_norm_df = norm_data[pl_mask].copy()

    cr_order = cr_norm_df.mean(axis=1).sort_values(ascending=False).index
    pl_order = pl_norm_df.mean(axis=1).sort_values(ascending=False).index

    cr_norm = cr_norm_df.loc[cr_order].values
    pl_norm = pl_norm_df.loc[pl_order].values

    teal_cmap = mcolors.LinearSegmentedColormap.from_list("teal_ramp", ["#E1F5EE", "#1D9E75", "#04342C"])
    gray_cmap = mcolors.LinearSegmentedColormap.from_list("gray_ramp", ["#F1EFE8", "#888780", "#2C2C2A"])

    fig, axes = plt.subplots(2, 1, figsize=(10, 12), gridspec_kw={"height_ratios": [50, 50]})

    for ax, matrix, cmap, title, group_df in [
        (axes[0], cr_norm, teal_cmap, "Creatine (n=50)", df.loc[cr_order]),
        (axes[1], pl_norm, gray_cmap, "Placebo (n=50)", df.loc[pl_order]),
    ]:
        im = ax.imshow(matrix, aspect="auto", cmap=cmap, vmin=0, vmax=1)
        ax.set_xticks(range(5))
        ax.set_xticklabels(labels, fontsize=10)
        ax.set_yticks(range(0, 50, 10))
        ax.set_yticklabels([f"P{group_df.iloc[i]['participant_id']:.0f}" for i in range(0, 50, 10)], fontsize=9)
        ax.set_title(title, fontsize=12, fontweight="bold", loc="left")
    plt.colorbar(im, ax=ax, fraction=0.02, pad=0.02, label="Normalised value (per metric)")

    fig.suptitle("Participant-level heatmap — all outcomes", fontsize=14, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig(png_dir / "02_heatmap.png", dpi=150, bbox_inches="tight")
    plt.close()