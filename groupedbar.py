import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def ci95(series: pd.Series) -> float:
    """Calculate 95% confidence interval margin of error."""
    s = series.dropna()
    if len(s) < 2:
        return 0.0
    return 1.96 * (s.std(ddof=1) / np.sqrt(len(s)))


def main(df, png_dir=None):
    """Generate grouped bar chart comparing creatine vs placebo.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR

    df = df.copy()
    df["reaction_time_pct_faster"] = (
        (df["reaction_time_ms_pre"] - df["reaction_time_ms_post"]) / df["reaction_time_ms_pre"] * 100
    )
    cr = df[df["group"] == "Creatine"]
    pl = df[df["group"] == "Placebo"]

    metrics = [
        "Bench Press (kg)",
        "Squat (kg)",
        "Reps (Bench)",
        "Memory Score",
        "Reaction Time (% faster)",
    ]
    metric_cols = [
        "bench_press_change_kg",
        "squat_change_kg",
        "repetitions_bench_change",
        "memory_score_change",
        "reaction_time_pct_faster",
    ]

    cr_avgs = [cr[c].mean() for c in metric_cols]
    pl_avgs = [pl[c].mean() for c in metric_cols]

    cr_err = [ci95(cr[c]) for c in metric_cols]
    pl_err = [ci95(pl[c]) for c in metric_cols]

    x = np.arange(len(metrics))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 6))
    b1 = ax.bar(
        x - width / 2,
        cr_avgs,
        width,
        yerr=cr_err,
        capsize=4,
        label="Creatine",
        color="#1D9E75",
        ecolor="#0F6E56",
        linewidth=0,
    )
    b2 = ax.bar(
        x + width / 2,
        pl_avgs,
        width,
        yerr=pl_err,
        capsize=4,
        label="Placebo",
        color="#888780",
        ecolor="#4E4D48",
        linewidth=0,
    )

    ax.set_xticks(x)
    ax.set_xticklabels(metrics, fontsize=11)
    ax.set_ylabel("Mean Δ (post−pre)", fontsize=11)
    ax.set_title("All outcomes — creatine vs placebo", fontsize=13, fontweight="bold")
    ax.legend(fontsize=11)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.yaxis.grid(True, alpha=0.3)
    ax.set_axisbelow(True)

    for bar in list(b1) + list(b2):
        h = bar.get_height()
        ax.annotate(
            f"{h:.2f}",
            xy=(bar.get_x() + bar.get_width() / 2, h),
            xytext=(0, 3),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    plt.tight_layout()
    plt.savefig(png_dir / "01_grouped_bar.png", dpi=150)
    plt.close()