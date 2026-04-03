"""ML model for creatine outcome prediction and protocol optimization."""

import pickle
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "ml_model.pkl"

FEATURE_COLS = ["age", "dosage_g_per_day", "duration_weeks", "gender_encoded"]
TARGET_COLS = [
    "bench_press_change_kg", "squat_change_kg", "repetitions_bench_change",
    "memory_score_change", "reaction_time_pct_faster",
]


def train_model(df: pd.DataFrame) -> RandomForestRegressor:
    df = df.copy()
    df["gender_encoded"] = (df["gender"] == "M").astype(int)

    model = RandomForestRegressor(
        n_estimators=100, max_depth=10, min_samples_split=5,
        min_samples_leaf=2, random_state=42, n_jobs=-1,
    )
    model.fit(df[FEATURE_COLS], df[TARGET_COLS])
    return model


def predict_outcomes(model, age: int, gender: str, dosage: float, duration: int) -> dict:
    sample = np.array([[age, dosage, duration, int(gender == "M")]])
    predictions = model.predict(sample)[0]
    return dict(zip(TARGET_COLS, predictions.tolist()))


def optimize_protocol(model, age: int, gender: str, target: str = "all") -> dict:
    weights = {
        "all":      [1, 1, 1, 1, 1],
        "physical": [2, 2, 1, 0, 0],
        "cognitive":[0, 0, 0, 2, 1],
        "bench":    [1, 0, 0, 0, 0],
        "squat":    [0, 1, 0, 0, 0],
    }.get(target, [1, 1, 1, 1, 1])

    best_score, best_result = -float("inf"), {}
    for dosage in [3.0, 4.0, 5.0]:
        for duration in range(8, 13):
            preds = predict_outcomes(model, age, gender, dosage, duration)
            score = sum(w * v for w, v in zip(weights, preds.values()))
            if score > best_score:
                best_score = score
                best_result = {"optimal_dosage": dosage, "optimal_duration": duration,
                               "predicted_outcomes": preds, "composite_score": score}
    return best_result


def ensure_model() -> RandomForestRegressor:
    if MODEL_PATH.exists():
        with open(MODEL_PATH, "rb") as f:
            return pickle.load(f)

    from .data_loader import load_data
    model = train_model(load_data())
    MODEL_PATH.parent.mkdir(exist_ok=True)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    return model