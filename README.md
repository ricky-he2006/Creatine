# Creatine Supplementation Study - Interactive Dashboard

An interactive Flask dashboard for analyzing creatine supplementation effects on physical performance and cognitive outcomes, featuring ML-powered protocol recommendations.

## Quick Start

```bash
# Install dependencies
pip install -r requirements_flask.txt

# Run the dashboard
python3 app.py

# Visit http://localhost:5000
```

## Features

### Dashboard Home (`/`)
- Summary statistics with effect sizes (Cohen's d)
- Key findings overview
- Gallery of generated visualizations
- Quick statistics cards

### Interactive Visualizations (`/visualizations`)
- Filter by group (Creatine/Placebo/Both)
- Filter by gender (Male/Female/Both)
- Filter by age band (18-25, 26-35, 36-45, 46-50)
- Filter by dosage range (3-5 g/day)
- Filter by duration range (8-12 weeks)
- Real-time data visualization updates

### ML Protocol Optimizer (`/ml-tool`)
- Enter your age and gender
- Select optimization target (all, physical, cognitive, or specific metric)
- Get personalized dosage recommendation (3, 4, or 5 g/day)
- Get optimal duration recommendation (8-12 weeks)
- View predicted outcomes across all metrics

## Generated Visualizations (23 Total)

| # | File | Description |
|---|---|---|
| 01 | 01_grouped_bar.png | Grouped bar chart comparing Creatine vs Placebo |
| 02 | 02_heatmap.png | Participant-level heatmap of all outcomes |
| 03 | 03_dosage_breakdown.png | Dosage level breakdown (Creatine only) |
| 04 | 04_duration_breakdown.png | Duration breakdown (Creatine only) |
| 05 | 05_cohens_d.png | Cohen's d effect sizes |
| 06 | 06_correlation_matrix.png | Correlation matrices by group |
| 07 | 07_cdf.png | Cumulative distribution functions |
| 08 | 08_age_breakdown.png | Age group breakdown |
| 09 | 09_parallel_coords.png | Parallel coordinates visualization |
| 10 | 10_slope_graphs.png | Pre/post slope graphs |
| 11 | 11_dosage_duration_heatmap_bench.png | Subgroup heatmap |
| 12 | 12_cognitive_vs_physical.png | Cognitive vs physical gains |
| 13 | 13_reaction_time_prepost.png | Reaction time pre/post |
| 14 | 14_bench_prepost.png | Bench press pre/post |
| 15 | 15_squat_prepost.png | Squat pre/post |
| 16 | 16_reps_prepost.png | Repetitions pre/post |
| 17 | 17_memory_prepost.png | Memory score pre/post |
| 18 | 18_nonresponders.png | Non-responder analysis |
| 19 | 19_summary_table.png | Summary statistics table |
| 20 | 20_gender_outcomes.png | Outcomes by gender |
| 21 | 21_radar.png | Radar chart comparison |
| 22 | 22_age_moderation_effect_size.png | Age moderation effects |
| 23 | 23_age_group_interaction_forest.png | Interaction forest plot |

**See [VISUALIZATIONS.md](VISUALIZATIONS.md) for detailed analysis and insights from each chart.**

## Dataset

**100 participants** (50 Creatine, 50 Placebo) with:

- **Demographics:** Age (18-50), Gender (M/F)
- **Intervention:** Dosage (3-5 g/day), Duration (8-12 weeks)
- **Physical:** Bench press 1RM, Squat 1RM, Bench repetitions
- **Cognitive:** Memory score, Reaction time

## Requirements

- Python 3.8+
- Flask
- pandas
- numpy
- scikit-learn
- matplotlib
- seaborn

## ML Model

The ML tool uses a **Random Forest Regressor** trained on the clinical study data to:
- Predict outcome changes based on age, gender, dosage, and duration
- Optimize dosage and duration combinations for user-specified targets
- Provide confidence estimates for predictions

## Project Structure

```
creatine/
├── app.py              # Flask application
├── requirements_flask.txt
├── generate_pngs.py    # PNG generation script
├── creatine.csv        # Dataset
├── VISUALIZATIONS.md   # Detailed visualization analysis
├── analysis/           # Analysis module
│   ├── __init__.py
│   ├── data_loader.py
│   ├── statistics.py
│   └── ml_model.py
├── templates/          # HTML templates
└── static/             # Static assets (CSS, JS, PNGs in pngs/)
```

## License

MIT License
