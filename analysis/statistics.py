"""Statistical functions for creatine study analysis."""

import numpy as np
import pandas as pd


def cohens_d(a: pd.Series, b: pd.Series) -> float:
    """Calculate Cohen's d effect size between two series.

    Args:
        a: First series (e.g., Creatine group)
        b: Second series (e.g., Placebo group)

    Returns:
        Cohen's d effect size (positive = a > b)
    """
    a = a.dropna()
    b = b.dropna()

    if len(a) < 2 or len(b) < 2:
        return float("nan")

    pooled_sd = np.sqrt((a.std(ddof=1)**2 + b.std(ddof=1)**2) / 2)

    if pooled_sd == 0 or pd.isna(pooled_sd):
        return float("nan")

    return (a.mean() - b.mean()) / pooled_sd


def ci95(series: pd.Series) -> float:
    """Calculate 95% confidence interval margin of error.

    Args:
        series: Input series

    Returns:
        CI95 margin of error (mean ± this value)
    """
    s = series.dropna()
    if len(s) < 2:
        return 0.0
    return 1.96 * (s.std(ddof=1) / np.sqrt(len(s)))


def percentile_diff(a: pd.Series, b: pd.Series, p: int = 50) -> float:
    """Calculate percentile difference between two series.

    Args:
        a: First series
        b: Second series
        p: Percentile (default 50 = median)

    Returns:
        Percentile difference (a - b)
    """
    return np.percentile(a.dropna(), p) - np.percentile(b.dropna(), p)


def calculate_effect_sizes(df: pd.DataFrame, metrics: dict) -> dict:
    """Calculate effect sizes for all metrics.

    Args:
        df: DataFrame with group column
        metrics: Dict mapping column names to labels

    Returns:
        Dict of effect sizes per metric
    """
    creatine_df = df[df["group"] == "Creatine"]
    placebo_df = df[df["group"] == "Placebo"]

    results = {}
    for col, label in metrics.items():
        d = cohens_d(creatine_df[col], placebo_df[col])
        results[label] = {
            "cohen_d": d,
            "interpretation": interpret_cohens_d(d),
        }

    return results


def interpret_cohens_d(d: float) -> str:
    """Interpret Cohen's d effect size.

    Args:
        d: Cohen's d value

    Returns:
        Interpretation string
    """
    if pd.isna(d):
        return "Unknown"

    d = abs(d)
    if d < 0.2:
        return "Negligible"
    elif d < 0.5:
        return "Small"
    elif d < 0.8:
        return "Medium"
    else:
        return "Large"


def calculate_group_stats(
    df: pd.DataFrame,
    group: str,
    metrics: dict
) -> dict:
    """Calculate mean and std for a group across all metrics.

    Args:
        df: DataFrame
        group: Group name ('Creatine' or 'Placebo')
        metrics: Dict mapping column names to labels

    Returns:
        Dict of statistics per metric
    """
    gdf = df[df["group"] == group]

    results = {}
    for col, label in metrics.items():
        results[label] = {
            "mean": gdf[col].mean(),
            "std": gdf[col].std(),
            "n": len(gdf),
            "ci95": ci95(gdf[col]),
        }

    return results
