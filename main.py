"""Turn conventional commit messages into grouped release notes with a proposed version."""
import argparse
import json
from pathlib import Path
import re


def analyze(version, commits):
    major,minor,patch = map(int,version.split("."))
    groups = {}
    for msg in commits:
        match = re.fullmatch(r"(\w+)(?:\([^)]*\))?(!)?:\s*(.+)",msg)
        category = ("breaking" if match[2] else match[1]) if match else "other"
        groups.setdefault(category,[]).append(match[3] if match else msg)
    if "breaking" in groups:
        major,minor,patch = major+1,0,0
    elif "feat" in groups:
        minor,patch = minor+1,0
    elif commits:
        patch += 1
    return dict(version=f"{major}.{minor}.{patch}", notes=groups)


EXAMPLE = {'version': '1.4.2', 'commits': ['feat(ui): add tabs', 'fix: restore export']}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["version"] == "1.5.0"):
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
