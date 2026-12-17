# BalanceBench

Rebalance labeled records through reproducible minority oversampling.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Each record starts with a class label. Apply only to training data after splitting. Records are sampled with replacement.

## Example input

```json
{
  "records": [
    [
      "x",
      1
    ],
    [
      "x",
      2
    ],
    [
      "y",
      3
    ]
  ],
  "seed": 3
}
```

## Example result

```json
{
  "added": 1,
  "records": [
    [
      "x",
      1
    ],
    [
      "y",
      3
    ],
    [
      "y",
      3
    ],
    [
      "x",
      2
    ]
  ]
}
```

## Reference check

The built-in test evaluates `len(output["records"]) == 4 and output["added"] == 1` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
