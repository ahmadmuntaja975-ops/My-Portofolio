"""Measure additions and deletions by file in unified text diffs."""
import argparse
import json
from pathlib import Path
def analyze(patch):
    files, current, hunk = {}, None, False
    lines = patch.splitlines()
    for i,line in enumerate(lines):
        if line.startswith("--- ") and i+1<len(lines) and lines[i+1].startswith("+++ "):
            old = line[4:]
            new = lines[i+1][4:]
            current = files.setdefault(old if new=="/dev/null" else new,dict(added=0,removed=0))
            hunk = False
        elif line.startswith("@@"):
            hunk = True
        elif hunk and current and line[:1] in ("+","-"):
            current["added" if line[0]=="+" else "removed"] += 1
    return files


EXAMPLE = {'patch': '--- a/a.py\n+++ b/a.py\n@@ -1 +1,2 @@\n-old\n+new\n+line'}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["b/a.py"] == {"added":2,"removed":1}):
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
