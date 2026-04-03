import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def main(df, png_dir=None):
    """Generate age group breakdown chart.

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

    bins = [18, 26, 36, 46, 51]
    labels_age = ["18–25", "26–35", "36–45", "46–50"]
    cr["age_band"] = pd.cut(cr["age"], bins=bins, labels=labels_age, right=False)

    metrics = {
        "Bench Δ": "bench_press_change_kg",
        "Squat Δ": "squat_change_kg",
        "Reps Δ": "repetitions_bench_change",
        "Memory Δ": "memory_score_change",
        "RT (% faster)": "reaction_time_pct_faster",
    }

    grouped = cr.groupby("age_band", observed=True)[[v for v in metrics.values()]].mean()
    grouped.columns = list(metrics.keys())

    x = np.arange(len(metrics))
    width = 0.2
    colors = ["#9FE1CB", "#5DCAA5", "#1D9E75", "#085041"]

    fig, ax = plt.subplots(figsize=(11, 6))
    for i, (band, color) in enumerate(zip(labels_age, colors)):
        offset = (i - 1.5) * width
        vals = grouped.loc[band].values
        bars = ax.bar(x + offset, vals, width, label=band, color=color)

    ax.set_xticks(x)
    ax.set_xticklabels(list(metrics.keys()), fontsize=11)
    ax.set_ylabel("Mean Δ (post−pre)", fontsize=11)
    ax.set_title("Age-group breakdown across all outcomes — creatine only", fontsize=13, fontweight="bold")
    ax.legend(title="Age band", fontsize=10, title_fontsize=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.axhline(0, color="#2C2C2A", linewidth=1.0, alpha=0.35, zorder=0)
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.savefig(png_dir / "08_age_breakdown.png", dpi=150)
    plt.close()