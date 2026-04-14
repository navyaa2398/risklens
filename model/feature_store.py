"""Feature engineering pipeline."""
import pandas as pd, numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer

FEATURE_COLS = [
    "age", "income", "debt_ratio", "num_late_payments",
    "credit_utilization", "employment_years", "num_credit_lines",
    "loan_amount", "loan_term_months", "monthly_payment",
]

def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["payment_to_income"] = df["monthly_payment"] / (df["income"] / 12 + 1e-6)
    df["debt_per_credit_line"] = df["debt_ratio"] / (df["num_credit_lines"] + 1)
    df["late_payment_rate"] = df["num_late_payments"] / (df["employment_years"] * 12 + 1)
    imputer = SimpleImputer(strategy="median")
    scaler = StandardScaler()
    feature_cols = FEATURE_COLS + ["payment_to_income", "debt_per_credit_line", "late_payment_rate"]
    df[feature_cols] = imputer.fit_transform(df[feature_cols])
    return df
