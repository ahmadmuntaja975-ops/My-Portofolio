"""Inspect IEEE 754 binary32 fields and quantify rounding error."""
import argparse
import json
from pathlib import Path
import struct


def analyze(values):
    report = []
    for value in values:
        packed = struct.pack(">f",value)
        rounded, = struct.unpack(">f",packed)
        bits = int.from_bytes(packed,"big")
        exp,frac = (bits>>23)&255, bits&0x7fffff
        kind = "normal" if exp else "subnormal" if frac else "zero"
        report.append(dict(hex=packed.hex(),sign=bits>>31,exponent_bits=exp,
                           fraction_bits=frac,kind=kind,rounded=rounded,error=abs(value-rounded)))
    return report


EXAMPLE = {'values': [1.0, 0.1, -2.5, 0.0]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output[0]["hex"] == "3f800000" and output[1]["error"] > 0 and output[2]["sign"] == 1):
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
