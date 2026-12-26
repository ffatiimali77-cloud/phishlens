# 01. Requirements
PhishLens is an offline command-line tool that helps a user review suspicious emails.

| ID | Requirement | Evidence |
|---|---|---|
| FR-01 | Input: .eml, pasted text (stdin), text file, CSV batch | `core.load`, `test_full_analyze_offline` |
| FR-02 | Read From, Reply-To, Return-Path, subject, body and links | `core.make`, `core._eml` |
| FR-03 | Rules: IP host, punycode, many subdomains, @ in URL, link mismatch, shortener, Reply-To mismatch | `core.check`, rule tests |
| FR-04 | TF-IDF + Logistic Regression, compared with rules-only and majority | `ml.evaluate` |
| FR-05 | Verdict (Phishing / Suspicious / Likely safe), score 0-100, fired rules, top words | `__main__.analyze` |

| ID | Quality requirement | Evidence |
|---|---|---|
| NFR-01 | No network connection or DNS lookup during analysis | tests block `connect` and `getaddrinfo` |
| NFR-02 | Same data on every generation (fixed seed) | `scripts/generate.py` |
| NFR-03 | Links in evidence are defanged; CSV cells are guarded against formulas | `core.defang`, `__main__.analyze` |

Out of scope: mail server integration, attachment analysis, GUI.
