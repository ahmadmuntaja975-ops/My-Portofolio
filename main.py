"""Train a linear perceptron and inspect convergence by epoch."""
import argparse
import json
from pathlib import Path
def analyze(rows, epochs):
    weights, bias, errors = [0]*len(rows[0][0]), 0, []
    for _ in range(epochs):
        mistakes = 0
        for x, y in rows:
            if y not in (-1,1) or len(x) != len(weights):
                raise ValueError("Invalid training row")
            if y*(sum(a*b for a,b in zip(x,weights))+bias) <= 0:
                weights = [w+y*v for w,v in zip(weights,x)]
                bias += y
                mistakes += 1
        errors.append(mistakes)
        if mistakes == 0:
            break
    return dict(weights=weights, bias=bias, errors=errors, converged=errors[-1]==0)


EXAMPLE = {'rows': [[[-2], -1], [[1], 1], [[2], 1]], 'epochs': 10}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["converged"] and output["weights"][0] > 0):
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
