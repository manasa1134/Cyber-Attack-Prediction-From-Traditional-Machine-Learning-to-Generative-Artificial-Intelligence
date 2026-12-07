# Dataset guide

## Current repository status
No real network-traffic dataset is included. The Streamlit app and notebook generate a clearly labelled synthetic demonstration dataset at runtime.

## Expected uploaded CSV format
For the current app, upload a CSV containing:
- One target/label column (default name: `label`; selectable in the app).
- At least one numeric feature column.
- At least 20 labelled rows.
- At least two distinct target classes (for example, `normal` and `attack`).

Rows with missing target values are removed. Numeric feature columns are used; missing/infinite numeric values are replaced during preprocessing. Categorical feature columns are currently ignored, so encode them before upload if they are needed.

## Before using a public dataset
1. Read the dataset licence and permitted-use terms.
2. Record the dataset name, publisher, download URL, version/date, and citation.
3. Record the target-column meaning and class mapping.
4. Check for missing values, duplicates, class imbalance, leakage, and personally identifiable information.
5. Keep the raw dataset out of Git if its licence, size, or privacy terms do not allow redistribution. Add a small, legally shareable sample only when permitted.

**Important:** Synthetic demo results are not evidence of real-world intrusion-detection performance. Do not present them as production accuracy.
