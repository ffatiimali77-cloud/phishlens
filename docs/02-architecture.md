# 02. Architecture
| File | Responsibility |
|---|---|
| `phishlens/core.py` | Input loading, email parsing, rules, verdict bands |
| `phishlens/ml.py` | Training, prediction, word contributions, score combination, evaluation |
| `phishlens/__main__.py` | Command line and JSON/CSV output |
| `scripts/generate.py` | Synthetic data |

Flow: input -> parse -> rules -> model -> combine -> report.

Combined score = max(rules, 80 x probability + 0.2 x rules).

Trust boundary: the email is untrusted data. It is parsed as text; links are never opened.

Tradeoffs: (1) `max` keeps a strong rule hit even if the model disagrees, but the model can raise false alarms. (2) A command line is simple to test but less friendly than a GUI.
