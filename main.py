"""Summarize endpoint performance and error rates from request traces."""
import argparse
import json
from pathlib import Path
from collections import defaultdict
from math import ceil


def analyze(rows):
    routes, report = defaultdict(list), {}
    for route,ms,status in rows:
        routes[route].append((ms,status))
    for route,events in routes.items():
        values = sorted(ms for ms,_ in events)
        n = len(values)
        report[route] = {f"p{p}":values[ceil(n*p/100)-1] for p in (50,95,99)}
        report[route].update(count=n, errors=sum(s>=400 for _,s in events)/n)
    return report


EXAMPLE = {'rows': [['/api', 15, 200], ['/api', 70, 500], ['/home', 5, 200]]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["/api"]["p95"] == 70 and output["/api"]["errors"] == 0.5):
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
