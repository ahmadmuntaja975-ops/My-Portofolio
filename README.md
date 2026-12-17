# MipsFieldKit

Decode MIPS32 instruction fields and resolve PC-relative branch destinations.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Enter eight-digit hexadecimal words and a starting byte address. Decodes common R, I and J fields without executing instructions.

## Example input

```json
{
  "words": [
    "11090002",
    "012a4020"
  ],
  "pc": 4096
}
```

## Example result

```json
[
  {
    "pc": 4096,
    "opcode": 4,
    "rs": 8,
    "rt": 9,
    "format": "I",
    "signed_imm": 2,
    "raw_imm": 2,
    "target": 4108
  },
  {
    "pc": 4100,
    "opcode": 0,
    "rs": 9,
    "rt": 10,
    "format": "R",
    "rd": 8,
    "shamt": 0,
    "funct": 32
  }
]
```

## Reference check

The built-in test evaluates `output[0]["target"] == 4108 and output[1]["rd"] == 8` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
