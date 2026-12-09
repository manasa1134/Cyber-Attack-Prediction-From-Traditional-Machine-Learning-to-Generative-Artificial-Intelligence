# Model artifacts

## NSL-KDD benchmark

The NSL-KDD training workflow creates:
- `nsl_kdd_random_forest.joblib`
- `training_metrics.json`

These are generated from the bundled, balanced 6,000-row NSL-KDD sample by running:

```bash
python train_nsl_kdd.py
```

GitHub Actions runs the same training command when the sample, training script, or workflow changes. The generated model is force-added by that workflow because `*.joblib` files are ignored by the repository's general `.gitignore` rule. Treat its metrics as benchmark-sample results only, not production performance.

## CICIDS2017

The separate `cicids2017_random_forest.joblib` and `cicids2017_metrics.json` files are generated only after downloading the publisher dataset and successfully running:

```bash
python src/train_cicids2017.py --data-dir data/raw --output-dir models
```

Do not claim CICIDS2017 results until this command has actually completed. Large artifacts may be better stored as release assets or external artifact storage rather than Git history.
