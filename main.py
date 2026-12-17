"""Trace logical and arithmetic shifts in fixed-width two’s complement registers."""
import argparse
import json
from pathlib import Path
def analyze(value, width, shift):
    if not 0<=shift<width<=64:
        raise ValueError("Invalid width or shift")
    mask = (1<<width)-1

    def view(v):
        u = v & mask
        signed = u-(1<<width) if u>>(width-1) else u
        return dict(binary=format(u,f"0{width}b"),signed=signed,unsigned=u)

    initial = view(value)
    return dict(initial=initial, left=view(value<<shift),
                logical_right=view(initial["unsigned"]>>shift),
                arithmetic_right=view(initial["signed"]>>shift))


EXAMPLE = {'value': -8, 'width': 8, 'shift': 2}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["arithmetic_right"]["signed"] == -2 and output["logical_right"]["unsigned"] == 62):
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
