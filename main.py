"""Produce a recursive change log between two JSON documents."""
import argparse
import json
from pathlib import Path
def analyze(before, after):
    changes = []

    def walk(a, b, path):
        if type(a) is type(b) and isinstance(a, (dict,list)):
            if isinstance(a, list):
                a, b = dict(enumerate(a)), dict(enumerate(b))
            for key in sorted(a.keys() | b.keys()):
                child = path + "/" + str(key).replace("~","~0").replace("/","~1")
                if key not in a:
                    changes.append(dict(path=child, added=b[key]))
                elif key not in b:
                    changes.append(dict(path=child, removed=a[key]))
                else:
                    walk(a[key], b[key], child)
        elif type(a) is not type(b) or a != b:
            changes.append(dict(path=path, before=a, after=b))

    walk(before, after, "")
    return changes


EXAMPLE = {'before': {'a/b': [1, 2], 'old': 4}, 'after': {'a/b': [1, 9], 'new': 5}}


def self_test():
    output = analyze(**EXAMPLE)
    if not (len(output) == 3 and output[0]["path"] == "/a~1b/1"):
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
