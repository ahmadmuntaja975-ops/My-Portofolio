"""Infer a tabular schema and flag mixed types or missing fields."""
import argparse
import json
from pathlib import Path
from collections import Counter


def analyze(rows):
    summary = {}
    for key in sorted(set().union(*rows)):
        types = Counter(type(r[key]).__name__ for r in rows if r.get(key) is not None)
        summary[key] = dict(types=types, mixed=len(types)>1, missing=len(rows)-sum(types.values()))
    return summary


EXAMPLE = {'rows': [{'id': 1, 'city': 'Lahore'}, {'id': '2'}]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["id"]["mixed"] and output["city"]["missing"] == 1):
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
