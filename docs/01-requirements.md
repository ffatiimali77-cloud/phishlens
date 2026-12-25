# 01. Requirements Specification — PhishLens

## 1. Project Overview
**PhishLens** is an offline-first CLI tool designed to detect phishing emails by combining deterministic security rules with a lightweight machine learning model (TF-IDF + Logistic Regression). It processes raw `.eml` files, pasted email text, or CSV datasets without making any external network requests.

## 2. Functional Requirements (FR)

| ID | Requirement | Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-01** | **Input Parsing** | Support parsing single `.eml` files, raw text via stdin, and batch CSV files offline. | Must Have |
| **FR-02** | **Header & Link Extraction** | Extract `From`, `Reply-To`, `Return-Path`, `Subject`, `Date`, body text, and all embedded URLs/domains safely. | Must Have |
| **FR-03** | **Deterministic Rule Engine** | Evaluate emails against static heuristic rules (IP-based URLs, URL shorteners, sender mismatch, urgency keywords). | Must Have |
| **FR-04** | **ML Scoring Engine** | Score email content using a trained TF-IDF + Logistic Regression classifier (`phish_prob`). | Must Have |
| **FR-05** | **Combined Verdict** | Merge rule points and ML probability into a final score (`0–100`) and verdict (`benign`, `suspicious`, `phishing`). | Must Have |
| **FR-06** | **Explainable Output** | Output triggered rules, top contributing ML tokens, extracted URLs, and suggested safety actions. | Must Have |
| **FR-07** | **Evaluation & Reporting** | Compute Precision, Recall, F1-score, ROC-AUC, PR-AUC, and confusion matrix on `val` and `test` splits. | Must Have |

## 3. Non-Functional Requirements (NFR)

| ID | Category | Requirement | Target Metric |
| :--- | :--- | :--- | :--- |
| **NFR-01** | **Security & Privacy** | Strictly offline execution; zero HTTP requests, DNS lookups, or link fetching. | 0 network calls |
| **NFR-02** | **Performance** | Fast single-email analysis suitable for CLI workflows. | < 200 ms per email |
| **NFR-03** | **Reproducibility** | Deterministic data splits and fixed random seeds for model training. | 100% reproducible |
| **NFR-04** | **Usability** | Clear JSON and human-readable CLI output with proper exit codes. | Exit codes 0, 1, 2 |
| **NFR-05** | **Maintainability** | Modular codebase with automated unit tests and CI checks. | All pytest checks pass |

## 4. Out of Scope
* Live email server integration (IMAP/SMTP).
* Active sandboxing, attachment execution, or live URL reputation APIs.
* GUI or web dashboard interface.