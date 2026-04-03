import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def main(df, png_dir=None):
    """Generate age moderation gap chart.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR

    df = df.copy()
    df["reaction_time_pct_faster"] = (
        (df["reaction_time_ms_pre"] - df["reaction_time_ms_post"]) / df["reaction_time_ms_pre"] * 100
    )

    bins = [18, 26, 36, 46, 51]
    labels_age = ["18–25", "26–35", "36–45", "46–50"]
    df["age_band"] = pd.cut(df["age"], bins=bins, labels=labels_age, right=False)

    metrics = [
        ("Bench Δ (kg)", "bench_press_change_kg"),
        ("Squat Δ (kg)", "squat_change_kg"),
        ("Reps Δ", "repetitions_bench_change"),
        ("Memory Δ", "memory_score_change"),
        ("RT (% faster)", "reaction_time_pct_faster"),
    ]

    gap = {}
    for label, col in metrics:
        band_means = (
            df.groupby(["age_band", "group"], observed=True)[col]
            .mean()
            .unstack("group")
            .reindex(labels_age)
        )
        gap[label] = (band_means["Creatine"] - band_means["Placebo"]).to_numpy()

    x = np.arange(len(labels_age))
    fig, ax = plt.subplots(figsize=(10.5, 6))

    palette = ["#085041", "#1D9E75", "#5DCAA5", "#D4537E", "#378ADD"]
    for (label, _), color in zip(metrics, palette):
        y = gap[label]
        ax.plot(x, y, marker="o", linewidth=2.2, markersize=6, label=label, color=color)

    ax.axhline(0, color="#333", linewidth=1.0, alpha=0.5)
    ax.set_xticks(x)
    ax.set_xticklabels(labels_age, fontsize=11)
    ax.set_xlabel("Age band", fontsize=11)
    ax.set_ylabel("Creatine − Placebo (mean difference)", fontsize=11)
    ax.set_title("Age moderation quick view — treatment gap by age", fontsize=14, fontweight="bold")
    ax.grid(axis="y", alpha=0.2)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, fontsize=10, ncol=2, loc="best")

    plt.tight_layout()
    plt.savefig(png_dir / "22_age_moderation_effect_size.png", dpi=150)
    plt.close()
