"""Data loading and preprocessing utilities for creatine study."""

from pathlib import Path
import pandas as pd
import numpy as np

from .statistics import cohens_d, ci95

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR.parent / "creatine.csv"


def load_data() -> pd.DataFrame:
    """Load and preprocess the creatine dataset.

    Returns:
        DataFrame with loaded data and computed columns:
        - reaction_time_pct_faster: percentage improvement in reaction time
    """
    df = pd.read_csv(CSV_PATH)
    df["reaction_time_pct_faster"] = (
        (df["reaction_time_ms_pre"] - df["reaction_time_ms_post"])
        / df["reaction_time_ms_pre"] * 100
    )
    return df


def get_summary_stats(df: pd.DataFrame) -> dict:
    """Calculate all summary statistics for the dashboard.

    Args:
        df: Raw DataFrame with pre/post measurements

    Returns:
        Dictionary containing:
        - group_stats: mean/std for Creatine and Placebo groups
        - effect_sizes: Cohen's d for each metric
        - gender_stats: statistics split by gender and group
        - age_stats: statistics by age band
    """
    df = df.copy()
    df["reaction_time_pct_faster"] = (
        (df["reaction_time_ms_pre"] - df["reaction_time_ms_post"])
        / df["reaction_time_ms_pre"] * 100
    )

    # Define metrics
    metrics = {
        "bench_press_change_kg": "Bench Press (kg)",
        "squat_change_kg": "Squat (kg)",
        "repetitions_bench_change": "Reps (Bench)",
        "memory_score_change": "Memory Score",
        "reaction_time_pct_faster": "Reaction Time (% faster)",
    }

    # Group statistics
    groups = df["group"].unique()
    group_stats = {}

    for g in groups:
        gdf = df[df["group"] == g]
        group_stats[g] = {
            "n": len(gdf),
            "age_mean": gdf["age"].mean(),
            "age_std": gdf["age"].std(),
        }
        for col, label in metrics.items():
            group_stats[g][f"{col}_mean"] = gdf[col].mean()
            group_stats[g][f"{col}_std"] = gdf[col].std()

    # Effect sizes (Cohen's d)
    creatine_df = df[df["group"] == "Creatine"]
    placebo_df = df[df["group"] == "Placebo"]

    effect_sizes = {}
    for col, label in metrics.items():
        effect_sizes[label] = {
            "cohen_d": cohens_d(creatine_df[col], placebo_df[col]),
            "creatine_mean": creatine_df[col].mean(),
            "placebo_mean": placebo_df[col].mean(),
            "difference": creatine_df[col].mean() - placebo_df[col].mean(),
        }

    # Gender statistics
    gender_stats = {}
    for gender in ["M", "F"]:
        gdf = df[df["gender"] == gender]
        gender_stats[gender] = {}
        for group in groups:
            group_gdf = gdf[gdf["group"] == group]
            gender_stats[gender][group] = {
                "n": len(group_gdf),
                "metrics": {}
            }
            for col, label in metrics.items():
                gender_stats[gender][group]["metrics"][label] = {
                    "mean": group_gdf[col].mean(),
                    "std": group_gdf[col].std(),
                }

    # Age band statistics
    bins = [18, 26, 36, 46, 51]
    labels_age = ["18-25", "26-35", "36-45", "46-50"]
    df["age_band"] = pd.cut(df["age"], bins=bins, labels=labels_age, right=False)

    age_stats = {}
    for band in labels_age:
        band_df = df[df["age_band"] == band]
        age_stats[band] = {
            "n": len(band_df),
            "metrics": {}
        }
        for group in groups:
            group_band_df = band_df[band_df["group"] == group]
            age_stats[band]["metrics"][group] = {
                "n": len(group_band_df),
                "avg_change": group_band_df[list(metrics.keys())].mean().mean()
            }

    return {
        "group_stats": group_stats,
        "effect_sizes": effect_sizes,
        "gender_stats": gender_stats,
        "age_stats": age_stats,
        "total_n": len(df),
    }


def filter_data(
    df: pd.DataFrame,
    group: str = None,
    gender: str = None,
    age_band: str = None,
    dosage_min: float = None,
    dosage_max: float = None,
    duration_min: int = None,
    duration_max: int = None,
) -> pd.DataFrame:
    """Filter DataFrame based on criteria.

    Args:
        df: Input DataFrame
        group: Filter by 'Creatine', 'Placebo', or None for both
        gender: Filter by 'M', 'F', or None for both
        age_band: Filter by age band or None for all
        dosage_min: Minimum dosage or None
        dosage_max: Maximum dosage or None
        duration_min: Minimum duration or None
        duration_max: Maximum duration or None

    Returns:
        Filtered DataFrame
    """
    filtered = df.copy()

    if group and group != "Both":
        filtered = filtered[filtered["group"] == group]

    if gender and gender != "Both":
        filtered = filtered[filtered["gender"] == gender]

    if age_band and age_band != "Both":
        filtered = filtered[filtered["age_band"] == age_band]

    if dosage_min is not None:
        filtered = filtered[filtered["dosage_g_per_day"] >= dosage_min]

    if dosage_max is not None:
        filtered = filtered[filtered["dosage_g_per_day"] <= dosage_max]

    if duration_min is not None:
        filtered = filtered[filtered["duration_weeks"] >= duration_min]

    if duration_max is not None:
        filtered = filtered[filtered["duration_weeks"] <= duration_max]

    return filtered
