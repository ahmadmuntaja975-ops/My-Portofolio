"""Highlight branching hotspots in Python functions using static syntax trees."""
import argparse
import json
from pathlib import Path
import ast


def analyze(source):
    report = []
    for fn in ast.walk(ast.parse(source)):
        if isinstance(fn,(ast.FunctionDef,ast.AsyncFunctionDef)):
            score = 1
            for node in ast.walk(fn):
                if isinstance(node,(ast.If,ast.For,ast.While,ast.IfExp,ast.ExceptHandler)):
                    score += 1
                elif isinstance(node,ast.BoolOp):
                    score += len(node.values)-1
            report.append(dict(function=fn.name, line=fn.lineno, score=score))
    return sorted(report,key=lambda r:-r["score"])


EXAMPLE = {'source': 'def classify(x):\n    if x and x > 3:\n        return 1\n    return 0'}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output[0]["score"] == 3):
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
