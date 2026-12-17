"""Calculate Spearman correlation with average ranks for ties."""
import argparse
import json
from pathlib import Path
from statistics import correlation


def ranks(values):
    positions = {}
    for i,v in enumerate(sorted(values),1):
        positions.setdefault(v,[]).append(i)
    lookup = {v:sum(p)/len(p) for v,p in positions.items()}
    return [lookup[v] for v in values]


def analyze(pairs):
    a,b = map(ranks,zip(*pairs))
    return dict(rho=correlation(a,b), first=a, second=b)


EXAMPLE = {'pairs': [[1, 9], [2, 4], [2, 4], [3, 1]]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (abs(output["rho"]+1) < 1e-9):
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
