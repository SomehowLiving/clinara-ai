import pandas as pd

from src.agents.stroke_adapter import adapt_stroke_features
from src.agents.model_fallbacks import bounded_score, load_pickle_model, risk_level

stroke_model = load_pickle_model("models/strokePrediction/strokeprediction.pkl")


def _fallback_stroke_score(features):
    score = 3.0
    score += max(0, features.get("age", 0) - 55) * 0.8
    score += 14 if features.get("hypertension") else 0
    score += 12 if features.get("heart_disease") else 0
    score += max(0, features.get("avg_glucose_level", 0) - 120) * 0.12
    score += max(0, features.get("bmi", 0) - 25) * 0.8
    return bounded_score(score)


def stroke_risk(patient_data):
    adapted = adapt_stroke_features(patient_data)

    X = pd.DataFrame([adapted])

    if stroke_model is None:
        risk_score = _fallback_stroke_score(adapted)
    else:
        probas = stroke_model.predict_proba(X)[0]
        classes = stroke_model.classes_

        # stroke = 1
        disease_index = list(classes).index(1)

        probability = probas[disease_index]
        risk_score = float(round(probability * 100, 2))

    return {
        "disease": "Stroke",
        "risk_score": risk_score,
        "risk_level": risk_level(risk_score),
    }
