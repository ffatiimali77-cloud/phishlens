# PhishLens
Offline email review tool: rules plus TF-IDF and Logistic Regression.

    py -3.13 -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    python scripts/generate.py
    python -m phishlens train
    python -m phishlens evaluate --split val
    python -m phishlens analyze --input data/sample.eml --out report/
    python -m pytest -q

Score: 0-34 Likely safe, 35-69 Suspicious, 70-100 Phishing. "Likely safe" is not a guarantee.

## Limitations
Data is synthetic and template-based, so metrics do not reflect real email.
Weights and thresholds are initial values, not yet tuned on validation data.
