"""Flask application for Creatine Study Dashboard."""

import os
from functools import lru_cache
from flask import Flask, render_template, jsonify, request
import pandas as pd
import numpy as np
from pathlib import Path

# Import analysis module
from analysis.data_loader import load_data, get_summary_stats, filter_data
from analysis.statistics import interpret_cohens_d
from analysis.ml_model import optimize_protocol, ensure_model

app = Flask(__name__)


@lru_cache(maxsize=1)
def get_data():
    """Get data from cache or load fresh."""
    return load_data()


METRICS = {
    "bench_press_change_kg": "Bench Press",
    "squat_change_kg": "Squat",
    "repetitions_bench_change": "Reps",
    "memory_score_change": "Memory",
    "reaction_time_pct_faster": "Reaction Time",
}


@app.route("/")
def index():
    """Dashboard home page."""
    df = get_data()
    stats = get_summary_stats(df)

    # Prepare visualization images
    png_dir = Path(__file__).parent / "static" / "pngs"
    png_files = sorted(png_dir.glob("*.png")) if png_dir.exists() else []

    # Effect sizes for display
    effect_sizes = stats["effect_sizes"]

    # Add interpretation to effect_sizes for template
    for label, data in effect_sizes.items():
        data['interpretation'] = interpret_cohens_d(data['cohen_d'])

    return render_template(
        "index.html",
        stats=stats,
        effect_sizes=effect_sizes,
        png_files=[png.name for png in png_files],
    )


@app.route("/visualizations")
def visualizations():
    """Interactive visualizations page."""
    return render_template("visualizations.html")


@app.route("/api/visualizations", methods=["POST"])
def api_visualizations():
    """API endpoint for filtered visualizations data."""
    data = request.get_json()

    df = get_data()

    # Apply filters
    group = data.get("group", "Both")
    gender = data.get("gender", "Both")
    age_band = data.get("age_band", "Both")
    dosage_min = data.get("dosage_min", 3)
    dosage_max = data.get("dosage_max", 5)
    duration_min = data.get("duration_min", 8)
    duration_max = data.get("duration_max", 12)

    filtered_df = filter_data(
        df,
        group=group,
        gender=gender,
        age_band=age_band,
        dosage_min=dosage_min,
        dosage_max=dosage_max,
        duration_min=duration_min,
        duration_max=duration_max,
    )
    cr = filtered_df[filtered_df["group"] == "Creatine"]

    def breakdown(subset, key):
        return {
            f"{val}{key[0]}": {label: round(subset[subset[key] == val][col].mean(), 2)
                              for col, label in METRICS.items()}
            for val in sorted(subset[key].unique())
        }

    return jsonify({
        "filtered_count": len(filtered_df),
        "group_stats": {
            g: {label: {"mean": round(gdf[col].mean(), 2), "std": round(gdf[col].std(), 2)}
                for col, label in METRICS.items()}
            for g, gdf in filtered_df.groupby("group")
        },
        "dosage_breakdown":   breakdown(cr, "dosage_g_per_day"),
        "duration_breakdown": breakdown(cr, "duration_weeks"),
    })


@app.route("/ml-tool")
def ml_tool():
    """ML recommendation tool page."""
    return render_template("ml_tool.html")


@app.route("/api/ml-predict", methods=["POST"])
def api_ml_predict():
    """API endpoint for ML predictions."""
    data = request.get_json()

    age = int(data.get("age", 30))
    gender = data.get("gender", "M")
    target = data.get("target", "all")

    # Get optimal protocol and use its predictions directly
    result = optimize_protocol(ensure_model(), age, gender, target)

    return jsonify({
        "optimal_dosage": result["optimal_dosage"],
        "optimal_duration": result["optimal_duration"],
        "predicted_outcomes": result["predicted_outcomes"],
        "composite_score": round(result["composite_score"], 2),
    })


@app.route("/api/stats")
def api_stats():
    """API endpoint for summary statistics."""
    return jsonify(get_summary_stats(get_data()))


if __name__ == "__main__":
    # Ensure model is trained on startup
    print("Ensuring ML model is trained...")
    ensure_model()
    print("Starting Flask app...")
    port = int(os.environ.get("PORT", "5000"))
    app.run(debug=True, host="0.0.0.0", port=port)
