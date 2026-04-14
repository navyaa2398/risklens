import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import numpy as np

SAMPLE = {
    "age": 35, "income": 55000, "debt_ratio": 0.42,
    "num_late_payments": 2, "credit_utilization": 0.65,
    "employment_years": 7,
}

def test_health():
    with patch("api.routers.score.get_model") as mock:
        mock.return_value = MagicMock(
            predict_proba=lambda x: np.array([[0.7, 0.3]]))
        from api.main import app
        client = TestClient(app)
        r = client.get("/health/")
    assert r.status_code == 200

def test_score_returns_valid_response():
    mock_model = MagicMock()
    mock_model.predict_proba.return_value = np.array([[0.7, 0.3]])
    mock_model.feature_importances_ = np.ones(10)

    with patch("api.routers.score.get_model", return_value=mock_model),          patch("api.routers.score.explain_prediction", return_value={"top_factors": [], "base_value": 0.2, "prediction_delta": 0.1, "all_shap_values": {}}):
        from api.main import app
        client = TestClient(app)
        r = client.post("/api/score/", json=SAMPLE)
    assert r.status_code == 200
    data = r.json()
    assert "risk_score" in data
    assert data["risk_label"] in ["LOW", "MEDIUM", "HIGH"]
