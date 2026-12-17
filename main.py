"""Extract Python imports and aliases without executing the source."""
import argparse
import json
from pathlib import Path
import ast


def analyze(source):
    imports = []
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node,(ast.Import,ast.ImportFrom)):
            continue
        prefix = ""
        if isinstance(node,ast.ImportFrom):
            prefix = "."*node.level + (node.module+"." if node.module else "")
        for item in node.names:
            imports.append(dict(line=node.lineno, name=prefix+item.name, alias=item.asname))
    return sorted(imports,key=lambda r:r["line"])


EXAMPLE = {'source': 'import os as system\nfrom math import sqrt as root'}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output[1]["name"] == "math.sqrt" and output[0]["alias"] == "system"):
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
