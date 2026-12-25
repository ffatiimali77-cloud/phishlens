# 06. CLI Reference — PhishLens

## 1. Available Commands

| Command | Description | Example |
| :--- | :--- | :--- |
| `analyze` | Scan a single `.eml` file or raw text | `python -m phishlens analyze sample.eml` |
| `batch` | Scan multiple emails from a CSV file | `python -m phishlens batch data/test.csv` |
| `train` | Train TF-IDF + Logistic Regression model | `python -m phishlens train` |
| `evaluate` | Evaluate baselines on `val` or `test` split | `python -m phishlens evaluate --split test` |

## 2. Exit Codes
* `0`: Analysis completed (`benign` or `suspicious`) or command succeeded.
* `1`: High-confidence `phishing` verdict detected.
* `2`: Invalid arguments, missing input file, or corrupted data.