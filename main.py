"""Compare API field contracts and flag potentially breaking changes."""
import argparse
import json
from pathlib import Path
def analyze(old, new):
    review, optional = [], []
    for key in sorted(old.keys() | new.keys()):
        if key not in new:
            review.append([key,"removed"])
        elif key not in old:
            if new[key][1]:
                review.append([key,"new required field"])
            else:
                optional.append(key)
        elif old[key] != new[key]:
            review.append([key,"type or required flag changed"])
    return dict(review=review, optional_additions=optional)


EXAMPLE = {'old': {'id': ['int', True], 'bio': ['str', False]}, 'new': {'id': ['str', True], 'tag': ['str', False]}}


def self_test():
    output = analyze(**EXAMPLE)
    if not (len(output["review"]) == 2 and output["optional_additions"] == ["tag"]):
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
