# 03. Data, model and error analysis
## Data
432 synthetic emails from `scripts/generate.py` (seed 7): 24 templates x 18 names. Label 1 = phishing, 0 = legitimate.
Split by whole template: train 288, validation 72, test 72 (about 67/17/17). No real or private data.

## Model
TF-IDF (word unigrams and bigrams) + Logistic Regression. URLs are removed from the text before the model.
A message counts as flagged when the score is 35 or more.

## Test results (72 messages: 36 phishing, 36 legitimate)
| Method | Precision | Recall | F1 |
|---|---|---|---|
| Majority | 0.00 | 0.00 | 0.00 |
| Rules only | 1.00 | 0.44 | 0.62 |
| Rules + ML | 0.67 | 1.00 | 0.80 |

Per-class results are in `models/metrics_test.json`.

## Errors on the test set
False positives (Rules + ML): 18, all variants of one legitimate template, "Sign in notice".
Example ids 0-11-0, 0-11-1, 0-11-2: rule score 0, probability 0.64, final score 51.
Top words: "sign", "sign in". The model links sign-in wording with phishing.

False negatives (Rules + ML): none on this test set.

False negatives (rules only): 20, from two templates: "Storage" (12) and "Security alert" (8).
Example ids 1-11-0, 1-11-1, 1-7-4: the rule score stayed below 35.

## Limitations
The test set has only 4 templates, so the 18 errors are one mistake repeated, not 18 different ones.
Results on synthetic data do not show performance on real email.
