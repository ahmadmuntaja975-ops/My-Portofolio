"""Sample a fixed number of records without replacement from an iterator."""
import argparse
import json
from pathlib import Path
from random import Random


def analyze(records, k, seed):
    if k < 0:
        raise ValueError("Negative sample size")
    rng, sample, seen = Random(seed), [], 0
    for seen, record in enumerate(records,1):
        if seen <= k:
            sample.append(record)
        else:
            index = rng.randrange(seen)
            if index < k:
                sample[index] = record
    return dict(sample=sample, seen=seen)


EXAMPLE = {'records': [1, 2, 3, 4, 5, 6, 7, 8], 'k': 3, 'seed': 5}


def self_test():
    output = analyze(**EXAMPLE)
    if not (len(set(output["sample"])) == 3 and output["seen"] == 8):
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
