"""Train XGBoost credit risk model and log to MLflow."""
import pandas as pd, numpy as np, mlflow, json, os, joblib
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.metrics import roc_auc_score, f1_score, average_precision_score
from sklearn.preprocessing import LabelEncoder

def train(data_path: str = "data/credit_data.parquet", model_output: str = "model/artifacts"):
    mlflow.set_tracking_uri(os.environ.get("MLFLOW_TRACKING_URI", "http://localhost:5000"))
    df = pd.read_parquet(data_path)

    cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
    cat_cols = [c for c in cat_cols if c != "default"]
    for col in cat_cols:
        df[col] = LabelEncoder().fit_transform(df[col].astype(str))

    X = df.drop("default", axis=1)
    y = df["default"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

    params = {
        "n_estimators": 400, "max_depth": 6, "learning_rate": 0.05,
        "subsample": 0.8, "colsample_bytree": 0.8, "scale_pos_weight": (y == 0).sum() / (y == 1).sum(),
        "use_label_encoder": False, "eval_metric": "auc",
    }

    with mlflow.start_run(run_name="risklens-xgb"):
        mlflow.log_params(params)
        model = XGBClassifier(**params)
        model.fit(X_train, y_train, eval_set=[(X_test, y_test)], verbose=False)

        preds_prob = model.predict_proba(X_test)[:, 1]
        metrics = {
            "test_auc": roc_auc_score(y_test, preds_prob),
            "test_f1": f1_score(y_test, (preds_prob > 0.5).astype(int)),
            "test_ap": average_precision_score(y_test, preds_prob),
        }
        mlflow.log_metrics(metrics)
        mlflow.xgboost.log_model(model, "model")
        print(json.dumps(metrics, indent=2))

        os.makedirs(model_output, exist_ok=True)
        joblib.dump(model, f"{model_output}/xgb_model.joblib")
        with open(f"{model_output}/metrics.json", "w") as f:
            json.dump(metrics, f)

    return model, metrics

if __name__ == "__main__":
    train()
