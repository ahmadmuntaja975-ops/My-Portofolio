"""Evaluate combinational gate networks and generate complete truth tables."""
import argparse
import json
from pathlib import Path
from itertools import product
from operator import and_, or_, xor


def analyze(inputs, gates):
    if len(inputs)>10 or len(set(inputs))!=len(inputs):
        raise ValueError("Use up to ten distinct inputs")
    ops = {"AND":and_, "OR":or_, "XOR":xor, "NOT":lambda x:1-x}
    table = []
    for bits in product((0,1),repeat=len(inputs)):
        row = dict(zip(inputs,bits))
        for key,op,*args in gates:
            if key in row:
                raise ValueError("Duplicate signal")
            row[key] = ops[op](*(row[x] for x in args))
        table.append(row)
    return table


EXAMPLE = {'inputs': ['a', 'b'], 'gates': [['sum', 'XOR', 'a', 'b'], ['carry', 'AND', 'a', 'b']]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output[-1]["carry"] == 1 and output[1]["sum"] == 1):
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
