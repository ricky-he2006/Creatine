import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def cohens_d(a: pd.Series, b: pd.Series) -> float:
    """Calculate Cohen's d effect size."""
    a = a.dropna()
    b = b.dropna()
    if len(a) < 2 or len(b) < 2:
        return float("nan")
    pooled_sd = np.sqrt((a.std(ddof=1) ** 2 + b.std(ddof=1) ** 2) / 2)
    if pooled_sd == 0:
        return float("nan")
    return (a.mean() - b.mean()) / pooled_sd


def main(df, png_dir=None):
    """Generate summary statistics table.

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

    rows = [
        ("Bench press Δ (kg)", "bench_press_change_kg"),
        ("Squat Δ (kg)", "squat_change_kg"),
        ("Bench reps Δ", "repetitions_bench_change"),
        ("Memory score Δ", "memory_score_change"),
        ("Reaction time (% faster)", "reaction_time_pct_faster"),
    ]

    table = []
    for label, col in rows:
        table.append(
            [
                label,
                f"{cr[col].mean():.2f}",
                f"{cr[col].std(ddof=1):.2f}",
                f"{pl[col].mean():.2f}",
                f"{pl[col].std(ddof=1):.2f}",
                f"{cohens_d(cr[col], pl[col]):.2f}",
            ]
        )

    cols = ["Metric", "Creatine mean", "Creatine SD", "Placebo mean", "Placebo SD", "Cohen's d"]

    fig, ax = plt.subplots(figsize=(12, 3.2))
    ax.axis("off")
    tbl = ax.table(cellText=table, colLabels=cols, loc="center", cellLoc="left", colLoc="left")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(10)
    tbl.scale(1, 1.5)

    for (r, c), cell in tbl.get_celld().items():
        if r == 0:
            cell.set_text_props(weight="bold", color="#111")
            cell.set_facecolor("#E1F5EE")
        else:
            cell.set_facecolor("#ffffff" if r % 2 == 0 else "#fafafa")
        cell.set_edgecolor("#dddddd")

    plt.title("Summary statistics (Δ = post−pre)", fontsize=14, fontweight="bold", pad=10)
    plt.tight_layout()
    plt.savefig(png_dir / "19_summary_table.png", dpi=150)
    plt.close()
