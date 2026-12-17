"""Find group leakage across training and test partitions."""
import argparse
import json
from pathlib import Path
from collections import defaultdict


def analyze(splits):
    owners = defaultdict(set)
    for split, groups in splits.items():
        for group in groups:
            owners[group].add(split)
    leaks = {k: sorted(v) for k, v in owners.items() if len(v)>1}
    return dict(leaks=leaks, unique_groups=len(owners), clean=not leaks,
                affected_fraction=len(leaks)/max(1,len(owners)))


EXAMPLE = {'splits': {'train': ['p1', 'p2', 'p2'], 'test': ['p2', 'p3'], 'validation': ['p4']}}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["leaks"] == {"p2":["test","train"]}):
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
