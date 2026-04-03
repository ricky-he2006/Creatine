import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def iqr_outlier_mask(values: np.ndarray) -> np.ndarray:
    """Return mask of outliers using IQR method."""
    if len(values) < 4:
        return np.zeros(len(values), dtype=bool)
    q1, q3 = np.percentile(values, [25, 75])
    iqr = q3 - q1
    lo = q1 - 1.5 * iqr
    hi = q3 + 1.5 * iqr
    return (values < lo) | (values > hi)


def main(df, png_dir=None):
    """Generate non-responder analysis plots.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR

    df = df.copy()

    threshold = 5.0
    df["non_responder"] = df["bench_press_change_kg"] < threshold

    summary = df.groupby("group")["non_responder"].mean() * 100

    fig, axes = plt.subplots(1, 3, figsize=(15.5, 5), gridspec_kw={"width_ratios": [1, 1.1, 1.3]})

    ax = axes[0]
    groups = ["Creatine", "Placebo"]
    vals = [summary.get(g, 0.0) for g in groups]
    colors = ["#1D9E75", "#888780"]
    bars = ax.bar(groups, vals, color=colors, width=0.6)
    ax.set_ylim(0, 100)
    ax.set_ylabel("% non-responders", fontsize=11)
    ax.set_title(f"Non-responders (bench Δ < {threshold:g} kg)", fontsize=12, fontweight="bold")
    ax.grid(axis="y", alpha=0.2)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 2, f"{v:.0f}%", ha="center", fontsize=11, fontweight="bold")

    ax = axes[1]
    nr = df[df["non_responder"]].copy()
    cr_nr = nr[nr["group"] == "Creatine"]["bench_press_change_kg"].to_numpy()
    pl_nr = nr[nr["group"] == "Placebo"]["bench_press_change_kg"].to_numpy()

    bp = ax.boxplot(
        [cr_nr, pl_nr],
        tick_labels=["Creatine", "Placebo"],
        patch_artist=True,
        showfliers=True,
        medianprops=dict(color="#111111", linewidth=2),
        boxprops=dict(edgecolor="#333"),
        whiskerprops=dict(color="#333"),
        capprops=dict(color="#333"),
        flierprops=dict(marker="o", markersize=5, markerfacecolor="white", markeredgecolor="#AA2222", alpha=0.9),
    )
    bp["boxes"][0].set_facecolor("#1D9E75")
    bp["boxes"][1].set_facecolor("#888780")
    bp["boxes"][0].set_alpha(0.28)
    bp["boxes"][1].set_alpha(0.28)
    ax.set_title("Non-responder change distribution", fontsize=12, fontweight="bold")
    ax.set_ylabel("Bench Δ (kg)", fontsize=11)
    ax.grid(axis="y", alpha=0.2)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    for i, vals_i in enumerate([cr_nr, pl_nr], start=1):
        if len(vals_i):
            ax.text(i, vals_i.mean() + 0.08, f"mean {vals_i.mean():.2f}", ha="center", fontsize=9, color="#333")

    ax = axes[2]
    ax.axhline(threshold, color="#D85A30", linewidth=1.2, linestyle="--", alpha=0.75, label=f"Threshold ({threshold:g} kg)")

    for i, (group, color) in enumerate([("Creatine", "#1D9E75"), ("Placebo", "#888780")], start=1):
        g = nr[nr["group"] == group].copy()
        vals_g = g["bench_press_change_kg"].to_numpy()
        xs = i + (np.random.RandomState(i).rand(len(vals_g)) - 0.5) * 0.16
        out_mask = iqr_outlier_mask(vals_g)
        ax.scatter(xs[~out_mask], vals_g[~out_mask], color=color, s=36, alpha=0.7)
        ax.scatter(xs[out_mask], vals_g[out_mask], facecolor="white", edgecolor="#AA2222", s=52, linewidth=1.4, zorder=4)
        if len(vals_g):
            ax.text(i, vals_g.min() - 0.12, f"n={len(vals_g)}", ha="center", fontsize=9, color="#444")

    ax.set_xlim(0.5, 2.5)
    ax.set_xticks([1, 2])
    ax.set_xticklabels(["Creatine", "Placebo"], fontsize=10)
    ax.set_title("Non-responders with outliers highlighted", fontsize=12, fontweight="bold")
    ax.set_ylabel("Bench Δ (kg)", fontsize=11)
    ax.grid(axis="y", alpha=0.2)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, fontsize=9, loc="upper right")

    plt.suptitle("Non-responder analysis", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig(png_dir / "18_nonresponders.png", dpi=150)
    plt.close()
