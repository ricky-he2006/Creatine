import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# PNG_DIR is set by generate_pngs.py when importing this module
if not "PNG_DIR" in globals():
    PNG_DIR = Path(os.environ.get("PNG_DIR", Path(__file__).parent / "static" / "pngs"))

df = pd.read_csv("creatine.csv")
cr = df[df["group"] == "Creatine"].copy()

pre = cr["reaction_time_ms_pre"].to_numpy()
post = cr["reaction_time_ms_post"].to_numpy()

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Paired dot plot.
ax = axes[0]
x0 = np.zeros_like(pre, dtype=float) + (np.random.RandomState(0).rand(len(pre)) - 0.5) * 0.05
x1 = np.ones_like(post, dtype=float) + (np.random.RandomState(1).rand(len(post)) - 0.5) * 0.05
for xp, xq, a, b in zip(x0, x1, pre, post):
    ax.plot([xp, xq], [a, b], color="#1D9E75", alpha=0.25, linewidth=1.2)
ax.scatter(x0, pre, color="#888780", alpha=0.75, s=40, label="Pre", zorder=3)
ax.scatter(x1, post, color="#1D9E75", alpha=0.75, s=40, label="Post", zorder=3)
ax.scatter([0, 1], [pre.mean(), post.mean()], color="#111111", s=65, zorder=4)
ax.plot([0, 1], [pre.mean(), post.mean()], color="#111111", linewidth=2.8, alpha=0.9, zorder=4)
ax.set_xticks([0, 1])
ax.set_xticklabels(["Pre", "Post"], fontsize=11)
ax.set_ylabel("Reaction time (ms)", fontsize=11)
ax.set_title("Creatine group — paired pre vs post", fontsize=12, fontweight="bold")
ax.grid(axis="y", alpha=0.18)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(frameon=False, fontsize=10)

# Distribution: violin + box.
ax = axes[1]
parts = ax.violinplot([pre, post], positions=[0, 1], showmeans=False, showextrema=False, widths=0.7)
for i, pc in enumerate(parts["bodies"]):
    pc.set_facecolor(["#888780", "#1D9E75"][i])
    pc.set_alpha(0.25)
ax.boxplot([pre, post], positions=[0, 1], widths=0.28, patch_artist=True, showfliers=False,
           boxprops=dict(facecolor="#ffffff", edgecolor="#333"),
           medianprops=dict(color="#111111", linewidth=2),
           whiskerprops=dict(color="#333"),
           capprops=dict(color="#333"))
ax.set_xticks([0, 1])
ax.set_xticklabels(["Pre", "Post"], fontsize=11)
ax.set_ylabel("Reaction time (ms)", fontsize=11)
ax.set_title("Creatine group — distribution shift", fontsize=12, fontweight="bold")
ax.grid(axis="y", alpha=0.18)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.suptitle("Reaction time change (raw ms) — creatine group", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig(PNG_DIR / "13_reaction_time_prepost.png", dpi=150)
plt.show()

