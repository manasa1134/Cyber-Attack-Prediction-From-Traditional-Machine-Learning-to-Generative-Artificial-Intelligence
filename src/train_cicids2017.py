"""Train and save a Random Forest pipeline on official CICIDS2017 CSV files.

Download publisher-provided labeled flow CSVs into data/raw/ before running.
This script does not fabricate a dataset or claim results before execution.
"""
import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline


def load_files(folder):
    files = sorted(Path(folder).glob("*.csv"))
    if not files:
        raise FileNotFoundError(
            f"No CSV files found in {folder}. Download CICIDS2017 labeled CSVs first."
        )
    frames = []
    for file in files:
        df = pd.read_csv(file, low_memory=False)
        df.columns = [str(c).strip() for c in df.columns]
        label_col = next((c for c in df.columns if c.lower() == "label"), None)
        if label_col is None:
            raise ValueError(f"Missing Label column in {file.name}")
        df = df.rename(columns={label_col: "Label"})
        frames.append(df)
        print(f"Loaded {file.name}: {len(df):,} rows")
    return pd.concat(frames, ignore_index=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", default="data/raw")
    parser.add_argument("--output-dir", default="models")
    parser.add_argument("--sample-frac", type=float, default=1.0)
    args = parser.parse_args()
    if not 0 < args.sample_frac <= 1:
        raise ValueError("sample-frac must be > 0 and <= 1")

    data = load_files(args.data_dir)
    data = data.replace([np.inf, -np.inf], np.nan).dropna(subset=["Label"])
    if args.sample_frac < 1:
        data = data.groupby("Label", group_keys=False).apply(
            lambda part: part.sample(frac=args.sample_frac, random_state=42)
        ).reset_index(drop=True)

    y = data["Label"].astype(str).str.strip().str.upper().ne("BENIGN").astype(int)
    X = data.drop(columns=["Label"]).select_dtypes(include=[np.number]).copy()
    X = X.replace([np.inf, -np.inf], np.nan).dropna(axis=1, how="all")
    if X.empty:
        raise ValueError("No numeric feature columns found.")
    if y.nunique() != 2 or y.value_counts().min() < 2:
        raise ValueError("Need at least two examples of both BENIGN and attack labels.")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("classifier", RandomForestClassifier(
            n_estimators=150, random_state=42, n_jobs=-1,
            class_weight="balanced_subsample"
        )),
    ])
    pipeline.fit(X_train, y_train)
    pred = pipeline.predict(X_test)

    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    joblib.dump(
        {"pipeline": pipeline, "feature_columns": list(X.columns)},
        output / "cicids2017_random_forest.joblib"
    )
    metrics = {
        "dataset": "CICIDS2017",
        "rows": int(len(data)),
        "features": list(X.columns),
        "accuracy": float(accuracy_score(y_test, pred)),
        "confusion_matrix": confusion_matrix(y_test, pred).tolist(),
        "classification_report": classification_report(
            y_test, pred, output_dict=True, zero_division=0
        ),
        "split": "stratified random 80/20; random_state=42",
        "target": "0=BENIGN; 1=any non-BENIGN label",
    }
    (output / "cicids2017_metrics.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps({
        "accuracy": metrics["accuracy"],
        "rows": metrics["rows"],
        "features": len(X.columns),
        "model": str(output / "cicids2017_random_forest.joblib"),
    }, indent=2))


if __name__ == "__main__":
    main()
