"""Real-time single-record scoring endpoint."""
from fastapi import APIRouter
from pydantic import BaseModel
import joblib, os
from model.explain import explain_prediction

router = APIRouter()
_model = None

def get_model():
    global _model
    if _model is None:
        _model = joblib.load(os.environ.get("MODEL_PATH", "model/artifacts/xgb_model.joblib"))
    return _model

class ScoreRequest(BaseModel):
    age: float
    income: float
    debt_ratio: float
    num_late_payments: int
    credit_utilization: float
    employment_years: float
    num_credit_lines: int = 5
    loan_amount: float = 10000.0
    loan_term_months: int = 36
    monthly_payment: float = 300.0

class ScoreResponse(BaseModel):
    risk_score: float
    risk_label: str
    probability_of_default: float
    explanation: dict

@router.post("/", response_model=ScoreResponse)
async def score_applicant(req: ScoreRequest):
    model = get_model()
    features = req.model_dump()
    prob = model.predict_proba([list(features.values())])[0][1]
    explanation = explain_prediction(model, features)
    risk_label = "HIGH" if prob > 0.6 else "MEDIUM" if prob > 0.3 else "LOW"
    return ScoreResponse(
        risk_score=round(prob * 1000),
        risk_label=risk_label,
        probability_of_default=round(prob, 4),
        explanation=explanation,
    )
