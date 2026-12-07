# Setup and validation checklist

## Run locally
From the repository root:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Run the basic automated checks
The checks use Python's built-in `unittest` framework:

```bash
python -m unittest discover -s tests -v
```

## Before publishing results
- [ ] Confirm the app starts locally.
- [ ] Test the built-in synthetic demo.
- [ ] Test a small, properly labelled CSV.
- [ ] Test missing target values and invalid CSV inputs.
- [ ] Record the real dataset source and licence before using it.
- [ ] Report test-set metrics only with the dataset, split method, and limitations.
- [ ] Do not call the demo a real-world cyberattack detection system.

This repository's code is a new educational reconstruction because the original college source files were unavailable. These checks have been added but have not been executed in the user's local environment.
