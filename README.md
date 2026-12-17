# ComplexityScout

Highlight branching hotspots in Python functions using static syntax trees.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

This heuristic counts decisions and boolean operators, including nested code. It is not a complete cyclomatic complexity implementation.

## Example input

```json
{
  "source": "def classify(x):\n    if x and x > 3:\n        return 1\n    return 0"
}
```

## Example result

```json
[
  {
    "function": "classify",
    "line": 1,
    "score": 3
  }
]
```

## Reference check

The built-in test evaluates `output[0]["score"] == 3` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
