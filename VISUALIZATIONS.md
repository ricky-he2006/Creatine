# Here's every graph and what it tells you

---

**01 — Grouped Bar Chart (groupedbar.py)**  

![01 chart](static/pngs/01_grouped_bar.png)
This chart shows the core comparison: creatine averaged **+7.13 kg bench, +10.68 kg squat, +2.88 reps, +7.74 memory points, and -15.42 ms reaction time**, while placebo averaged **+1.27 kg, +1.64 kg, +0.48 reps, +0.88 points, and -2.58 ms**. Squat and memory gaps are especially large, and every outcome favors creatine.

---

**02 — Heatmap (heatmap.py)**  

![02 chart](static/pngs/02_heatmap.png)
Rows are participants and columns are the five outcomes. Creatine rows are warmer overall, reflecting stronger gains across the board; placebo rows stay cooler and flatter. The within-creatine color spread highlights responder variability while still preserving a strong group-level separation.

---

**03 — Dosage Breakdown (dosagebreakdown.py)**  

![03 chart](static/pngs/03_dosage_breakdown.png)
Dose groups are very close: bench is ~7.40 (3g), ~7.54 (4g), ~7.13 (5g). Squat and memory are similarly flat by dose. The practical read is that benefits plateau early, so higher doses are not clearly superior in this dataset.

---

**04 — Duration Breakdown (durationbreakdown.py)**  

![04 chart](static/pngs/04_duration_breakdown.png)
By duration, bench gains are fairly flat from 8 to 12 weeks (~6.75 to ~7.55 kg range). Squat shows a similar pattern. This suggests most benefit appears by week 8-9, with limited additional accumulation afterward.

---

**05 — Cohen's d Effect Sizes (Cohen.py)**  

![05 chart](static/pngs/05_cohens_d.png)
Effect sizes are large across all outcomes, not borderline. Bench and squat are especially strong due to big between-group mean gaps. Memory and reaction time are also substantial relative to placebo variance.

---

**06 — Correlation Matrix (correlationmatrix.py)**  

![06 chart](static/pngs/06_correlation_matrix.png)
This chart tests whether responders co-respond across domains. In creatine, physical outcomes tend to move together more clearly; placebo patterns are weaker and noisier. It is useful for spotting shared responder structure and potential multicollinearity.

---

**07 — CDF (cdf.py)**  

![07 chart](static/pngs/07_cdf.png)
CDFs show distribution-level separation, not just mean differences. The creatine curves are shifted toward better outcomes across metrics, indicating broad group-wide improvement rather than a handful of outliers driving averages.

---

**08 — Age Breakdown (agebreakdown.py)**  

![08 chart](static/pngs/08_age_breakdown.png)
Age-banded means show whether response magnitude changes across 18-25, 26-35, 36-45, and 46-50. Physical and cognitive gains remain positive across bands, supporting age as a useful but not deterministic moderator.

---

**09 — Parallel Coordinates (parallelcoords.py)**  

![09 chart](static/pngs/09_parallel_coords.png)
Each participant line runs through all five outcomes. Creatine lines cluster higher on most axes, while placebo lines sit lower and tighter. This is good for seeing multi-outcome responder patterns and trade-offs at individual level.

---

**10 — Slope Graphs (slopegraphs.py)**  

![10 chart](static/pngs/10_slope_graphs.png)
Pre-to-post lines show direction and magnitude per participant. In creatine, slopes are consistently favorable (up for strength/memory and down for reaction time). This makes individual-level consistency immediately visible.

---

**11 — Dosage x Duration Heatmap (dosage_duration_heatmap.py)**  

![11 chart](static/pngs/11_dosage_duration_heatmap_bench.png)
This maps the protocol surface directly. Relative color uniformity supports the idea that no single corner dominates strongly, which matches the flat dose and duration findings and explains why optimizer recommendations often land in middle ranges.

---

**12 — Cognitive vs Physical (cognitive_vs_physical.py)**  

![12 chart](static/pngs/12_cognitive_vs_physical.png)
Points compare combined physical versus cognitive gains per participant. Creatine points occupy stronger regions on both dimensions. Within-group spread suggests partial independence: strong physical responders are not always the top cognitive responders.

---

**13 — Reaction Time Pre/Post (reaction_time_prepost.py)**  

![13 chart](static/pngs/13_reaction_time_prepost.png)
Creatine reaction time improves by about **-15.42 ms** on average versus **-2.58 ms** in placebo. Paired and distribution views show a broad left-shift (faster) in creatine beyond likely practice effect.

---

**14 — Bench Press Pre/Post (bench_prepost.py)**  

![14 chart](static/pngs/14_bench_prepost.png)
Bench rises from roughly low-80s to high-80s mean in creatine (about **+7.1 kg**). The post distribution shifts right and broadens slightly, indicating clear gain with some responder variability.

---

**15 — Squat Pre/Post (squat_prepost.py)**  

![15 chart](static/pngs/15_squat_prepost.png)
Squat shows one of the largest shifts (about **+10.7 kg** mean). Paired lines and distribution movement are strongly favorable and visually one of the clearest strength signals in the project.

---

**16 — Reps Pre/Post (reps_prepost.py)**  

![16 chart](static/pngs/16_reps_prepost.png)
Bench reps rise by about **+2.88** in creatine versus **+0.48** placebo. This supports meaningful endurance/work-capacity improvement, not only 1RM strength effects.

---

**17 — Memory Score Pre/Post (memory_prepost.py)**  

![17 chart](static/pngs/17_memory_prepost.png)
Memory rises by about **+7.74** in creatine versus **+0.88** in placebo. Distribution shift is clean and strongly separated, making this one of the most striking cognitive visuals.

---

**18 — Non-Responders (nonresponders.py)**  

![18 chart](static/pngs/18_nonresponders.png)
This chart profiles lower-tail responders rather than only mean effects. In this dataset, true negative responders are rare in creatine, so "non-response" is mostly relative underperformance versus the group median.

---

**19 — Summary Table (summary_table.py)**  

![19 chart](static/pngs/19_summary_table.png)
This is the exact-numbers reference for means, variability, and effect sizes across outcomes. Use this when precision is needed rather than visual impression.

---

**20 — Gender Outcomes (gender_outcomes.py)**  

![20 chart](static/pngs/20_gender_outcomes.png)
Male participants show larger absolute physical gains on average, while cognitive gains are more similar across genders. This supports using gender as a practical predictor mainly for physical magnitude.

---

**21 — Radar Chart (creatine_radar.py)**  

![21 chart](static/pngs/21_radar.png)
The creatine polygon exceeds placebo on every spoke, giving a one-glance summary of multi-domain advantage. It is high-impact for communication, even if less precise than tabular plots.

---

**22 — Age Moderation Effect Size (age_moderation_gap.py)**  

![22 chart](static/pngs/22_age_moderation_effect_size.png)
Age-banded effect sizes test moderation more rigorously than raw means. Effects remain favorable across ages, but interval width and subgroup size still matter for certainty.

---

**23 — Age Group Interaction Forest Plot (age_group_interaction.py)**  

![23 chart](static/pngs/23_age_group_interaction_forest.png)
Forest intervals show estimate precision by age subgroup and outcome. Overlap patterns indicate where moderation is likely weak versus potentially meaningful, making this the most formal inferential chart in the set.
