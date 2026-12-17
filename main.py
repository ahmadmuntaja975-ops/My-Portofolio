"""Rebalance labeled records through reproducible minority oversampling."""
import argparse
import json
from pathlib import Path
from collections import defaultdict
from random import Random


def analyze(records, seed):
    groups, rng = defaultdict(list), Random(seed)
    for row in records:
        groups[row[0]].append(row)
    target = max(map(len,groups.values()))
    balanced = list(records)
    for group in groups.values():
        balanced.extend(rng.choices(group,k=target-len(group)))
    rng.shuffle(balanced)
    return dict(added=len(balanced)-len(records), records=balanced)


EXAMPLE = {'records': [['x', 1], ['x', 2], ['y', 3]], 'seed': 3}


def self_test():
    output = analyze(**EXAMPLE)
    if not (len(output["records"]) == 4 and output["added"] == 1):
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
