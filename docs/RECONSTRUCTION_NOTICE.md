# Reconstruction and implementation status

The original college source-code files were not available when this repository was prepared. The Python application, preprocessing utilities, Random Forest training pipeline, and notebook in this repository are a **new educational reconstruction** based on the broad project topic and presentation notes.

They must not be described as the exact original college implementation.

## What is implemented here

- Streamlit interface in `app.py`
- Synthetic demonstration data generator in `src/data_preprocessing.py`
- Numeric feature preparation and target validation
- Random Forest training and held-out evaluation in `src/model_training.py`
- A Jupyter notebook showing the same demo workflow
- CSV upload support for user-supplied labelled data

## Important limitations

- The built-in data is synthetic, not captured network traffic.
- No real-world cyberattack dataset is bundled.
- No trained model binary is committed; the demo trains when requested.
- No GenAI, GAN, LLM, or production intrusion-detection capability is implemented in this reconstruction.
- Metrics from the synthetic demo must not be presented as real-world performance.

## Run locally

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

For meaningful research results, select a documented public cybersecurity dataset, review its license, define a leakage-safe split, and report metrics from that dataset.
