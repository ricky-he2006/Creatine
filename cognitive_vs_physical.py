import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def main(df, png_dir=None):
    """Generate cognitive vs physical gains scatter plot.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR

    df = df.copy()
    df["reaction_time_pct_faster"] = (
        (df["reaction_time_ms_pre"] - df["reaction_time_ms_post"]) / df["reaction_time_ms_pre"] * 100
    )

    phys_cols = ["bench_press_change_kg", "squat_change_kg"]
    cog_cols = ["memory_score_change", "reaction_time_pct_faster"]

    cols = phys_cols + cog_cols
    norm = (df[cols] - df[cols].min()) / (df[cols].max() - df[cols].min())

    df["physical_gain"] = norm[phys_cols].mean(axis=1)
    df["cognitive_gain"] = norm[cog_cols].mean(axis=1)

    bins = [18, 26, 36, 46, 51]
    labels_age = ["18–25", "26–35", "36–45", "46–50"]
    df["age_band"] = pd.cut(df["age"], bins=bins, labels=labels_age, right=False)

    markers = {"18–25": "o", "26–35": "s", "36–45": "^", "46–50": "D"}
    colors = {"Creatine": "#1D9E75", "Placebo": "#888780"}

    fig, ax = plt.subplots(figsize=(8.5, 6))

    for (group, band), g in df.groupby(["group", "age_band"], observed=True):
        ax.scatter(
            g["physical_gain"],
            g["cognitive_gain"],
            s=55,
            alpha=0.75,
            marker=markers.get(str(band), "o"),
            color=colors.get(group, "#444"),
            edgecolor="white",
            linewidth=0.7,
            label=f"{group} · {band}",
        )

    for group, g in df.groupby("group"):
        x = g["physical_gain"].to_numpy()
        y = g["cognitive_gain"].to_numpy()
        if len(x) >= 2:
            m, b = np.polyfit(x, y, 1)
            xs = np.linspace(x.min(), x.max(), 100)
            ax.plot(xs, m * xs + b, color=colors.get(group, "#444"), linewidth=2.0, alpha=0.9)

    ax.set_title("Cognitive vs physical gains (participant-level)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Average physical gain (normed bench+squat)", fontsize=11)
    ax.set_ylabel("Average cognitive gain (normed memory+RT)", fontsize=11)
    ax.grid(alpha=0.18)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    handles, labels = ax.get_legend_handles_labels()
    seen = set()
    dedup = []
    for h, l in zip(handles, labels):
        if l not in seen:
            seen.add(l)
            dedup.append((h, l))
    if dedup:
        ax.legend(
            [h for h, _ in dedup],
            [l for _, l in dedup],
            fontsize=8.5,
            frameon=False,
            loc="center left",
            bbox_to_anchor=(1.02, 0.5),
        )

    plt.tight_layout()
    plt.savefig(png_dir / "12_cognitive_vs_physical.png", dpi=150)
    plt.close()
