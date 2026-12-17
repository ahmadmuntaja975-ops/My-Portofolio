"""Compute user retention relative to each user’s first active period."""
import argparse
import json
from pathlib import Path
from collections import defaultdict


def analyze(events):
    active, cohorts = defaultdict(set), defaultdict(list)
    last = max(t for _,t in events)
    for user,t in events:
        active[user].add(t)
    for periods in active.values():
        cohorts[min(periods)].append(periods)
    return {str(t): [sum(i in p for p in group)/len(group) if i<=last else None
                     for i in range(t,t+last-min(cohorts)+1)] for t,group in cohorts.items()}


EXAMPLE = {'events': [['a', 1], ['a', 2], ['b', 1], ['c', 2]]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["1"] == [1,0.5]):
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
