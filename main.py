"""Generate reproducible stratified cross-validation indices."""
import argparse
import json
from pathlib import Path
from collections import defaultdict
from random import Random


def analyze(labels, folds, seed):
    if not 2 <= folds <= len(labels):
        raise ValueError("Invalid fold count")
    groups, rng = defaultdict(list), Random(seed)
    for index, label in enumerate(labels):
        groups[label].append(index)
    ordered = []
    for indices in groups.values():
        rng.shuffle(indices)
        ordered.extend(indices)
    report = []
    for i in range(folds):
        test = set(ordered[i::folds])
        report.append(dict(test=sorted(test), train=sorted(set(ordered)-test)))
    return report


EXAMPLE = {'labels': ['x', 'x', 'x', 'y', 'y', 'y'], 'folds': 3, 'seed': 7}


def self_test():
    output = analyze(**EXAMPLE)
    if not (all(len(x["test"]) == 2 for x in output)):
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
