
import csv
import json
import re
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.pipeline import make_pipeline

from .core import make, check, FIELDS

MODEL = Path("models/model.joblib")
URLS = r"https?://\S+"


def text_of(msg):
    return re.sub(URLS, " ", f"{msg['subject']} {msg['body']}")


def combine(rule_score, p):
    return round(max(rule_score, 100 * p * 0.8 + rule_score * 0.2))


def read_split(path):
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    msgs = [
        make(r["id"], *(r[k] for k in FIELDS[1:]))
        for r in rows
    ]

    return msgs, [int(r["label"]) for r in rows]


def train(data="data"):
    X, y = read_split(f"{data}/train.csv")

    model = make_pipeline(
        TfidfVectorizer(ngram_range=(1, 2)),
        LogisticRegression(max_iter=1000)
    )

    model.fit([text_of(m) for m in X], y)

    MODEL.parent.mkdir(exist_ok=True)
    joblib.dump(model, MODEL)


def predict(model, msg):
    """Probability of phishing and the words that pushed it up."""
    vec, clf = model[0], model[1]

    row = vec.transform([text_of(msg)])
    names = vec.get_feature_names_out()

    contrib = [
        (names[i], row[0, i] * clf.coef_[0, i])
        for i in row.indices
    ]

    words = [
        w for w, c in sorted(contrib, key=lambda x: -x[1])[:5]
        if c > 0
    ]

    return model.predict_proba([text_of(msg)])[0, 1], words


def evaluate(split="val", data="data"):
    """Positive = flagged (score >= 35). Use 'val' while tuning, 'test' once."""

    X, y = read_split(f"{data}/{split}.csv")
    model = joblib.load(MODEL)

    _, train_y = read_split(f"{data}/train.csv")
    majority = int(sum(train_y) * 2 > len(train_y))

    rules = [check(m)[0] for m in X]

    preds = {
        "majority": [majority] * len(y),
        "rules_only": [int(s >= 35) for s in rules],
        "combined": [
            int(combine(s, predict(model, m)[0]) >= 35)
            for s, m in zip(rules, X)
        ],
    }

    out = {
        k: classification_report(
            y,
            v,
            labels=[0, 1],
            target_names=["legit", "phishing"],
            output_dict=True,
            zero_division=0
        )
        for k, v in preds.items()
    }

    Path("models").mkdir(exist_ok=True)

    Path(f"models/metrics_{split}.json").write_text(
        json.dumps(out, indent=2)
    )

    for k, r in out.items():
        print(f"\n{k}")

        for label in ["legit", "phishing"]:
            metrics = r[label]

            print(
                f"{label:10} "
                f"precision={metrics['precision']:.2f} "
                f"recall={metrics['recall']:.2f} "
                f"f1={metrics['f1-score']:.2f}"
            )
def error_analysis(data="data"):
    X, y = read_split(f"{data}/test.csv")
    model = joblib.load(MODEL)
    results = []

    for msg, actual in zip(X, y):
        rule_score, _ = check(msg)
        probability, words = predict(model, msg)
        score = combine(rule_score, probability)
        predicted = int(score >= 35)

        if predicted != actual:
            results.append({
                "id": msg["id"],
                "subject": msg["subject"],
                "actual": actual,
                "predicted": predicted,
                "error": "False Negative" if actual == 1 else "False Positive",
                "score": score,
                "rules": check(msg)[1],
                "contributing_words": words
            })

    Path("report").mkdir(exist_ok=True)

    Path("report/error_analysis.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print("Total errors:", len(results))

    for item in results:
        print(item)