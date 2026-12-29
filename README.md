# PhishLens — Offline Phishing Email Detector

PhishLens is an offline-first CLI tool that analyzes `.eml` files, raw email text, and CSV datasets to detect phishing emails by combining deterministic security rules with a TF-IDF + Logistic Regression model.

## Team Members

- **Fatima** (`@ffatiimali77-cloud`)
- **Nawar** (`@nwarshafut-collab`)
- **Seba** (`@seba12275`)

## Features

- Analyze individual `.eml` email files.
- Analyze pasted email text.
- Analyze multiple emails using CSV files.
- Extract From, Reply-To, and Return-Path headers.
- Extract plain-text and HTML email content.
- Extract URLs and compare visible link text with actual targets.
- Detect suspicious patterns using explainable rules:
  - IP-based URLs
  - Punycode domains
  - Multiple subdomains
  - `@` symbols in URLs
  - URL shorteners
  - Reply-To and From mismatches
  - Link text mismatches
- Combine rule-based scores with Machine Learning predictions.
- Provide a verdict, risk score, triggered rules, and contributing words.
- Defang URLs in displayed evidence.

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

## Usage

Analyze an email:

```bash
python -m phishlens analyze --input data/sample.eml --out report/
```

Run tests:

```bash
python -m pytest -q
```

## Risk Score

| Score | Verdict |
|---|---|
| 0–34 | Likely safe |
| 35–69 | Suspicious |
| 70–100 | Phishing |

"Likely safe" does not guarantee that an email is safe.

## Final Test Evaluation Results

The combined model was evaluated on an untouched synthetic test set.

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Legitimate | 1.00 | 0.50 | 0.67 |
| Phishing | 0.67 | 1.00 | 0.80 |

Comparison using phishing F1-score:

| Method | F1-score |
|---|---:|
| Majority baseline | 0.00 |
| Rules only | 0.62 |
| Combined model | 0.80 |

The combined model achieved the highest phishing F1-score among the evaluated methods.

The test set produced 18 false positives and 0 false negatives. The false positives were associated with legitimate sign-in notification emails.

## Testing and Safety

- The project includes automated tests.
- Tests passed: 9/9.
- Tested analysis paths do not use socket connections or DNS lookups.
- Links are not opened or visited.
- HTML content is extracted as text rather than rendered as an interactive page.
- Attachments are not executed.

## Limitations

- The dataset is synthetic and template-based, so metrics do not reflect real-world email performance.
- Weights and thresholds are initial values and have not been fully tuned.
- Legitimate sign-in notifications may produce false positives.
- "Likely safe" is not a guarantee of safety.

## Documentation

- [01. Requirements](docs/01-requirements.md)
- [02. Architecture](docs/02-architecture.md)
- [03. Data, Model & Error Analysis](docs/03-data-and-model.md)
- [04. Security](docs/04-security.md)
- [05. Testing](docs/05