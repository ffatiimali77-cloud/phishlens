# 08. User guide
```
python -m phishlens analyze --input data/sample.eml --out report/
echo Verify your account at http://192.0.2.7 | python -m phishlens analyze --input -
```
Verdicts: 70-100 Phishing, 35-69 Suspicious, 0-34 Likely safe.

Read the fired rules and words, not only the score. "Likely safe" is not a guarantee.
Pasted text has no headers, so the Reply-To rule cannot run on it.
