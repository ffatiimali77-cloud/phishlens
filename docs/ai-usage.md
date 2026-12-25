# AI Usage Disclosure — PhishLens

## 1. AI Tools Used
* **Claude & Gemini:** Assisted with project scaffolding, generating synthetic training/testing email templates (`scripts/generate.py`), writing unit tests (`pytest`), and structuring technical documentation.

## 2. Verification & Human Oversight
* All AI-generated code and heuristic rules were manually reviewed, executed locally, and verified using `pytest` and GitHub Actions CI.
* Evaluation metrics on `val` and `test` splits were computed deterministically by running the local Python pipeline without external intervention.