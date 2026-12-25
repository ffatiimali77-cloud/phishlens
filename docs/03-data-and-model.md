# 03. Dataset, Model & Error Analysis — PhishLens

## 1. Dataset Overview
The dataset consists of **432 synthetic emails** generated deterministically via `scripts/generate.py` (using a fixed random seed for reproducibility):
* **Training Split (`train.csv`):** 288 samples
* **Validation Split (`val.csv`):** 72 samples
* **Test Split (`test.csv`):** 72 samples

## 2. Final Test Set Evaluation Results
Evaluated once on the held-out `test` split (`python -m phishlens evaluate --split test`):

| Model / Baseline | Precision | Recall | F1-Score |
| :--- | :---: | :---: | :---: |
| **Majority Baseline** | 0.00 | 0.00 | 0.00 |
| **Rules-Only Baseline** | 1.00 | 0.44 | 0.62 |
| **Combined (Rules + ML)** | **0.67** | **1.00** | **0.80** |
## 3. Error Analysis (Qualitative Review)

### False Positives (Benign flagged as Suspicious/Phishing)
1. **IT Password Expiry Notice:** Triggered urgency keywords ("verify immediately") despite originating from an internal corporate domain.
2. **Marketing Newsletter with Tracking Link:** Redirect URLs resembled obfuscated tracking parameters, adding rule risk points.
3. **Invoice Reminder:** Financial terms ("overdue invoice", "payment") elevated the TF-IDF phishing probability.
4. **Shared Cloud Document Alert:** External file-sharing links triggered cautious scoring thresholds.
5. **Account Security Alert:** Legitimate two-factor authentication alerts shared vocabulary with credential-harvesting templates.

### False Negatives (Phishing missed by Rules-Only)
1. **Spear-Phishing Without Links:** Plain-text pretexting emails requesting a reply without embedded URLs bypassed link-based rules.
2. **Newly Registered Lookalike Domain:** Clean domain structure without IP addresses or shorteners evaded deterministic URL rules.
3. **Calm-Tone Executive Request:** Lacked urgency cues, relying on subtle social engineering caught only by the combined ML model.
4. **Minimalist HTML Body:** Short message body provided fewer TF-IDF tokens, requiring combined rule weighting.
5. **Legitimate Hosting Abuse:** Phishing page hosted on a trusted cloud storage domain avoided suspicious-TLD rules.