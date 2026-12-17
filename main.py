"""Solve linear systems with exact rational row reduction and classify the solution set."""
import argparse
import json
from pathlib import Path
from fractions import Fraction


def analyze(matrix):
    a = [list(map(Fraction,row)) for row in matrix]
    n, pivots = len(a[0])-1, []
    for j in range(n):
        r = len(pivots)
        p = next((i for i in range(r,len(a)) if a[i][j]),None)
        if p is None:
            continue
        a[p],a[r] = a[r],a[p]
        a[r] = [x/a[r][j] for x in a[r]]
        for i in range(len(a)):
            if i != r:
                a[i] = [x-a[i][j]*y for x,y in zip(a[i],a[r])]
        pivots.append(j)
    bad = any(not any(row[:-1]) and row[-1] for row in a)
    status = "inconsistent" if bad else "unique" if len(pivots)==n else "infinite"
    return dict(status=status,pivots=pivots,rref=[list(map(str,r)) for r in a],
                solution=[str(r[-1]) for r in a[:n]] if status=="unique" else None)


EXAMPLE = {'matrix': [[2, 1, 5], [1, -1, 1]]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["solution"] == ["2","1"]):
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
