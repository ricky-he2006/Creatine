import os
import math
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))


def ols_interaction(y: np.ndarray, age: np.ndarray, group: np.ndarray):
    """Fit OLS model: y ~ b0 + b1*age + b2*group + b3*(age*group)."""
    X = np.column_stack([np.ones_like(age), age, group, age * group])
    beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    n, p = X.shape
    dof = max(n - p, 1)
    sigma2 = float((resid @ resid) / dof)
    xtx_inv = np.linalg.inv(X.T @ X)
    cov = sigma2 * xtx_inv
    se = np.sqrt(np.diag(cov))
    return beta, se


def main(df, png_dir=None):
    """Generate age × group interaction forest plot.

    Args:
        df: DataFrame with data
        png_dir: Optional override for PNG directory
    """
    png_dir = png_dir or PNG_DIR

    df = df.copy()
    df["reaction_time_pct_faster"] = (
        (df["reaction_time_ms_pre"] - df["reaction_time_ms_post"]) / df["reaction_time_ms_pre"] * 100
    )
    df["group_bin"] = (df["group"] == "Creatine").astype(float)

    metrics = [
        ("Bench Δ (kg)", "bench_press_change_kg"),
        ("Squat Δ (kg)", "squat_change_kg"),
        ("Reps Δ", "repetitions_bench_change"),
        ("Memory Δ", "memory_score_change"),
        ("RT (% faster)", "reaction_time_pct_faster"),
    ]

    rows = []
    age = df["age"].to_numpy(dtype=float)
    group = df["group_bin"].to_numpy(dtype=float)
    for label, col in metrics:
        y = df[col].to_numpy(dtype=float)
        beta, se = ols_interaction(y, age, group)
        b3 = float(beta[3])
        se3 = float(se[3])
        lo = b3 - 1.96 * se3
        hi = b3 + 1.96 * se3
        z = b3 / se3 if se3 > 0 else np.nan
        p = 2 * (1 - 0.5 * (1 + math.erf(abs(z) / math.sqrt(2)))) if np.isfinite(z) else np.nan
        rows.append((label, b3, lo, hi, p))

    plot_df = pd.DataFrame(rows, columns=["metric", "coef", "lo", "hi", "p"])
    plot_df = plot_df.iloc[::-1].reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(10, 5.8))
    ypos = np.arange(len(plot_df))

    ax.axvline(0, color="#333", linewidth=1.0, alpha=0.55)
    for i, r in plot_df.iterrows():
        color = "#1D9E75" if (r["lo"] > 0 or r["hi"] < 0) else "#888780"
        ax.plot([r["lo"], r["hi"]], [i, i], color=color, linewidth=2.5)
        ax.scatter(r["coef"], i, s=55, color=color, zorder=3)
        p_txt = f"p={r['p']:.3f}" if np.isfinite(r["p"]) else "p=NA"
        ax.text(r["hi"] + 0.01 * (plot_df["hi"].max() - plot_df["lo"].min() + 1e-9), i, p_txt, va="center", fontsize=9, color="#444")

    ax.set_yticks(ypos)
    ax.set_yticklabels(plot_df["metric"], fontsize=11)
    ax.set_xlabel("Age×Group interaction coefficient (95% CI)", fontsize=11)
    ax.set_title("Age moderation test — interaction model per metric", fontsize=14, fontweight="bold")
    ax.grid(axis="x", alpha=0.2)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig(png_dir / "23_age_group_interaction_forest.png", dpi=150)
    plt.close()
