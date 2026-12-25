# PhishLens — Offline Phishing Email Detector

An offline-first CLI tool that analyzes `.eml` files, raw text, and CSV datasets to detect phishing emails by combining deterministic security rules with a TF-IDF + Logistic Regression model.

## Team Members
* **Fatima** (`@ffatiimali77-cloud`)
* **Nawar** (`@nwarshafut-collab`)
* **Seba** (`@seba12275`)

## Quickstart
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python scripts/generate.py
python -m phishlens train
python -m phishlens evaluate --split test
python -m phishlens analyze --input data/sample.eml --out report/
python -m pytest -q
```

## Final Test Evaluation Results

| Model / Baseline | Precision | Recall | F1-Score |
| :--- | :---: | :---: | :---: |
| **Majority Baseline** | 0.00 | 0.00 | 0.00 |
| **Rules-Only Baseline** | 1.00 | 0.44 | 0.62 |
| **Combined (Rules + ML)** | **0.67** | **1.00** | **0.80** |

## Documentation
* [01. Requirements](docs/01-requirements.md)
* [02. Architecture](docs/02-architecture.md)
* [03. Data, Model & Error Analysis](docs/03-data-and-model.md)
* [04. Security](docs/04-security.md)
* [05. Testing](docs/05-testing.md)
* [06. CLI Reference](docs/06-cli.md)
* [07. Operations](docs/07-operations.md)
* [08. User Guide](docs/08-user-guide.md)
* [AI Usage Disclosure](docs/ai-usage.md)
* [ADR-0001: Key Architectural Decision](docs/adr/0001-key-decision.md)
* [Changelog](CHANGELOG.md)