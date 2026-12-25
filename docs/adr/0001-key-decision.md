# ADR-0001: Hybrid Rule-Based + TF-IDF Logistic Regression Architecture

## Status
Accepted

## Context
PhishLens requires fast, offline, and explainable phishing detection without relying on heavy deep learning frameworks or external threat intelligence APIs.

## Decision
Combine deterministic heuristic rules (`rules.py`) with a lightweight `scikit-learn` TF-IDF + Logistic Regression classifier (`model.py`).

## Consequences
* **Pros:** Zero network dependency, sub-200ms execution time, high recall (`1.00` on test split), and clear human-readable explanations (triggered rules + top weighted tokens).
* **Cons:** Lower precision (`0.67`) on urgent legitimate emails compared to strict rules alone (`1.00`), requiring a `suspicious` middle tier for user review.