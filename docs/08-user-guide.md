# 08. User Guide — PhishLens

## 1. Scanning a Single Email (`.eml`)
Run the `analyze` command pointing to any saved email file:
```bash
python -m phishlens analyze path/to/email.eml
```
The output displays the **Risk Score (0–100)**, **Verdict** (`benign`, `suspicious`, or `phishing`), **Triggered Rules**, **Top ML Indicators**, and **Extracted URLs**.

## 2. Scanning Pasted Text
You can pipe raw email text directly into PhishLens:
```bash
echo "Urgent: Verify your bank account at http://192.168.1" | python -m phishlens analyze -
```

## 3. Interpreting Verdicts
* **Benign (0–29):** No significant phishing indicators found.
* **Suspicious (30–64):** Mixed signals; verify the sender via a secondary channel before clicking links.
* **Phishing (65–100):** High-confidence phishing attempt; do not interact with links or attachments.