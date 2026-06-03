from __future__ import annotations

import pickle
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def load_pickle_model(relative_path: str) -> Any | None:
    model_path = PROJECT_ROOT / relative_path
    if not model_path.exists():
        return None

    with model_path.open("rb") as model_file:
        return pickle.load(model_file)


def risk_level(score: float) -> str:
    if score < 20:
        return "Low"
    if score < 50:
        return "Moderate"
    if score < 75:
        return "High"
    return "Critical"


def bounded_score(score: float) -> float:
    return float(round(max(0.0, min(100.0, score)), 2))
