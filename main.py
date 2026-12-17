"""Fuse ranked search results with reciprocal rank fusion."""
import argparse
import json
from pathlib import Path
from collections import Counter


def analyze(rankings, k):
    if k < 0:
        raise ValueError("Invalid smoothing")
    scores, votes = Counter(), Counter()
    for ranking in rankings:
        for i, doc in enumerate(dict.fromkeys(ranking), 1):
            scores[doc] += 1/(k+i)
            votes[doc] += 1
    return [dict(document=d, score=s, sources=votes[d]) for d,s in scores.most_common()]


EXAMPLE = {'rankings': [['a', 'b', 'c'], ['b', 'd']], 'k': 60}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output[0]["document"] == "b"):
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
