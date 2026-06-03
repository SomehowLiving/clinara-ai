import pandas as pd

from src.agents.diabetes_adapter import adapt_diabetes_features, normalize_smoking
from src.agents.model_fallbacks import bounded_score, load_pickle_model, risk_level

diabetes_model = load_pickle_model("models/diabetes_hypertension_model/diabetes_and_hypertension_prediction_model.pkl")


def _fallback_diabetes_score(features):
    score = 5.0
    score += max(0, features.get("age", 0) - 40) * 0.55
    score += max(0, features.get("bmi", 0) - 25) * 2.0
    score += max(0, features.get("HbA1c_level", 0) - 5.7) * 12.0
    score += max(0, features.get("blood_glucose_level", 0) - 100) * 0.22
    score += 12 if features.get("hypertension") else 0
    score += 8 if features.get("heart_disease") else 0
    return bounded_score(score)


def diabetes_risk(patient_data):
    # 1️⃣ Adapt raw patient data
    features = adapt_diabetes_features(patient_data)

    # 2️⃣ NORMALIZE categorical inputs (CRITICAL FIX)
    features["smoking_history"] = normalize_smoking(features.get("smoking_history"))

    # 3️⃣ Create DataFrame with correct schema
    X = pd.DataFrame([features])

    if diabetes_model is None:
        risk_score = _fallback_diabetes_score(features)
    else:
        probability = diabetes_model.predict_proba(X)[0][1]
        risk_score = float(round(probability * 100, 2))

    return {
        "disease": "Diabetes",
        "risk_score": risk_score,
        "risk_level": risk_level(risk_score),
    }
