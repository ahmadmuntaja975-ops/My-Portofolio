# LogicGrid

Evaluate combinational gate networks and generate complete truth tables.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Supply up to ten named inputs and ordered gates as output, operation and operands. Each gate may reference earlier signals only.

## Example input

```json
{
  "inputs": [
    "a",
    "b"
  ],
  "gates": [
    [
      "sum",
      "XOR",
      "a",
      "b"
    ],
    [
      "carry",
      "AND",
      "a",
      "b"
    ]
  ]
}
```

## Example result

```json
[
  {
    "a": 0,
    "b": 0,
    "sum": 0,
    "carry": 0
  },
  {
    "a": 0,
    "b": 1,
    "sum": 1,
    "carry": 0
  },
  {
    "a": 1,
    "b": 0,
    "sum": 1,
    "carry": 0
  },
  {
    "a": 1,
    "b": 1,
    "sum": 0,
    "carry": 1
  }
]
```

## Reference check

The built-in test evaluates `output[-1]["carry"] == 1 and output[1]["sum"] == 1` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
