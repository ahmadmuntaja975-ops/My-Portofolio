# RankBridge

Calculate Spearman correlation with average ranks for ties.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Each row contains paired measurements. Constant columns have undefined correlation.

## Example input

```json
{
  "pairs": [
    [
      1,
      9
    ],
    [
      2,
      4
    ],
    [
      2,
      4
    ],
    [
      3,
      1
    ]
  ]
}
```

## Example result

```json
{
  "rho": -1.0,
  "first": [
    1.0,
    2.5,
    2.5,
    4.0
  ],
  "second": [
    4.0,
    2.5,
    2.5,
    1.0
  ]
}
```

## Reference check

The built-in test evaluates `abs(output["rho"]+1) < 1e-9` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
