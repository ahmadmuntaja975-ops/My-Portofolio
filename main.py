"""Aggregate records into a two-dimensional pivot table with row totals."""
import argparse
import json
from pathlib import Path
from collections import Counter


def analyze(records):
    sums = Counter()
    for r,c,v in records:
        sums[r,c] += v
    rows = sorted({r for r,c in sums})
    cols = sorted({c for r,c in sums})
    matrix = [[sums[r,c] for c in cols] for r in rows]
    return dict(rows=rows, columns=cols, matrix=matrix, totals=list(map(sum,matrix)))


EXAMPLE = {'records': [['Mon', 'A', 2], ['Mon', 'A', 5], ['Tue', 'B', 4]]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["matrix"] == [[7,0],[0,4]]):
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
