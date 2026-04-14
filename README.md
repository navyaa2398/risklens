# RiskLens 🏦

> **AI-powered credit risk scorer** — Real-time ML scoring API with 1M+ predictions/day throughput and SHAP explainability dashboard.

![CI](https://github.com/your-username/risklens/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.11-blue)
![XGBoost](https://img.shields.io/badge/xgboost-2.0-orange)
![License](https://img.shields.io/badge/license-MIT-green)

## What It Does
Applicant data in → XGBoost model scores probability of default → SHAP values explain which features drove the score → React dashboard visualizes risk factors. Load-tested to 1M+ predictions/day with Locust.

## Stack
| Layer | Tech |
|---|---|
| Model | XGBoost 2.0 |
| Explainability | SHAP (TreeExplainer) |
| Feature Pipeline | Apache Spark |
| Backend | FastAPI (4 workers) |
| Frontend | Next.js 14 + Tailwind |
| Experiment Tracking | MLflow |
| Infra | AWS SageMaker + S3 + Terraform |
| Load Testing | Locust |
| CI | GitHub Actions |

## Project Structure
```
risklens/
├── model/
│   ├── train.py            # XGBoost training + MLflow logging
│   ├── explain.py          # SHAP TreeExplainer
│   └── feature_store.py    # Feature engineering
├── api/
│   ├── main.py
│   └── routers/
│       ├── score.py        # Single-record scoring endpoint
│       ├── batch.py        # CSV batch scoring
│       └── health.py
├── dashboard/              # Next.js frontend with SHAP chart
├── data/pipelines/
│   └── ingest.py           # Spark feature pipeline
├── load_tests/
│   └── locustfile.py       # 1M predictions/day load test
├── infra/terraform/        # SageMaker + S3 + ECR
├── tests/
└── docker-compose.yml
```

## Quickstart
```bash
git clone https://github.com/your-username/risklens && cd risklens
pip install -r requirements.txt
cp .env.example .env

# Train model
python model/train.py

# Start API
uvicorn api.main:app --reload --workers 4  # http://localhost:8000/docs

# Start dashboard
cd dashboard && npm install && npm run dev  # http://localhost:3000

# OR full stack
docker compose up --build
```

## API
```bash
# Single score
curl -X POST http://localhost:8000/api/score/ \
  -H "Content-Type: application/json" \
  -d '{"age":35,"income":55000,"debt_ratio":0.42,"num_late_payments":2,"credit_utilization":0.65,"employment_years":7}'

# Batch score (CSV upload)
curl -X POST http://localhost:8000/api/batch/score -F "file=@applicants.csv"
```

## Load Testing
```bash
locust -f load_tests/locustfile.py --host=http://localhost:8000 --users=1000 --spawn-rate=100
```

## Key Engineering Decisions
- **XGBoost over neural net**: Tabular data, regulatory interpretability requirements, 10× faster inference
- **SHAP TreeExplainer**: O(n) complexity vs O(n²) KernelExplainer — critical at 1M preds/day
- **4 Uvicorn workers**: CPU-bound scoring benefits from multi-process, not async
- **Spark for ingestion**: Feature pipeline processes millions of historical records in parallel
- **scale_pos_weight**: Class imbalance (5% default rate) handled via XGBoost weighting

## License
MIT
