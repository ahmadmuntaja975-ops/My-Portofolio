"""Plan context packing for a language model with a reserved generation allowance."""
import argparse
import json
from pathlib import Path
def analyze(limit, prompt, reserve, passages):
    left = limit-prompt-reserve
    if left < 0 or any(n <= 0 for _,n,_ in passages):
        raise ValueError("Check the budget and token counts")
    chosen, skipped = [], []
    for key, size, score in sorted(passages, key=lambda r:-r[2]/r[1]):
        if size <= left and score > 0:
            chosen.append(key)
            left -= size
        else:
            skipped.append(key)
    return dict(selected=chosen, skipped=skipped, unused=left)


EXAMPLE = {'limit': 100, 'prompt': 20, 'reserve': 30, 'passages': [['A', 30, 9], ['B', 40, 8], ['C', 20, 4]]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["selected"] == ["A","C"] and output["unused"] == 0):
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
