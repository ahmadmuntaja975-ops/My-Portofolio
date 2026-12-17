# EndianBench

Read integer fields from a hex byte stream under two byte orders.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Provide whole bytes in hex and a field width in bytes. The stream length must be divisible by the field width.

## Example input

```json
{
  "hex_bytes": "01 02 FF FE",
  "width": 2
}
```

## Example result

```json
[
  {
    "offset": 0,
    "hex": "0102",
    "little": {
      "signed": 513,
      "unsigned": 513
    },
    "big": {
      "signed": 258,
      "unsigned": 258
    }
  },
  {
    "offset": 2,
    "hex": "fffe",
    "little": {
      "signed": -257,
      "unsigned": 65279
    },
    "big": {
      "signed": -2,
      "unsigned": 65534
    }
  }
]
```

## Reference check

The built-in test evaluates `output[1]["big"]["signed"] == -2 and output[0]["little"]["unsigned"] == 513` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
