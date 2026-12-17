"""Select a binary classification threshold using asymmetric error costs."""
import argparse
import json
from pathlib import Path
from itertools import groupby


def analyze(rows, fp, fn):
    if min(fp, fn) < 0 or any(y not in (0,1) for _, y in rows):
        raise ValueError("Invalid costs or labels")
    missed, false = sum(y for _, y in rows), 0
    curve = [dict(cutoff=None, cost=missed*fn)]
    for score, group in groupby(sorted(rows, reverse=True), key=lambda r:r[0]):
        for _, y in group:
            missed -= y
            false += 1-y
        curve.append(dict(cutoff=score, cost=missed*fn+false*fp))
    return dict(best=min(curve, key=lambda r:r["cost"]), curve=curve)


EXAMPLE = {'rows': [[0.2, 0], [0.4, 1], [0.7, 0], [0.9, 1]], 'fp': 1, 'fn': 5}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["best"]["cutoff"] == 0.4):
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
