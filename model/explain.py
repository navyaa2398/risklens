"""SHAP explainability for individual predictions."""
import shap, numpy as np, pandas as pd, joblib, json

def load_model(path: str = "model/artifacts/xgb_model.joblib"):
    return joblib.load(path)

def explain_prediction(model, features: dict) -> dict:
    """Return SHAP values for a single prediction."""
    X = pd.DataFrame([features])
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X)

    feature_impacts = {
        col: round(float(shap_values[0][i]), 4)
        for i, col in enumerate(X.columns)
    }
    top_factors = sorted(feature_impacts.items(), key=lambda x: abs(x[1]), reverse=True)[:5]

    return {
        "base_value": round(float(explainer.expected_value), 4),
        "prediction_delta": round(float(shap_values[0].sum()), 4),
        "top_factors": [{"feature": k, "impact": v} for k, v in top_factors],
        "all_shap_values": feature_impacts,
    }

if __name__ == "__main__":
    model = load_model()
    sample = {"age": 35, "income": 55000, "debt_ratio": 0.42, "num_late_payments": 2,
               "credit_utilization": 0.65, "employment_years": 7}
    result = explain_prediction(model, sample)
    print(json.dumps(result, indent=2))
