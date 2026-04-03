import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def main(df, png_dir=None):
    """Generate dosage breakdown chart.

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

    dosages = sorted(cr["dosage_g_per_day"].unique())
    x = np.arange(len(metrics))
    width = min(0.22, 0.8 / max(1, len(dosages)))

    palette = ["#9FE1CB", "#5DCAA5", "#1D9E75", "#0F6E56", "#085041"]
    colors = [palette[min(i, len(palette) - 1)] for i in range(len(dosages))]

    fig, ax = plt.subplots(figsize=(12, 6))
    for i, (dose, color) in enumerate(zip(dosages, colors)):
        g = cr[cr["dosage_g_per_day"] == dose]
        vals = [g[col].mean() for _, col in metrics]
        offset = (i - (len(dosages) - 1) / 2) * width
        ax.bar(x + offset, vals, width, label=f"{dose} g/day", color=color)

    ax.set_xticks(x)
    ax.set_xticklabels([m[0] for m in metrics], fontsize=11)
    ax.set_ylabel("Mean Δ (post−pre)", fontsize=11)
    ax.set_title("Dosage breakdown — creatine group", fontsize=13, fontweight="bold")
    ax.legend(title="Dosage", fontsize=10, title_fontsize=10, ncol=min(5, len(dosages)))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.savefig(png_dir / "03_dosage_breakdown.png", dpi=150)
    plt.close()

