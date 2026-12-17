"""Merge layered application settings and track overwritten values."""
import argparse
import json
from pathlib import Path
def analyze(layers):
    result, log = {}, []

    def merge(target, source, path, layer):
        for key,value in source.items():
            field = path+[key]
            if key in target and isinstance(value,dict) and isinstance(target[key],dict):
                merge(target[key],value,field,layer)
            else:
                if key in target:
                    log.append(dict(layer=layer, path=field, previous=target[key]))
                target[key] = value

    from copy import deepcopy
    for i,layer in enumerate(layers):
        merge(result,deepcopy(layer),[],i)
    return dict(merged=result, overrides=log)


EXAMPLE = {'layers': [{'server': {'port': 80, 'host': 'local'}}, {'server': {'port': 8080}}]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["merged"]["server"] == {"host":"local","port":8080}):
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
