import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def corr_for(group_df: pd.DataFrame) -> pd.DataFrame:
    """Calculate correlation matrix for a group dataframe."""
    cols = {
        "Bench Δ": "bench_press_change_kg",
        "Squat Δ": "squat_change_kg",
        "Reps Δ": "repetitions_bench_change",
        "Memory Δ": "memory_score_change",
        "RT (% faster)": "reaction_time_pct_faster",
    }
    d = group_df[[v for v in cols.values()]].copy()
    d.columns = list(cols.keys())
    return d.corr()


def main(df, png_dir=None):
    """Generate correlation matrix plots for creatine and placebo groups.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR

    df = df.copy()
    df["reaction_time_pct_faster"] = (
        (df["reaction_time_ms_pre"] - df["reaction_time_ms_post"]) / df["reaction_time_ms_pre"] * 100
    )
    cr = df[df["group"] == "Creatine"].copy()
    pl = df[df["group"] == "Placebo"].copy()

    cr_corr = corr_for(cr)
    pl_corr = corr_for(pl)

    teal_gray = mcolors.LinearSegmentedColormap.from_list(
        "teal_gray", ["#A32D2D", "#F7C1C1", "#ffffff", "#9FE1CB", "#085041"]
    )

    labels = ["Bench Δ", "Squat Δ", "Reps Δ", "Memory Δ", "RT (% faster)"]
    fig, axes = plt.subplots(1, 2, figsize=(14.5, 7.8), sharex=True, sharey=True)

    def draw(ax, corr: pd.DataFrame, title: str):
        im = ax.imshow(corr.values, cmap=teal_gray, vmin=-1, vmax=1, aspect="equal")
        ax.set_title(title, fontsize=13, fontweight="bold", pad=12)
        ax.set_xticks(range(len(labels)))
        ax.set_yticks(range(len(labels)))
        ax.set_xticklabels(labels, fontsize=11, rotation=35, ha="right")
        ax.set_yticklabels(labels, fontsize=11)
        ax.tick_params(length=0)

        for i in range(len(labels)):
            for j in range(len(labels)):
                val = corr.values[i, j]
                text_color = "white" if abs(val) > 0.6 else "#2C2C2A"
                ax.text(
                    j, i, f"{val:.2f}",
                    ha="center", va="center",
                    fontsize=10, fontweight="500", color=text_color
                )

        for spine in ax.spines.values():
            spine.set_visible(False)

        return im

    im = draw(axes[0], cr_corr, "Creatine")
    draw(axes[1], pl_corr, "Placebo")

    cbar = fig.colorbar(im, ax=axes, fraction=0.04, pad=0.03)
    cbar.set_label("Pearson r", fontsize=10)

    plt.suptitle("Correlation matrix — outcome changes (Δ = post−pre)", fontsize=16, fontweight="bold", y=0.98)

    plt.subplots_adjust(left=0.10, right=0.90, top=0.87, bottom=0.14, wspace=0.32)
    plt.savefig(png_dir / "06_correlation_matrix.png", dpi=150)
    plt.close()
