"""Project a probability distribution through a finite Markov chain."""
import argparse
import json
from pathlib import Path
from math import isclose


def analyze(transition, start, steps):
    n = len(start)
    if len(transition)!=n or any(len(r)!=n or min(r)<0 or not isclose(sum(r),1)
                                 for r in [start,*transition]):
        raise ValueError("Invalid distribution")
    states = [start]
    for _ in range(steps):
        states.append([sum(a*b for a,b in zip(states[-1],col)) for col in zip(*transition)])
    return states


EXAMPLE = {'transition': [[0.8, 0.2], [0.5, 0.5]], 'start': [1, 0], 'steps': 2}


def self_test():
    output = analyze(**EXAMPLE)
    if not (abs(output[-1][0]-0.74) < 1e-9):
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
