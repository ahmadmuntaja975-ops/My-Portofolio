"""Update discrete hypothesis probabilities as evidence arrives."""
import argparse
import json
from pathlib import Path
def analyze(prior, likelihoods):
    history = []
    for row in [prior,*likelihoods]:
        if len(row)!=len(prior) or any(not 0<=v<=1 for v in row):
            raise ValueError("Check dimensions or probabilities")
        weights = [x*y for x,y in zip(history[-1],row)] if history else row
        total = sum(weights)
        if not total:
            raise ValueError("Impossible evidence")
        history.append([v/total for v in weights])
    return dict(posterior=history[-1], history=history)


EXAMPLE = {'prior': [0.5, 0.5], 'likelihoods': [[0.8, 0.2], [0.5, 0.5]]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["posterior"] == [0.8,0.2]):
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
