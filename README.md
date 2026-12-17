# RowReduceLab

Solve linear systems with exact rational row reduction and classify the solution set.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Enter an augmented matrix using integers or fraction strings. Variable columns are indexed from zero.

## Example input

```json
{
  "matrix": [
    [
      2,
      1,
      5
    ],
    [
      1,
      -1,
      1
    ]
  ]
}
```

## Example result

```json
{
  "status": "unique",
  "pivots": [
    0,
    1
  ],
  "rref": [
    [
      "1",
      "0",
      "2"
    ],
    [
      "0",
      "1",
      "1"
    ]
  ],
  "solution": [
    "2",
    "1"
  ]
}
```

## Reference check

The built-in test evaluates `output["solution"] == ["2","1"]` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
