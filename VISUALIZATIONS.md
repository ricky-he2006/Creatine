# Every graph and what it tells you

This guide walks through each figure the pipeline builds from `creatine.csv` (100 participants: 50 creatine, 50 placebo). Regenerate all PNGs anytime with `python3 generate_pngs.py`; files land in `static/pngs/`.

---

**01 — Grouped bar chart (`groupedbar.py`)**

![01 grouped bar](static/pngs/01_grouped_bar.png)

This is the headline chart for the study: mean change scores for creatine versus placebo, side by side, across all five outcomes. Error bars are 95% confidence intervals, so you can see at a glance whether the groups look genuinely different or whether overlap makes the comparison ambiguous. Creatine leads on every metric here—that is the one-sentence story the rest of the project unpacks. Annotations on the bars spare you from squinting at the y-axis. Start here before diving into subgroups or fancier plots.

---

**02 — Participant heatmap (`heatmap.py`)**

![02 heatmap](static/pngs/02_heatmap.png)

Every row is a participant; columns are outcome changes, colour-coded so you can scan heterogeneity in one view. You see immediately that creatine responses are not uniform—some people jump, some barely move, and a few even go backwards. You can also eyeball whether someone who gained a lot on bench tended to gain on memory too (correlated responder profiles). Placebo rows usually read cooler and flatter than creatine rows. Think of it as a bird’s-eye map of individual variation underneath the group means.

---

**03 — Dosage breakdown (`dosagebreakdown.py`)**

![03 dosage breakdown](static/pngs/03_dosage_breakdown.png)

Only the creatine arm, split by 3, 4, or 5 g/day. The question is dose–response: does more creatine keep helping, plateau, or occasionally look worse on some metrics? Nuance that a single grouped bar would hide shows up here. The ML protocol tool leans on patterns like these when it suggests a dose. Use this chart when asking whether pushing to the highest dose is actually worth it for your story or recommendation.

---

**04 — Duration breakdown (`durationbreakdown.py`)**

![04 duration breakdown](static/pngs/04_duration_breakdown.png)

Same logic as the dosage chart, but sliced by supplementation length (8–12 weeks). You learn whether gains keep compounding over time or whether most benefit arrives early and then levels off. A steady climb across weeks argues for longer protocols; a flat line after week nine or ten suggests diminishing returns. This is the other axis the optimizer uses when it picks a duration.

---

**05 — Cohen’s d effect sizes (`Cohen.py`)**

![05 Cohen d](static/pngs/05_cohens_d.png)

Standardized effect sizes strip away raw units so you can compare “how big” each outcome shift is on a common scale. Values around 0.2, 0.5, and 0.8 are the usual small / medium / large landmarks; this study’s physical metrics tend to land in large territory, with cognitive outcomes strong as well. Use this figure when you need a compact, defensible summary for methods sections or slides, not just a pretty bar chart.

---

**06 — Correlation matrix (`correlationmatrix.py`)**

![06 correlation matrix](static/pngs/06_correlation_matrix.png)

Pairwise correlations among changes (and related structures, depending on how the script splits panels). It answers whether gains cluster—e.g. do bench and squat improvements travel together within the creatine group? It also highlights where the placebo group looks noisier or less structured. Helpful whenever you want to argue about correlated responders without fitting a full multivariate model in the README.

---

**07 — Cumulative distribution (CDF) (`cdf.py`)**

![07 CDF](static/pngs/07_cdf.png)

CDFs show what fraction of participants sit at or below each level of improvement. Shifted creatine curves to the “better” side mean more people clear any given gain threshold than in placebo. Good for questions like “what share of each group beat X kg on bench?” and for communicating inequality of outcomes beyond the mean.

---

**08 — Age group breakdown (`agebreakdown.py`)**

![08 age breakdown](static/pngs/08_age_breakdown.png)

Effects broken into age bands (e.g. 18–25 through 46–50). You see whether younger participants drive the average or whether older adults still move meaningfully. Pair this with the age moderation and forest plots later when you want both an intuitive bar view and a more formal read on age.

---

**09 — Parallel coordinates (`parallelcoords.py`)**

![09 parallel coordinates](static/pngs/09_parallel_coords.png)

Each polyline is one person’s profile across normalized dimensions, so you can trace multi-outcome patterns. Creatine participants often occupy a different “shape” in the bundle than placebo. It is busy by design—best for exploring structure, not for reading exact numbers.

---

**10 — Slope graphs (pre/post) (`slopegraphs.py`)**

![10 slope graphs](static/pngs/10_slope_graphs.png)

Lines connect pre to post for each participant on each outcome. Upward slopes are gains; flat or downward lines flag stagnation or backsliding. You get an immediate sense of consistency: creatine lines typically tilt up as a set, while placebo is messier. Ideal for showing individual trajectories without collapsing everything into means.

---

**11 — Dosage × duration heatmap (bench) (`dosage_duration_heatmap.py`)**

