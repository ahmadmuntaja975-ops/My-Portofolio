# ContractDelta

Compare API field contracts and flag potentially breaking changes.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Map field names to type and required flag. Treat this as a conservative checklist for shared input and output schemas.

## Example input

```json
{
  "old": {
    "id": [
      "int",
      true
    ],
    "bio": [
      "str",
      false
    ]
  },
  "new": {
    "id": [
      "str",
      true
    ],
    "tag": [
      "str",
      false
    ]
  }
}
```

## Example result

```json
{
  "review": [
    [
      "bio",
      "removed"
    ],
    [
      "id",
      "type or required flag changed"
    ]
  ],
  "optional_additions": [
    "tag"
  ]
}
```

## Reference check

The built-in test evaluates `len(output["review"]) == 2 and output["optional_additions"] == ["tag"]` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
