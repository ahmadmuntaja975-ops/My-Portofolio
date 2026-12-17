"""Detect categorical dataset drift with Jensen-Shannon divergence."""
import argparse
import json
from pathlib import Path
from collections import Counter
from math import log2


def analyze(baseline, current):
    a, b = Counter(baseline), Counter(current)
    changes = {}
    for key in sorted(a.keys() | b.keys()):
        p, q = a[key]/len(baseline), b[key]/len(current)
        midpoint = (p+q)/2
        cost = sum(x*log2(x/midpoint)/2 for x in (p,q) if x)
        changes[key] = dict(delta=q-p, contribution=cost)
    return dict(bits=sum(x["contribution"] for x in changes.values()), categories=changes)


EXAMPLE = {'baseline': ['cat', 'cat'], 'current': ['dog', 'dog']}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["bits"] == 1):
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
