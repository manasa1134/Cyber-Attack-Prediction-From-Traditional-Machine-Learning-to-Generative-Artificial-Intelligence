# Model artifacts

The repository currently contains no trained binary model. The file cicids2017_random_forest.joblib is generated only after downloading the real CICIDS2017 CSV files and successfully running:

python src/train_cicids2017.py --data-dir data/raw --output-dir models

The same command writes cicids2017_metrics.json. Do not commit metrics or claim accuracy until they are produced by an actual run on the publisher dataset. Large model artifacts may be better stored as release assets or external artifact storage rather than Git history.
