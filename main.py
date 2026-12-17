"""Reconstruct user sessions from timestamped events with an inactivity cutoff."""
import argparse
import json
from pathlib import Path
from collections import defaultdict


def analyze(events, gap):
    if gap < 0:
        raise ValueError("Negative cutoff")
    result = defaultdict(list)
    for user,t,event in sorted(events,key=lambda r:r[1]):
        sessions = result[user]
        if not sessions or t-sessions[-1]["end"] > gap:
            sessions.append(dict(start=t, end=t, events=[]))
        sessions[-1]["events"].append(event)
        sessions[-1]["end"] = t
    return result


EXAMPLE = {'events': [['a', 60, 'read'], ['a', 0, 'open'], ['a', 900, 'return']], 'gap': 120}


def self_test():
    output = analyze(**EXAMPLE)
    if not (len(output["a"]) == 2 and output["a"][0]["end"] == 60):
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
