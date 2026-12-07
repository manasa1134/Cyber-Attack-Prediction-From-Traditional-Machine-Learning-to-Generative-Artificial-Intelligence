# CICIDS2017 real dataset — acquisition and use

## Publisher source
Canadian Institute for Cybersecurity, University of New Brunswick:
https://www.unb.ca/cic/datasets/ids-2017.html

CICIDS2017 provides labeled network-flow records for intrusion-detection research. Download the machine-learning CSV package from the official page, extract the CSV files, and place them under data/raw/.

## Local folder
data/raw/
  Monday-WorkingHours.pcap_ISCX.csv
  Tuesday-WorkingHours.pcap_ISCX.csv
  Wednesday-workingHours.pcap_ISCX.csv
  ... remaining publisher CSVs

The dataset is not stored in this repository. It is a large external research dataset; retrieve it from the publisher and comply with its usage and citation requirements.

## Train and create the model artifact
Install dependencies, then run:
python -m pip install -r requirements.txt
python src/train_cicids2017.py --data-dir data/raw --output-dir models

For a quicker development run, use a stratified sample:
python src/train_cicids2017.py --data-dir data/raw --output-dir models --sample-frac 0.2

A successful run creates:
- models/cicids2017_random_forest.joblib
- models/cicids2017_metrics.json

These generated outputs are not present until the real dataset is downloaded and training is executed. Never describe a model as trained before this command succeeds.

## Target mapping
BENIGN = 0. Every other non-empty Label value = 1 (attack). The model uses numeric features only and imputes missing values using training data.

## Research citation
Iman Sharafaldin, Arash Habibi Lashkari, and Ali A. Ghorbani, “Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization,” 4th International Conference on Information Systems Security and Privacy (ICISSP), 2018.
