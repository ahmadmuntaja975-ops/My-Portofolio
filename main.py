"""Read integer fields from a hex byte stream under two byte orders."""
import argparse
import json
from pathlib import Path
def analyze(hex_bytes, width):
    data = bytes.fromhex(hex_bytes)
    if width not in (1,2,4,8) or len(data)%width:
        raise ValueError("Expected complete 1, 2, 4 or 8 byte fields")
    fields = []
    for i in range(0,len(data),width):
        block = data[i:i+width]
        field = dict(offset=i,hex=block.hex())
        for order in ("little","big"):
            field[order] = dict(signed=int.from_bytes(block,order,signed=True),
                                unsigned=int.from_bytes(block,order))
        fields.append(field)
    return fields


EXAMPLE = {'hex_bytes': '01 02 FF FE', 'width': 2}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output[1]["big"]["signed"] == -2 and output[0]["little"]["unsigned"] == 513):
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
