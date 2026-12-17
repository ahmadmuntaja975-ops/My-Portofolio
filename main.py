"""Interpolate missing time series readings while retaining an imputation log."""
import argparse
import json
from pathlib import Path
from bisect import bisect_left


def analyze(samples):
    times = [t for t,v in samples]
    if times != sorted(set(times)):
        raise ValueError("Times must be strictly increasing")
    known = [(t,v) for t,v in samples if v is not None]
    if not known:
        raise ValueError("At least one reading is required")
    anchors = [t for t,v in known]
    values, changed = [], []
    for t,v in samples:
        if v is None:
            i = bisect_left(anchors,t)
            a,x = known[max(0,i-1)]
            b,y = known[min(i,len(known)-1)]
            v = x if a == b else x+(y-x)*(t-a)/(b-a)
            changed.append(t)
        values.append(v)
    return dict(values=values, imputed_at=changed)


EXAMPLE = {'samples': [[0, 2], [1, None], [3, 8], [5, None]]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["values"] == [2,4,8,8]):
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
