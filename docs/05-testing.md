# 05. Testing
Run `python -m pytest -q`: 10 tests.
They cover the URL rules, a benign link, the Reply-To rule, the sample .eml, a CSV with a malformed URL,
and a full analysis of .eml, CSV, text file and stdin with network calls blocked.

CI: `.github/workflows/ci.yml` runs the tests on push and pull request.
