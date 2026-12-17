# FloatInspector

Inspect IEEE 754 binary32 fields and quantify rounding error.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Enter finite values in binary32 range. The error is relative to the Python binary64 input value and is reported in absolute units.

## Example input

```json
{
  "values": [
    1.0,
    0.1,
    -2.5,
    0.0
  ]
}
```

## Example result

```json
[
  {
    "hex": "3f800000",
    "sign": 0,
    "exponent_bits": 127,
    "fraction_bits": 0,
    "kind": "normal",
    "rounded": 1.0,
    "error": 0.0
  },
  {
    "hex": "3dcccccd",
    "sign": 0,
    "exponent_bits": 123,
    "fraction_bits": 5033165,
    "kind": "normal",
    "rounded": 0.10000000149011612,
    "error": 1.4901161138336505e-09
  },
  {
    "hex": "c0200000",
    "sign": 1,
    "exponent_bits": 128,
    "fraction_bits": 2097152,
    "kind": "normal",
    "rounded": -2.5,
    "error": 0.0
  },
  {
    "hex": "00000000",
    "sign": 0,
    "exponent_bits": 0,
    "fraction_bits": 0,
    "kind": "zero",
    "rounded": 0.0,
    "error": 0.0
  }
]
```

## Reference check

The built-in test evaluates `output[0]["hex"] == "3f800000" and output[1]["error"] > 0 and output[2]["sign"] == 1` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
