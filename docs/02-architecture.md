# 02. System Architecture — PhishLens

## 1. Architectural Pattern
**PhishLens** follows a modular, offline-first **Pipeline Architecture** implemented in Python. Every email passes through sequential stages without triggering any network activity.

## 2. Data Flow Pipeline
1. **Input:** `.eml` file, raw text (`stdin`), or CSV dataset.
2. **Email Parser (`parser.py`):** Extracts headers (`From`, `Reply-To`, `Subject`), cleans HTML body text, and extracts URLs safely.
3. **Rule Engine (`rules.py`):** Checks static security rules (IP URLs, shorteners, sender mismatch, urgency words).
4. **ML Classifier (`model.py`):** Scores text using TF-IDF + Logistic Regression (`phish_prob`).
5. **Decision Combiner (`scorer.py`):** Blends rule points and ML score into a `0–100` risk score and final verdict (`benign`, `suspicious`, `phishing`).
## 3. Module Responsibilities

| Module | Responsibility |
| :--- | :--- |
| `phishlens/parser.py` | Parses `.eml` files and raw text safely using Python's `email` library. |
| `phishlens/rules.py` | Evaluates deterministic security heuristics and returns triggered rule IDs. |
| `phishlens/model.py` | Handles TF-IDF feature extraction, Logistic Regression training, and inference. |
| `phishlens/scorer.py` | Blends rule scores with ML probabilities into an interpretable final verdict. |
| `phishlens/evaluate.py` | Runs offline benchmarks comparing `majority`, `rules_only`, and `combined` models. |
| `phishlens/cli.py` | Provides the CLI commands (`analyze`, `batch`, `train`, `evaluate`). |