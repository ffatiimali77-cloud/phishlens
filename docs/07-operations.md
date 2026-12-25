# 07. Operations & Maintenance — PhishLens

## 1. Local Setup & Reproducibility
1. Create a virtual environment: `python -m venv .venv`
2. Activate it: `.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (Linux/macOS)
3. Install dependencies: `pip install -r requirements.txt`
4. Generate synthetic dataset: `python scripts/generate.py`
5. Train model artifact: `python -m phishlens train`

## 2. Model Retraining
To retrain on updated email samples, replace `data/train.csv` (keeping `text` and `label` columns) and re-run `python -m phishlens train` to overwrite `models/model.joblib`.