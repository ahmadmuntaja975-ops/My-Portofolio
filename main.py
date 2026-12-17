"""Evaluate multi-class predictions with per-class F1 scores."""
import argparse
import json
from pathlib import Path
from collections import Counter


def analyze(pairs):
    counts = Counter(map(tuple, pairs))
    actual, predicted = map(Counter, zip(*pairs))
    report = {}
    for key in sorted(actual.keys() | predicted.keys()):
        hits = counts[key, key]
        report[key] = dict(precision=hits/max(1,predicted[key]), recall=hits/max(1,actual[key]),
                           f1=2*hits/(actual[key]+predicted[key]), support=actual[key])
    return dict(labels=report, macro_f1=sum(v["f1"] for v in report.values())/len(report))


EXAMPLE = {'pairs': [['cat', 'cat'], ['cat', 'dog'], ['dog', 'dog']]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (abs(output["macro_f1"]-2/3) < 1e-9):
        raise AssertionError(output)
    print("Reference case passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Input JSON file")
    parser.add_argument("--test", action="store_true", help="Check reference case")
    parser.add_argument("--example", action="store_true", help="Print example input")
    args = parser.parse_args()
    if args.test:
        return self_test()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else EXAMPLE
        value = data if args.example else analyze(**data)
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
