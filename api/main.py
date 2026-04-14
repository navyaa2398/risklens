from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routers import score, health, batch

app = FastAPI(title="RiskLens API", version="1.0.0",
              description="Real-time credit risk scoring with SHAP explainability")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.include_router(health.router, prefix="/health")
app.include_router(score.router, prefix="/api/score", tags=["scoring"])
app.include_router(batch.router, prefix="/api/batch", tags=["batch"])
