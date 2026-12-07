"""Cyber Attack Prediction — reproducible educational demo.

This is a newly reconstructed implementation, not the unavailable original college source.
The built-in demo data is synthetic and must not be interpreted as real network traffic.
"""
import streamlit as st
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from src.data_preprocessing import make_demo_dataset, prepare_features
from src.model_training import train_model

st.set_page_config(page_title="Cyber Attack Prediction", page_icon="🛡️", layout="wide")
st.title("🛡️ Cyber Attack Prediction")
st.caption("Traditional machine learning demonstration • Reconstructed implementation")

st.warning(
    "Transparency note: the original college source files were not available. "
    "This repository contains a new educational reconstruction. The built-in sample "
    "is synthetic, not real captured network traffic, and results are illustrative."
)

with st.sidebar:
    st.header("Data")
    uploaded = st.file_uploader("Upload a labelled CSV (optional)", type=["csv"])
    st.caption("For uploaded data, include numeric network-feature columns and a target column.")
    target = st.text_input("Target column name", value="label")

if uploaded is not None:
    try:
        data = pd.read_csv(uploaded)
        if target not in data.columns:
            st.error(f"Target column '{target}' was not found.")
            st.stop()
        st.success(f"Loaded {len(data):,} rows.")
        st.dataframe(data.head(10), use_container_width=True)
        X, y = prepare_features(data, target)
        demo_mode = False
    except Exception as exc:
        st.error(f"Could not process this CSV: {exc}")
        st.stop()
else:
    data = make_demo_dataset()
    st.info("Showing generated synthetic demonstration data. Upload your own labelled CSV to test a dataset.")
    st.dataframe(data.head(10), use_container_width=True)
    X, y = prepare_features(data, "label")
    demo_mode = True

if y.nunique() < 2:
    st.error("The target column must contain at least two classes.")
    st.stop()

if st.button("Train and evaluate model", type="primary"):
    try:
        model, X_test, y_test, predictions, label_encoder = train_model(X, y)
        accuracy = accuracy_score(y_test, predictions)
        c1, c2, c3 = st.columns(3)
        c1.metric("Test accuracy", f"{accuracy:.1%}")
        c2.metric("Test records", f"{len(y_test):,}")
        c3.metric("Input features", f"{X.shape[1]:,}")
        st.subheader("Confusion matrix")
        labels = label_encoder.classes_
        cm = confusion_matrix(y_test, predictions, labels=range(len(labels)))
        st.dataframe(pd.DataFrame(cm, index=labels, columns=labels), use_container_width=True)
        st.subheader("Classification report")
        report = classification_report(y_test, predictions, target_names=[str(x) for x in labels], output_dict=True, zero_division=0)
        st.dataframe(pd.DataFrame(report).transpose().round(3), use_container_width=True)
        if demo_mode:
            st.caption("These metrics describe only the generated synthetic demo dataset. They are not evidence of real-world cyberattack detection performance.")
        else:
            st.caption("Metrics are based on a held-out split of the CSV you uploaded; validate carefully before any operational use.")
    except Exception as exc:
        st.error(f"Training failed: {exc}")

st.divider()
st.markdown("**Scope:** binary/multiclass supervised classification for learning and experimentation. This demo is not a production intrusion-detection system.")
