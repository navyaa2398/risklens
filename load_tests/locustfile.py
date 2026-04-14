"""Locust load test — simulates 1M predictions/day throughput."""
from locust import HttpUser, task, between
import random

SAMPLE_APPLICANT = {
    "age": 35, "income": 55000, "debt_ratio": 0.42,
    "num_late_payments": 2, "credit_utilization": 0.65,
    "employment_years": 7, "num_credit_lines": 5,
    "loan_amount": 15000.0, "loan_term_months": 36, "monthly_payment": 450.0,
}

class RiskLensUser(HttpUser):
    wait_time = between(0.05, 0.1)  # ~10-20 RPS per user

    @task(9)
    def score(self):
        payload = SAMPLE_APPLICANT.copy()
        payload["income"] = random.randint(25000, 150000)
        payload["debt_ratio"] = round(random.uniform(0.1, 0.9), 2)
        self.client.post("/api/score/", json=payload)

    @task(1)
    def health(self):
        self.client.get("/health/")
