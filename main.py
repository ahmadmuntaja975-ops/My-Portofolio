"""Build nested Markdown outlines and detect skipped heading levels."""
import argparse
import json
from pathlib import Path
import re


def analyze(text):
    outline, stack, warnings, fenced = [], [], [], False
    for i,line in enumerate(text.splitlines(),1):
        if line.strip().startswith(chr(96)*3):
            fenced = not fenced
            continue
        m = re.match(r"^(#{1,6})\s+(.+)",line)
        if not m or fenced:
            continue
        level = len(m[1])
        while stack and stack[-1]["level"] >= level:
            stack.pop()
        if level > (stack[-1]["level"] if stack else 0)+1:
            warnings.append(i)
        item = dict(level=level,title=m[2],children=[])
        (stack[-1]["children"] if stack else outline).append(item)
        stack.append(item)
    return dict(outline=outline, skipped=warnings)


EXAMPLE = {'text': '# Report\n### Design\n## Results'}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["skipped"] == [2] and len(output["outline"][0]["children"]) == 2):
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
