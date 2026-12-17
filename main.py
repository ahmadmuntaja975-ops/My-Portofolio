"""Compute exact sums and tail probabilities for mixed dice using convolution."""
import argparse
import json
from pathlib import Path
from collections import Counter
from fractions import Fraction


def analyze(sides, threshold):
    ways = Counter({0:1})
    for die in sides:
        if die < 1:
            raise ValueError("Invalid die")
        updated = Counter()
        for value,count in ways.items():
            for face in range(1,die+1):
                updated[value+face] += count
        ways = updated
    hits = sum(n for v,n in ways.items() if v>=threshold)
    return dict(ways=ways, tail=str(Fraction(hits,sum(ways.values()))))


EXAMPLE = {'sides': [6, 6], 'threshold': 7}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["ways"][7] == 6 and output["tail"] == "7/12"):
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
