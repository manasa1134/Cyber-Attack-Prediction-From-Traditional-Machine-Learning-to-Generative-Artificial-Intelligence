"""Model training helpers for the reconstructed educational project."""
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


def train_model(X, y, random_state: int = 42):
    """Train a Random Forest and return held-out predictions and label encoder."""
    encoder = LabelEncoder()
    encoded_y = encoder.fit_transform(y.astype(str))
    counts = __import__("collections").Counter(encoded_y)
    stratify = encoded_y if min(counts.values()) >= 2 else None
    X_train, X_test, y_train, y_test = train_test_split(
        X, encoded_y, test_size=0.25, random_state=random_state, stratify=stratify
    )
    model = RandomForestClassifier(
        n_estimators=150, random_state=random_state, class_weight="balanced",
        min_samples_leaf=2, n_jobs=-1,
    )
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    return model, X_test, y_test, predictions, encoder
