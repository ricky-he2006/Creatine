"""ML model for creatine outcome prediction and protocol optimization."""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from pathlib import Path
import pickle

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR.parent / "models" / "ml_model.pkl"


def prepare_features(df: pd.DataFrame) -> tuple:
    """Prepare features for ML model.

    Args:
        df: Input DataFrame

    Returns:
        Tuple of (features array, feature names)
    """
    df = df.copy()

    # Encode categorical variables
    le_gender = LabelEncoder()
    df["gender_encoded"] = le_gender.fit_transform(df["gender"])

    le_group = LabelEncoder()
    df["group_encoded"] = le_group.fit_transform(df["group"])

    # Features
    feature_cols = ["age", "dosage_g_per_day", "duration_weeks", "gender_encoded"]
    features = df[feature_cols].values

    return features, feature_cols


def prepare_targets(df: pd.DataFrame) -> tuple:
    """Prepare target variables for multi-output regression.

    Args:
        df: Input DataFrame

    Returns:
        Tuple of (targets array, target names)
    """
    target_cols = [
        "bench_press_change_kg",
        "squat_change_kg",
        "repetitions_bench_change",
        "memory_score_change",
        "reaction_time_pct_faster",
    ]
    targets = df[target_cols].values
    return targets, target_cols


def train_model(df: pd.DataFrame) -> RandomForestRegressor:
    """Train ML model on dataset.

    Args:
        df: Training DataFrame

    Returns:
        Trained RandomForestRegressor model
    """
    features, _ = prepare_features(df)
    targets, _ = prepare_targets(df)

    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1,
    )
    model.fit(features, targets)

    return model


def predict_outcomes(model: RandomForestRegressor, age: int, gender: str,
                     dosage: float, duration: int) -> dict:
    """Predict outcomes for a given profile.

    Args:
        model: Trained ML model
        age: Participant age (18-50)
        gender: 'M' or 'F'
        dosage: Dosage in g/day (3, 4, or 5)
        duration: Duration in weeks (8-12)

    Returns:
        Dict of predicted outcomes
    """
    # Encode gender
    gender_encoded = 1 if gender == "M" else 0

    # Prepare single sample
    sample = np.array([[age, dosage, duration, gender_encoded]])

    # Predict
    predictions = model.predict(sample)[0]

    return {
        "bench_press_change_kg": float(predictions[0]),
        "squat_change_kg": float(predictions[1]),
        "repetitions_bench_change": float(predictions[2]),
        "memory_score_change": float(predictions[3]),
        "reaction_time_pct_faster": float(predictions[4]),
    }


def optimize_protocol(model: RandomForestRegressor, age: int, gender: str,
                      target: str = "all") -> dict:
    """Find optimal dosage and duration for a given profile.

    Args:
        model: Trained ML model
        age: Participant age
        gender: 'M' or 'F'
        target: Optimization target - 'all', 'physical', 'cognitive', or specific metric

    Returns:
        Dict with optimal dosage, duration, and predicted outcomes
    """
    dosages = [3.0, 4.0, 5.0]
    durations = [8, 9, 10, 11, 12]

    best_score = -float("inf")
    best_dosage = 4.0
    best_duration = 10
    best_predictions = {}

    for dosage in dosages:
        for duration in durations:
            predictions = predict_outcomes(model, age, gender, dosage, duration)

            # Calculate composite score based on target
            score = calculate_score(predictions, target)

            if score > best_score:
                best_score = score
                best_dosage = dosage
                best_duration = duration
                best_predictions = predictions

    return {
        "optimal_dosage": best_dosage,
        "optimal_duration": best_duration,
        "predicted_outcomes": best_predictions,
        "composite_score": best_score,
    }


def calculate_score(predictions: dict, target: str) -> float:
    """Calculate composite score for optimization.

    Args:
        predictions: Dict of predicted outcomes
        target: Optimization target

    Returns:
        Composite score (higher is better)
    """
    if target == "all":
        # Weight all outcomes equally
        return (
            predictions["bench_press_change_kg"] +
            predictions["squat_change_kg"] +
            predictions["repetitions_bench_change"] +
            predictions["memory_score_change"] +
            predictions["reaction_time_pct_faster"]
        )
    elif target == "physical":
        # Focus on physical performance
        return (
            predictions["bench_press_change_kg"] * 2 +
            predictions["squat_change_kg"] * 2 +
            predictions["repetitions_bench_change"]
        )
    elif target == "cognitive":
        # Focus on cognitive outcomes
        return (
            predictions["memory_score_change"] * 2 +
            predictions["reaction_time_pct_faster"]
        )
    elif target == "bench":
        return predictions["bench_press_change_kg"]
    elif target == "squat":
        return predictions["squat_change_kg"]
    else:
        return sum(predictions.values())


def get_model_path() -> Path:
    """Get path to saved model.

    Returns:
        Path to model file
    """
    return BASE_DIR.parent / "models" / "ml_model.pkl"


def save_model(model: RandomForestRegressor) -> None:
    """Save trained model to disk.

    Args:
        model: Trained model to save
    """
    model_dir = BASE_DIR.parent / "models"
    model_dir.mkdir(exist_ok=True)

    with open(get_model_path(), "wb") as f:
        pickle.dump(model, f)


def load_model() -> RandomForestRegressor:
    """Load trained model from disk.

    Returns:
        Loaded model
    """
    model_path = get_model_path()
    if not model_path.exists():
        raise FileNotFoundError(f"Model not found at {model_path}. Train the model first.")

    with open(model_path, "rb") as f:
        return pickle.load(f)


def ensure_model() -> RandomForestRegressor:
    """Load model if exists, otherwise train and save new model.

    Returns:
        Model for predictions
    """
    try:
        return load_model()
    except (FileNotFoundError, EOFError):
        # Model doesn't exist or is corrupted, train new one
        from .data_loader import load_data
        df = load_data()
        model = train_model(df)
        save_model(model)
        return model
