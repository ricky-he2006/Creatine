import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# PNG_DIR is set by generate_pngs.py when importing this module
if not "PNG_DIR" in globals():
    PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))

df = pd.read_csv("creatine.csv")
df["reaction_time_pct_faster"] = (
    (df["reaction_time_ms_pre"] - df["reaction_time_ms_post"]) / df["reaction_time_ms_pre"] * 100
)

cr = df[df["group"] == "Creatine"].copy()
pl = df[df["group"] == "Placebo"].copy()

metrics = [
    ("Bench press Δ (kg)", "bench_press_change_kg", 0.5),
    ("Squat Δ (kg)", "squat_change_kg", 0.5),
    ("Bench reps Δ", "repetitions_bench_change", 0.5),
    ("Memory score Δ", "memory_score_change", 0.5),
    ("Reaction time (% faster)", "reaction_time_pct_faster", 0.2),
]

def survival(data, x_vals):
    return [100 * (data >= x).sum() / len(data) for x in x_vals]

fig, axes = plt.subplots(2, 3, figsize=(16.5, 9.5))
axes = axes.flatten()

for i, (label, col, pad) in enumerate(metrics):
    ax = axes[i]
    cr_vals = cr[col].dropna().to_numpy()
    pl_vals = pl[col].dropna().to_numpy()

    lo = float(min(cr_vals.min(), pl_vals.min()) - pad)
    hi = float(max(cr_vals.max(), pl_vals.max()) + pad)
    xs = np.linspace(lo, hi, 300)

    ax.fill_between(xs, survival(cr_vals, xs), alpha=0.10, color="#1D9E75")
    ax.fill_between(xs, survival(pl_vals, xs), alpha=0.08, color="#888780")
    ax.plot(xs, survival(cr_vals, xs), color="#1D9E75", linewidth=2.0, label="Creatine")
    ax.plot(xs, survival(pl_vals, xs), color="#888780", linewidth=2.0, label="Placebo")

    ax.set_title(label, fontsize=12, fontweight="bold", pad=8)
    ax.set_xlabel("Threshold X", fontsize=11)
    ax.set_ylabel("% with value ≥ X", fontsize=11)
    ax.set_ylim(0, 105)
    ax.grid(alpha=0.2)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%"))

# Hide the unused 6th panel.
axes[-1].axis("off")

handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, loc="upper center", ncol=2, frameon=False, fontsize=12, bbox_to_anchor=(0.5, 0.995))

plt.suptitle("Cumulative distributions (survival curves) — all outcomes", fontsize=16, fontweight="bold", y=0.98)

plt.subplots_adjust(left=0.07, right=0.98, top=0.90, bottom=0.08, wspace=0.25, hspace=0.34)
plt.savefig(PNG_DIR / "07_cdf.png", dpi=150)
plt.show()