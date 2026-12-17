# JsonTrail

Produce a recursive change log between two JSON documents.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Paths use JSON Pointer escaping. Arrays are compared by index. The result is an audit log, not an executable patch.

## Example input

```json
{
  "before": {
    "a/b": [
      1,
      2
    ],
    "old": 4
  },
  "after": {
    "a/b": [
      1,
      9
    ],
    "new": 5
  }
}
```

## Example result

```json
[
  {
    "path": "/a~1b/1",
    "before": 2,
    "after": 9
  },
  {
    "path": "/new",
    "added": 5
  },
  {
    "path": "/old",
    "removed": 4
  }
]
```

## Reference check

The built-in test evaluates `len(output) == 3 and output[0]["path"] == "/a~1b/1"` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
