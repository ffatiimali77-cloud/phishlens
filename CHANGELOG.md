# Changelog — PhishLens

## - 2026-12-25
### Added
- Offline email parser (`parser.py`) supporting `.eml`, raw text (`stdin`), and CSV inputs.
- Deterministic security rule engine (`rules.py`) for IP URLs, shorteners, sender mismatch, and urgency cues.
- Hybrid TF-IDF + Logistic Regression classifier (`model.py`) and combined risk scorer (`scorer.py`).
- Automated test suite (`pytest`) and GitHub Actions CI workflow.
- Complete technical documentation suite under `docs/` and ADR-0001.