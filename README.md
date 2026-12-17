# StrataFold

Generate reproducible stratified cross-validation indices.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Supply one class per example, a seed and a fold count. Minority classes may be absent from some folds.

## Example input

```json
{
  "labels": [
    "x",
    "x",
    "x",
    "y",
    "y",
    "y"
  ],
  "folds": 3,
  "seed": 7
}
```

## Example result

```json
[
  {
    "test": [
      2,
      5
    ],
    "train": [
      0,
      1,
      3,
      4
    ]
  },
  {
    "test": [
      0,
      3
    ],
    "train": [
      1,
      2,
      4,
      5
    ]
  },
  {
    "test": [
      1,
      4
    ],
    "train": [
      0,
      2,
      3,
      5
    ]
  }
]
```

## Reference check

The built-in test evaluates `all(len(x["test"]) == 2 for x in output)` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
