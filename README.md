# ImportScope

Extract Python imports and aliases without executing the source.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Pass Python source as a string. Dynamic imports are outside the scope of this static analysis.

## Example input

```json
{
  "source": "import os as system\nfrom math import sqrt as root"
}
```

## Example result

```json
[
  {
    "line": 1,
    "name": "os",
    "alias": "system"
  },
  {
    "line": 2,
    "name": "math.sqrt",
    "alias": "root"
  }
]
```

## Reference check

The built-in test evaluates `output[1]["name"] == "math.sqrt" and output[0]["alias"] == "system"` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
