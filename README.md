# ThresholdCraft

Select a binary classification threshold using asymmetric error costs.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Rows are score and true class. Scores at or above the cutoff are positive. A null cutoff predicts all negatives. Use validation data only.

## Example input

```json
{
  "rows": [
    [
      0.2,
      0
    ],
    [
      0.4,
      1
    ],
    [
      0.7,
      0
    ],
    [
      0.9,
      1
    ]
  ],
  "fp": 1,
  "fn": 5
}
```

## Example result

```json
{
  "best": {
    "cutoff": 0.4,
    "cost": 1
  },
  "curve": [
    {
      "cutoff": null,
      "cost": 10
    },
    {
      "cutoff": 0.9,
      "cost": 5
    },
    {
      "cutoff": 0.7,
      "cost": 6
    },
    {
      "cutoff": 0.4,
      "cost": 1
    },
    {
      "cutoff": 0.2,
      "cost": 2
    }
  ]
}
```

## Reference check

The built-in test evaluates `output["best"]["cutoff"] == 0.4` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
