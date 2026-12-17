"""Translate virtual addresses with a page table and identify unmapped pages."""
import argparse
import json
from pathlib import Path
def analyze(size, table, addresses):
    if size<=0 or any(a<0 for a in addresses):
        raise ValueError("Invalid address or page size")
    trace = []
    for address in addresses:
        page,offset = divmod(address,size)
        frame = table.get(str(page))
        trace.append(dict(virtual=address,page=page,offset=offset,fault=frame is None,
                          physical=None if frame is None else frame*size+offset))
    return trace


EXAMPLE = {'size': 4096, 'table': {'0': 4, '2': 1}, 'addresses': [12, 4096, 8200]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output[0]["physical"] == 16396 and output[1]["fault"] and output[2]["physical"] == 4104):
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
