# Data directory

This repository contains a **6,000-row balanced sample from NSL-KDD** at `nsl_kdd_sample.csv`. It is a public benchmark sample (3,000 BENIGN and 3,000 ATTACK rows), not live network traffic and not data collected by the user's college. See [NSL-KDD dataset notes](NSL_KDD_DATASET.md) for source and attribution.

The Streamlit app generates a separate synthetic demonstration dataset at runtime by default. It does not automatically load the NSL-KDD sample; use `python train_nsl_kdd.py` for the offline benchmark training workflow.

The full CICIDS2017 dataset is not included. See [DATASET_GUIDE.md](DATASET_GUIDE.md) for publisher download instructions. Do not upload private or sensitive network logs. Always document dataset source, version, feature definitions, preprocessing, and evaluation split.
