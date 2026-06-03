import pandas as pd

from src.agents.liver_adapter import adapt_liver_features
from src.agents.model_fallbacks import bounded_score, load_pickle_model, risk_level

liver_model = load_pickle_model("models/liverdiseasepredictionmodel/liverdiseasepredictionmodel.pkl")

FEATURE_ORDER = [
    "Age",
    "Gender",
    "Total_Bilirubin",
    "Direct_Bilirubin",
    "Alkaline_Phosphotase",
    "Alamine_Aminotransferase",
    "Aspartate_Aminotransferase",
    "Total_Protiens",
    "Albumin",
    "Albumin_and_Globulin_Ratio",
]


def _fallback_liver_score(features):
    score = 5.0
    score += max(0, features.get("Age", 0) - 50) * 0.25
    score += max(0, features.get("Total_Bilirubin", 0) - 1.2) * 12.0
    score += max(0, features.get("Direct_Bilirubin", 0) - 0.3) * 9.0
    score += max(0, features.get("Alkaline_Phosphotase", 0) - 120) * 0.05
    score += max(0, features.get("Alamine_Aminotransferase", 0) - 56) * 0.12
    score += max(0, features.get("Aspartate_Aminotransferase", 0) - 40) * 0.14
    score += max(0, 3.5 - features.get("Albumin", 4.0)) * 10.0
    score += max(0, 1.0 - features.get("Albumin_and_Globulin_Ratio", 1.2)) * 12.0
    return bounded_score(score)


def liver_risk(patient_data):
    adapted = adapt_liver_features(patient_data)

    X = pd.DataFrame([[adapted[f] for f in FEATURE_ORDER]], columns=FEATURE_ORDER)

    if liver_model is None:
        risk_score = _fallback_liver_score(adapted)
    else:
        probas = liver_model.predict_proba(X)[0]
        classes = liver_model.classes_

        # training labels: 1 = liver disease, 2 = no disease
        disease_index = list(classes).index(1)

        probability = probas[disease_index]
        risk_score = float(round(probability * 100, 2))

    return {
        "disease": "Liver Disease",
        "risk_score": risk_score,
        "risk_level": risk_level(risk_score),
    }
