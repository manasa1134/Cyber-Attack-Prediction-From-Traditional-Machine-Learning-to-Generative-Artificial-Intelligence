# Cyber Attack Prediction
### From Traditional Machine Learning to Generative Artificial Intelligence

<p align="center">
  <strong>Academic Project · Cybersecurity · Machine Learning · Generative AI</strong>
</p>

<p align="center">
  <a href="https://cyber-attack-predictor-yvwf2tuvso55okfkwdsjms.streamlit.app/"><strong>🚀 Open previously deployed Streamlit app</strong></a>
  &nbsp; | &nbsp;
  <a href="docs/PROJECT_PRESENTATION.md">Original presentation notes</a>
  &nbsp; | &nbsp;
  <a href="docs/RECONSTRUCTION_NOTICE.md">Reconstruction notice</a>
</p>

---

## Project overview

This academic project explores cyberattack prediction using traditional Machine Learning and discusses Generative AI and synthetic data as possible approaches for cybersecurity. This repository contains documentation based on the project presentation and a **new educational reconstruction** of a basic ML demonstration.

> **Important:** The original college source code was not available. The Python files in this repository are newly reconstructed and are not claimed to be the exact code used in the original college project. The previously deployed Streamlit URL was supplied by the project owner; this reconstructed `app.py` is not verified as the source of that existing deployment.

## Run the reconstructed demo locally

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

The app creates synthetic demonstration data by default. You can also upload a labelled CSV with numeric feature columns and a target column (default target name: `label`).

## Repository structure

| Path | Description |
|---|---|
| `app.py` | Streamlit interface for the reconstructed ML demo |
| `requirements.txt` | Python dependencies |
| `src/data_preprocessing.py` | Synthetic demo data and numeric feature preparation |
| `src/model_training.py` | Random Forest training and held-out evaluation |
| `notebooks/cyber_attack_prediction_demo.ipynb` | Reproducible notebook for the demo workflow |
| `data/README.md` | Dataset status and guidance |
| `models/README.md` | Trained model artifact status |
| `docs/PROJECT_PRESENTATION.md` | Notes based on the original project presentation |
| `docs/STREAMLIT_APPLICATION.md` | Notes about the supplied deployed app URL |
| `docs/RECONSTRUCTION_NOTICE.md` | Scope, limitations, and run instructions |

## What the reconstructed demo does

- Generates an illustrative synthetic dataset with normal/attack labels.
- Accepts an optional labelled CSV upload.
- Prepares numeric features and validates the target column.
- Trains a Random Forest classifier.
- Displays held-out accuracy, a confusion matrix, and a classification report.

### Data and evaluation caveats

The app's built-in sample is synthetic, not captured network traffic. Its metrics are only a software demonstration and must not be represented as real-world cyberattack detection performance. The repository separately includes a balanced 6,000-row NSL-KDD benchmark sample for the offline training script; the Streamlit app does not load that sample automatically. No trained model binary is committed by the app; the model is trained when the user clicks the training button.

This reconstruction does **not** currently implement GANs, LLMs, GenAI threat generation, or a production intrusion-detection system. Those topics are part of the academic project theme/presentation, not features claimed for this demo.

## Problem context from the original presentation

Cyber threats evolve rapidly. The presentation discusses limitations of approaches trained on historical labelled data and proposes exploring generative approaches and synthetic data to address data scarcity, privacy, and adaptability.

## Objectives listed in the presentation

- Understand synthetic data and its role in data augmentation.
- Explore Machine Learning for data augmentation.
- Address privacy concerns associated with sensitive real-world data.
- Evaluate synthetic-data quality.
- Explore use cases in emerging technologies.
- Study cyber-threat prediction and proactive defence.

## Approach described in the presentation

### Traditional machine learning

The presentation discusses Support Vector Machines, Random Forests, neural networks, anomaly detection, and analysis of network traffic, system logs, and user behaviour.

### Proposed Generative AI approach

The presentation explores using Generative AI to analyse network activities, learn normal and malicious behaviour patterns, simulate possible event patterns, identify suspicious activity, and support early alerts.

## Technologies named in the presentation

Python, Scikit-learn, Synthetic Data Vault (SDV), Pydbgen, SymPy, GANs, LLMs, Jupyter Notebook, and PyCharm.

The presentation's technology list does not prove that every item was implemented in the original submission or is used by this reconstructed app.

## Research gaps identified

1. Real-time adaptability to evolving and novel threats.
2. Interpretability and explainability of complex prediction models.

## Team

- **K. Manasa**
- M. Sahastra
- E. Shravan Kumar

**Project guide:** Mr. B. Avinash  
**Project coordinator:** Mrs. J. Bhargavi

## Next improvements

- Replace synthetic demo data with a documented, licensed public cybersecurity dataset.
- Add rigorous leakage-safe evaluation and report verified results.
- Add genuine screenshots from the running reconstructed app.
- Implement and evaluate synthetic-data or GenAI experiments only when actually built.


## Validation and dataset guidance

- [Dataset format and responsible-use guide](data/DATASET_GUIDE.md)
- [Local setup and validation checklist](docs/SETUP_AND_VALIDATION.md)
- [Basic automated tests](tests/test_pipeline.py)

Run the checks from the repository root:

```bash
python -m unittest discover -s tests -v
```

These tests are included but have not yet been executed in the user's environment. The built-in sample data remains synthetic and illustrative.


## Benchmark dataset workflows

- **NSL-KDD sample:** The repository includes a balanced 6,000-row sample (`data/nsl_kdd_sample.csv`). Run `python train_nsl_kdd.py` to train a Random Forest and produce a metrics report. GitHub Actions also runs this training workflow when its inputs change. This is a benchmark sample, not live traffic or production performance.
- **CICIDS2017:** A separate training script is available at [src/train_cicids2017.py](src/train_cicids2017.py). Follow [data/DATASET_GUIDE.md](data/DATASET_GUIDE.md) to obtain the full labeled network-flow CSV files from the Canadian Institute for Cybersecurity and train a model locally. The raw CICIDS2017 files and resulting model are not included because they must be downloaded and generated first.

The original college source code remains unavailable; this repository's source is a clearly labeled reconstruction. Generative AI features are not implemented. The previously deployed Streamlit URL is preserved, but current deployment availability and source linkage remain unverified.
