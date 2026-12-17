"""Rank flaky test histories by how often outcomes change."""
import argparse
import json
from pathlib import Path
def analyze(history):
    report = []
    for name,trace in history.items():
        if not trace or set(trace)-set("PF"):
            raise ValueError(name)
        flips = sum(a != b for a,b in zip(trace,trace[1:]))
        report.append(dict(test=name, change_rate=flips/max(1,len(trace)-1),
                           pass_rate=trace.count("P")/len(trace),
                           fail_streak=len(trace)-len(trace.rstrip("F"))))
    return sorted(report,key=lambda r:-r["change_rate"])


EXAMPLE = {'history': {'parser': 'PPFF', 'ui': 'PFPF', 'model': 'PPP'}}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output[0]["test"] == "ui" and output[1]["fail_streak"] == 2):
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
