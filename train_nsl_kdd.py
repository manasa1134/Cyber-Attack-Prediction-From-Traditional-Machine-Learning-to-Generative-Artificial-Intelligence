"""Train a reproducible model on the included NSL-KDD sample."""
from pathlib import Path
import json
import warnings

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "nsl_kdd_sample.csv"
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(DATA_PATH)
    target = "attack"
    if target not in df.columns:
        raise ValueError("Dataset is missing the binary 'attack' target column.")
    y = pd.to_numeric(df[target], errors="raise").astype(int)
    # 'label' is the textual attack-family name and directly reveals the target;
    # remove it to avoid target leakage.
    X = df.drop(columns=[target, "label"], errors="ignore")
    for col in X.select_dtypes(include=["object"]).columns:
        X[col] = X[col].astype("string").fillna("Unknown")
    numeric = X.select_dtypes(include=["number"]).columns.tolist()
    categorical = X.select_dtypes(exclude=["number"]).columns.tolist()
    transformers = []
    if numeric:
        transformers.append(("numeric", Pipeline([
            ("imputer", SimpleImputer(strategy="median"))
        ]), numeric))
    if categorical:
        transformers.append(("categorical", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore"))
        ]), categorical))
    preprocess = ColumnTransformer(transformers=transformers)
    pipeline = Pipeline([
        ("preprocess", preprocess),
        ("classifier", RandomForestClassifier(
            n_estimators=160, random_state=42, class_weight="balanced",
            min_samples_leaf=2, n_jobs=-1
        ))
    ])
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    pipeline.fit(X_train, y_train)
    pred = pipeline.predict(X_test)
    joblib.dump(pipeline, MODEL_DIR / "nsl_kdd_random_forest.joblib", compress=3)
    metrics = {
        "dataset": "NSL-KDD",
        "dataset_file": "data/nsl_kdd_sample.csv",
        "rows": int(len(df)),
        "features_before_encoding": int(X.shape[1]),
        "target": target,
        "target_mapping": {"0": "BENIGN", "1": "ATTACK"},
        "random_state": 42,
        "test_size": 0.25,
        "accuracy": float(accuracy_score(y_test, pred)),
        "f1_weighted": float(f1_score(y_test, pred, average="weighted")),
        "confusion_matrix": confusion_matrix(y_test, pred).tolist(),
        "classification_report": classification_report(
            y_test, pred, target_names=["BENIGN", "ATTACK"], output_dict=True,
            zero_division=0
        ),
        "warning": "Benchmark results on a balanced 6,000-row sample; not production performance."
    }
    (MODEL_DIR / "training_metrics.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps({k: metrics[k] for k in [
        "rows", "features_before_encoding", "accuracy", "f1_weighted", "confusion_matrix"
    ]}, indent=2))

if __name__ == "__main__":
    main()
