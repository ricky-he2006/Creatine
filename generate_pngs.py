#!/usr/bin/env python3
"""Regenerate all chart PNGs from the current dataset.

This script imports each plotting module, which writes its own PNG file.
Existing PNG files are replaced automatically by each module's savefig call.
"""

from __future__ import annotations

import importlib
import os
import sys
from pathlib import Path

import matplotlib


BASE_DIR = Path(__file__).resolve().parent
PNG_DIR = BASE_DIR / "static" / "pngs"
CSV_PATH = BASE_DIR / "creatine.csv"
MODULES = [
    "groupedbar",
    "heatmap",
    "dosagebreakdown",
    "durationbreakdown",
    "Cohen",
    "correlationmatrix",
    "cdf",
    "agebreakdown",
    "parallelcoords",
    "slopegraphs",
    "dosage_duration_heatmap",
    "cognitive_vs_physical",
    "reaction_time_prepost",
    "bench_prepost",
    "squat_prepost",
    "reps_prepost",
    "memory_prepost",
    "nonresponders",
    "summary_table",
    "gender_outcomes",
    "creatine_radar",
    "age_moderation_gap",
    "age_group_interaction",
]


def _validate_dataset() -> None:
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Missing dataset: {CSV_PATH}")
    if CSV_PATH.stat().st_size == 0:
        raise ValueError(
            f"Dataset is empty: {CSV_PATH}. "
            "Add CSV content first, then rerun generate_pngs.py."
        )


def main() -> int:
    os.chdir(BASE_DIR)
    _validate_dataset()

    # Ensure non-interactive plotting and avoid show() popups.
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt  # pylint: disable=import-outside-toplevel

    plt.show = lambda *args, **kwargs: None  # type: ignore[assignment]

    print("Regenerating PNG charts...")
    failures: list[tuple[str, str]] = []
    for module_name in MODULES:
        try:
            module = importlib.import_module(module_name)
            # Make PNG_DIR available to the module
            module.PNG_DIR = PNG_DIR
            # For creatine_radar, also set OUTFILE
            if module_name == "creatine_radar":
                module.OUTFILE = PNG_DIR / "21_radar.png"
            # Most modules generate PNGs at import time; some expose main().
            if hasattr(module, "main") and callable(module.main):
                module.main()
            plt.close("all")
            print(f"  OK  {module_name}")
        except Exception as exc:  # noqa: BLE001
            failures.append((module_name, str(exc)))
            print(f"  ERR {module_name}: {exc}")

    if failures:
        print("\nSome charts failed:")
        for module_name, err in failures:
            print(f"- {module_name}: {err}")
        return 1

    print("\nDone. All PNGs were regenerated and overwritten.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
