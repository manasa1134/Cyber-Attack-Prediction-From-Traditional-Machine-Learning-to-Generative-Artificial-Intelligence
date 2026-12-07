"""Data preparation utilities for the reconstructed project."""
import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.preprocessing import LabelEncoder


def make_demo_dataset(n_samples: int = 1200, random_state: int = 42) -> pd.DataFrame:
    """Create synthetic, illustrative network-like features; not real traffic."""
    X, y = make_classification(
        n_samples=n_samples,
        n_features=8,
        n_informative=6,
        n_redundant=1,
        n_classes=2,
        weights=[0.65, 0.35],
        class_sep=1.0,
        random_state=random_state,
    )
    columns = [
        "flow_duration", "packet_count", "byte_count", "src_bytes",
        "dst_bytes", "packet_rate", "syn_flag_count", "failed_connections",
    ]
    frame = pd.DataFrame(X, columns=columns)
    # Shift/scale features to resemble non-negative counters and durations.
    for col in columns:
        frame[col] = (frame[col] - frame[col].min()).astype(float)
    frame["label"] = np.where(y == 1, "attack", "normal")
    return frame


def prepare_features(data: pd.DataFrame, target_column: str):
    """Return numeric feature matrix and encoded target, with basic validation."""
    if target_column not in data.columns:
        raise ValueError(f"Missing target column: {target_column}")
    cleaned = data.dropna(subset=[target_column]).copy()
    y = cleaned[target_column].astype(str)
    X = cleaned.drop(columns=[target_column]).select_dtypes(include=["number"]).copy()
    if X.empty:
        raise ValueError("No numeric feature columns found. Encode categorical features first.")
    X = X.replace([np.inf, -np.inf], np.nan)
    X = X.fillna(X.median(numeric_only=True)).fillna(0)
    if len(X) < 20:
        raise ValueError("Please provide at least 20 labelled rows.")
    if y.nunique() < 2:
        raise ValueError("Target must contain at least two classes.")
    return X, y
