"""Batch scoring endpoint — accepts CSV/JSON list, returns scored records."""
from fastapi import APIRouter, UploadFile, File
import pandas as pd, joblib, os, io

router = APIRouter()

@router.post("/score")
async def batch_score(file: UploadFile = File(...)):
    model = joblib.load(os.environ.get("MODEL_PATH", "model/artifacts/xgb_model.joblib"))
    contents = await file.read()
    df = pd.read_csv(io.BytesIO(contents))
    probs = model.predict_proba(df.values)[:, 1]
    df["probability_of_default"] = probs.round(4)
    df["risk_label"] = pd.cut(probs, bins=[0, 0.3, 0.6, 1.0], labels=["LOW", "MEDIUM", "HIGH"])
    df["risk_score"] = (probs * 1000).round().astype(int)
    return {"records": len(df), "results": df.to_dict(orient="records")}
