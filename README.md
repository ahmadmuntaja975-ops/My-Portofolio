# SplitGuard

Find group leakage across training and test partitions.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Map split names to lists of sample group IDs. Repeated observations in a single split are allowed.

## Example input

```json
{
  "splits": {
    "train": [
      "p1",
      "p2",
      "p2"
    ],
    "test": [
      "p2",
      "p3"
    ],
    "validation": [
      "p4"
    ]
  }
}
```

## Example result

```json
{
  "leaks": {
    "p2": [
      "test",
      "train"
    ]
  },
  "unique_groups": 4,
  "clean": false,
  "affected_fraction": 0.25
}
```

## Reference check

The built-in test evaluates `output["leaks"] == {"p2":["test","train"]}` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
