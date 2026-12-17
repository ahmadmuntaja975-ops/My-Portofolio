"""Simulate exponential backoff with capped full jitter and a time budget."""
import argparse
import json
from pathlib import Path
from random import Random


def analyze(base, cap, attempts, budget, seed):
    if min(base,cap,attempts,budget)<0:
        raise ValueError("Negative parameter")
    rng, elapsed, timeline = Random(seed), 0, []
    bound = min(base,cap)
    for i in range(attempts):
        delay = rng.uniform(0,bound)
        if elapsed+delay > budget:
            break
        elapsed += delay
        timeline.append(dict(retry=i+1,wait=delay,at=elapsed))
        bound = min(cap,2*bound)
    return dict(attempts=timeline, elapsed=elapsed)


EXAMPLE = {'base': 1, 'cap': 8, 'attempts': 5, 'budget': 40, 'seed': 7}


def self_test():
    output = analyze(**EXAMPLE)
    if not (len(output["attempts"]) == 5 and output["elapsed"] <= 23):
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
