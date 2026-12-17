# PivotMint

Aggregate records into a two-dimensional pivot table with row totals.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Each observation has a row key, column key and numeric value. Missing combinations are filled with zero.

## Example input

```json
{
  "records": [
    [
      "Mon",
      "A",
      2
    ],
    [
      "Mon",
      "A",
      5
    ],
    [
      "Tue",
      "B",
      4
    ]
  ]
}
```

## Example result

```json
{
  "rows": [
    "Mon",
    "Tue"
  ],
  "columns": [
    "A",
    "B"
  ],
  "matrix": [
    [
      7,
      0
    ],
    [
      0,
      4
    ]
  ],
  "totals": [
    7,
    4
  ]
}
```

## Reference check

The built-in test evaluates `output["matrix"] == [[7,0],[0,4]]` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
