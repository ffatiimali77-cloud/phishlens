# 05. Testing & Verification — PhishLens

## 1. Automated Test Suite (`pytest`)
All 9 unit and integration tests pass (`python -m pytest -q`), covering:
* **Email Parsing:** Extracting headers, plain text, HTML stripping, and URL parsing.
* **Rule Engine:** Triggering rules for IP-based URLs, URL shorteners, sender mismatch, and urgency cues.
* **ML & Scoring:** End-to-end training, model serialization (`joblib`), and combined risk scoring.
* **CLI Exit Codes:** Verifying exit code `0` for clean runs, `1` for phishing verdicts, and `2` for missing files.

## 2. Continuous Integration (CI)
GitHub Actions (`.github/workflows/ci.yml`) automatically installs dependencies and runs `pytest` on every push to `main`.