![11 dosage duration heatmap](static/pngs/11_dosage_duration_heatmap_bench.png)

A grid of bench-focused outcomes across dose and study length. Darker cells usually mean larger improvements. You can read interaction at a glance—e.g. whether long duration only pays off at higher doses. Central to the story “which corner of the design space looks best on bench.”

---

**12 — Cognitive vs physical (`cognitive_vs_physical.py`)**

![12 cognitive vs physical](static/pngs/12_cognitive_vs_physical.png)

Relates a physical composite to a cognitive one (or similar pairing in the script’s construction). Weak or moderate correlation means people are not trading off brain gains for strength gains in a simple way. Use it to push back on the idea that creatine is “only” a gym supplement.

---

**13 — Reaction time pre/post (`prepost.py`)**

![13 reaction time prepost](static/pngs/13_reaction_time_prepost.png)

Paired pre→post view for the creatine group only: jittered lines per person plus a distribution panel. Faster reaction time after intervention shows up as movement in the expected direction (with reaction time, “better” is lower ms or the derived % faster used elsewhere). Best for convincing a sceptic that cognitive timing shifted, not just memory scores.

---

**14 — Bench press pre/post (`prepost.py`)**

![14 bench prepost](static/pngs/14_bench_prepost.png)

Same layout as 13 for 1RM bench. You see how many lines slope up, how tight the post distribution is, and how means separate from pre. The workhorse figure for “did strength actually move?”

---

**15 — Squat pre/post (`prepost.py`)**

![15 squat prepost](static/pngs/15_squat_prepost.png)

Lower-body analogue to the bench panel. Often one of the largest raw deltas in the dataset, so the visual separation between pre and post is usually dramatic. Good for talks where you want one unmistakable strength outcome.

---

**16 — Bench repetitions pre/post (`prepost.py`)**

![16 reps prepost](static/pngs/16_reps_prepost.png)

Endurance-style change (reps to failure or protocol equivalent). Complements 1RM charts: someone might gain reps without a huge 1RM bump. Shows creatine is not only about single-effort strength.

---

**17 — Memory score pre/post (`prepost.py`)**

![17 memory prepost](static/pngs/17_memory_prepost.png)

Cognitive counterpart to the strength panels—paired shifts on the memory task. Pairs naturally with chart 12 and the grouped bar cognitive metrics. Use it when the audience cares about “lab test” learning/memory, not just reaction time.

---

**18 — Non-responder analysis (`nonresponders.py`)**

![18 nonresponders](static/pngs/18_nonresponders.png)

Defines or highlights participants who barely responded on a key physical metric (e.g. small bench gain) and explores how they sit relative to the rest. Every trial has tail risk; this chart makes that honest. It also frames expectations: most creatine users gain, but not everyone is a headline responder.

---

**19 — Summary statistics table (`summary_table.py`)**

![19 summary table](static/pngs/19_summary_table.png)

A rendered table of means, spreads, and related summaries across groups and metrics. Less flashy than plots but perfect for appendix slides or reproducing numbers in text. When someone asks “what was the exact mean again?” this is the screenshot to send.

---

**20 — Gender outcomes (`gender_outcomes.py`)**

![20 gender outcomes](static/pngs/20_gender_outcomes.png)

Splits results by gender so you can see whether men and women both move in the same direction and whether magnitudes diverge. Large baseline differences can make raw gaps look different from standardized effects, so read this next to Cohen’s d views. If intervals or patterns diverge meaningfully, note balance and subgroup size before over-interpreting.

---

**21 — Radar chart (`creatine_radar.py`)**

![21 radar](static/pngs/21_radar.png)

Creatine and placebo means on a pentagon-style layout—one spoke per outcome. The creatine polygon wrapping outside placebo is the entire study in one glance. You lose numeric precision compared with bars, but you gain poster-ready impact. Best for decks, social graphics, or anyone who will only look at one figure.

---

**22 — Age moderation (effect sizes) (`age_moderation_gap.py`)**

![22 age moderation](static/pngs/22_age_moderation_effect_size.png)

Cohen’s d (or related effect summaries) within age bands, outcome by outcome. You see whether effects swell, shrink, or hold steady as age increases—e.g. cognitive effects that look larger when baseline brain creatine might be lower, or physical effects that tilt younger. More formal than the simple age bar chart and closer to how moderation is reasoned about for the ML age input.

---

**23 — Age × group interaction forest (`age_group_interaction.py`)**

![23 age interaction forest](static/pngs/23_age_group_interaction_forest.png)

Forest-style estimates with uncertainty for subgroup effects. Wide intervals mean the data are thin there; overlapping intervals across ages suggest limited moderation; clear separation supports a stronger age story. This is the most “meta-analysis shaped” figure in the bundle—the one to cite when someone asks whether age sensitivity in the optimizer is statistically flimsy or supported.

---

## Regenerating figures

```bash
python3 generate_pngs.py
```

Modules are listed in `generate_pngs.py` in run order; `prepost.py` emits figures **13–17** in one pass.
