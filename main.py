"""Measure ordered event conversion and identify the largest drop-off."""
import argparse
import json
from pathlib import Path
def analyze(steps, sessions):
    counts = [0]*len(steps)
    for stream in sessions:
        i = 0
        for event in stream:
            if i < len(steps) and event == steps[i]:
                counts[i] += 1
                i += 1
    losses = [a-b for a,b in zip([len(sessions)]+counts,counts)]
    return dict(counts=counts, lost=losses, largest_loss_at=steps[losses.index(max(losses))])


EXAMPLE = {'steps': ['view', 'cart', 'buy'], 'sessions': [['view', 'cart', 'buy'], ['view', 'buy'], ['view']]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["counts"] == [3,1,1]):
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
