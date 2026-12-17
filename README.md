# PageLens

Translate virtual addresses with a page table and identify unmapped pages.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Provide a positive page size in bytes, a string-keyed virtual page to physical frame mapping and byte addresses.

## Example input

```json
{
  "size": 4096,
  "table": {
    "0": 4,
    "2": 1
  },
  "addresses": [
    12,
    4096,
    8200
  ]
}
```

## Example result

```json
[
  {
    "virtual": 12,
    "page": 0,
    "offset": 12,
    "fault": false,
    "physical": 16396
  },
  {
    "virtual": 4096,
    "page": 1,
    "offset": 0,
    "fault": true,
    "physical": null
  },
  {
    "virtual": 8200,
    "page": 2,
    "offset": 8,
    "fault": false,
    "physical": 4104
  }
]
```

## Reference check

The built-in test evaluates `output[0]["physical"] == 16396 and output[1]["fault"] and output[2]["physical"] == 4104` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
