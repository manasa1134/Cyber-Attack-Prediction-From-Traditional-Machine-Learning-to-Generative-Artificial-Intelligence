# NSL-KDD dataset sample

This repository includes a 6,000-row, class-balanced sample from the public NSL-KDD dataset, sourced from the public `neuralwired/NSL-KDD` GitHub mirror. The sample contains 3,000 BENIGN rows and 3,000 ATTACK rows. It is a sample of a benchmark dataset, not live network traffic and not a dataset collected by the user's college.

- Source mirror: https://github.com/neuralwired/NSL-KDD
- Dataset description and attribution: Tavallaee, M., Bagheri, E., Lu, W., & Ghorbani, A. (2009), "A detailed analysis of the KDD CUP 99 data set", IEEE CISDA.
- Original dataset information: https://www.unb.ca/cic/datasets/nsl.html
- Local file: `nsl_kdd_sample.csv`
- Target: `attack` (0 = BENIGN, 1 = ATTACK)
- `label` contains attack-family names and is excluded from model features to prevent target leakage.

The included sample is suitable for a reproducible educational benchmark. It is not representative of all modern networks, and reported scores must not be interpreted as production intrusion-detection performance. Check the upstream dataset terms and cite the original dataset paper when reusing it.
