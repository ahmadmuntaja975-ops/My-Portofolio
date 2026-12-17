"""Measure classifier calibration by confidence bin."""
import argparse
import json
from pathlib import Path
from collections import defaultdict


def analyze(rows, bins):
    buckets = defaultdict(list)
    for p, y in rows:
        if not 0 <= p <= 1 or y not in (0, 1) or bins < 1:
            raise ValueError("Invalid probability, outcome or bin count")
        buckets[min(int(p*bins), bins-1)].append((p, y))
    report, error = [], 0
    for index, group in sorted(buckets.items()):
        expected, actual = (sum(col)/len(group) for col in zip(*group))
        error += abs(expected-actual)*len(group)
        report.append(dict(bin=index, size=len(group), expected=expected, actual=actual))
    return dict(ece=error/len(rows), bins=report)


EXAMPLE = {'rows': [[0.25, 0], [0.75, 1]], 'bins': 2}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["ece"] == 0.25):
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
