"""Trace beam search through a token transition graph."""
import argparse
import json
from pathlib import Path
from math import log


def analyze(graph, width, steps):
    beams, history = [(0, ["START"])], []
    for _ in range(steps):
        choices = []
        for score, path in beams:
            options = graph.get(path[-1], {})
            if path[-1] == "END" or not options:
                choices.append((score,path))
            else:
                choices.extend((score+log(p),path+[word]) for word,p in options.items())
        beams = sorted(choices, reverse=True)[:width]
        history.append(beams)
    return dict(best=beams[0][1], history=history)


EXAMPLE = {'graph': {'START': {'A': 0.6, 'B': 0.4}, 'A': {'END': 0.5, 'C': 0.5}, 'B': {'END': 1}}, 'width': 2, 'steps': 2}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["best"] == ["START","B","END"]):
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
