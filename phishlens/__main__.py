import argparse, csv, json, sys
from pathlib import Path
import joblib
from .core import load, check, verdict
from . import ml

def analyze(path, out):
    model = joblib.load(ml.MODEL) if ml.MODEL.exists() else None  # only load your own model
    if model is None:
        print("note: no trained model, using rules only", file=sys.stderr)
    results = []
    for msg in load(path):
        score, fired = check(msg)
        words = []
        if model is not None:
            p, words = ml.predict(model, msg)
            score = ml.combine(score, p)
        results.append(dict(id=msg["id"], verdict=verdict(score), score=score, rules=fired, words=words))
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    safe = lambda s: "'" + s if s.startswith(("=", "+", "-", "@")) else s  # CSV formula guard
    with (out / "results.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "verdict", "score", "rules", "words"])
        for r in results:
            w.writerow([safe(r["id"]), r["verdict"], r["score"],
                        safe("; ".join(f"{x['rule']}: {x['evidence']}" for x in r["rules"])),
                        safe(", ".join(r["words"]))])
    for r in results:
        print(f"{r['id']!r}: {r['verdict']} ({r['score']}/100) {[x['rule'] for x in r['rules']]}")
        if r["words"]:
            print(f"  words that raised the model score: {', '.join(r['words'])!r}")

def main():
    p = argparse.ArgumentParser(prog="phishlens")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("analyze")
    a.add_argument("--input", required=True)
    a.add_argument("--out", default="report")
    sub.add_parser("train")
    e = sub.add_parser("evaluate")
    e.add_argument("--split", choices=["val", "test"], default="val")
    args = p.parse_args()
    try:
        if args.cmd == "analyze": analyze(args.input, args.out)
        elif args.cmd == "train": ml.train()
        else: ml.evaluate(args.split)
    except (OSError, ValueError) as err:
        sys.exit(f"error: {err}")

if __name__ == "__main__":
    main()
