# BitShiftStudio

Trace logical and arithmetic shifts in fixed-width two’s complement registers.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Supply a signed integer, width in bits and shift distance smaller than the width. Overflow is truncated.

## Example input

```json
{
  "value": -8,
  "width": 8,
  "shift": 2
}
```

## Example result

```json
{
  "initial": {
    "binary": "11111000",
    "signed": -8,
    "unsigned": 248
  },
  "left": {
    "binary": "11100000",
    "signed": -32,
    "unsigned": 224
  },
  "logical_right": {
    "binary": "00111110",
    "signed": 62,
    "unsigned": 62
  },
  "arithmetic_right": {
    "binary": "11111110",
    "signed": -2,
    "unsigned": 254
  }
}
```

## Reference check

The built-in test evaluates `output["arithmetic_right"]["signed"] == -2 and output["logical_right"]["unsigned"] == 62` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
