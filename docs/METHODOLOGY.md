# Methodology

ClinaraAI uses a distributed inference approach for multi-disease risk support. Rather than relying on one monolithic model, it routes clinical inputs to specialized model nodes and then aggregates the results into a clinician-readable assessment.

## Model Nodes

| Diagnostic Area | Model Architecture | Training Data Core | Validation Metric |
| :--- | :--- | :--- | :--- |
| Cardiology | Random Forest Ensemble | UCI Heart Disease Repository | 87.3% |
| Endocrinology | Stratified XGBoost | Kaggle Diabetes Prediction | 89.1% |
| Cerebrovascular | Gradient Boosting Machines | Stroke Prediction Dataset | 85.7% |
| Nephrology | Penalized Logistic Regression | Chronic Kidney Disease Dataset | 86.5% |
| Hepatology | Support Vector Machine | Indian Liver Patient Records | 84.2% |
| Brain Oncology | EfficientNet-B0 | MRI Diagnostic Collection | 99.7% |

## Risk Aggregation

The orchestrator computes an overall risk score from individual node probabilities:

```text
R_total = sum(w_i * P_i)
```

`P_i` is the probability from a model node. `w_i` is the clinical weight assigned to that condition. Equal weights are used unless a deployment defines a more specific protocol.

## Risk Bands

- Optimal, under 20 percent: routine monitoring.
- Guarded, 20 to 50 percent: targeted clinical follow-up.
- Elevated, 50 to 70 percent: closer monitoring and diagnostic verification.
- Critical, over 70 percent: immediate review and escalation.

## Brain MRI Workflow

The brain tumor workflow uses EfficientNet-B0 with Adam optimization, weighted cross-entropy, random rotation, horizontal flipping, and color jitter. The documented held-out validation showed a -0.4 percent generalization gap.

## Explainability

ClinaraAI uses SHAP-style feature attribution for supported structured models. These explanations help clinicians see which features contributed most to a risk score.

## Longitudinal Review

The platform tracks risk progression across consultations. This enables trend-oriented review, including risk velocity and changing patient state over time.

## Validation

Models should be reviewed with class balance checks, cross-validation, calibration review, and demographic parity analysis where demographic data is available.
