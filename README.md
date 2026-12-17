# VectorBlend

Fuse ranked search results with reciprocal rank fusion.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Use ordered document IDs per retriever and a nonnegative smoothing constant. Duplicate IDs only score once per list.

## Example input

```json
{
  "rankings": [
    [
      "a",
      "b",
      "c"
    ],
    [
      "b",
      "d"
    ]
  ],
  "k": 60
}
```

## Example result

```json
[
  {
    "document": "b",
    "score": 0.03252247488101534,
    "sources": 2
  },
  {
    "document": "a",
    "score": 0.01639344262295082,
    "sources": 1
  },
  {
    "document": "d",
    "score": 0.016129032258064516,
    "sources": 1
  },
  {
    "document": "c",
    "score": 0.015873015873015872,
    "sources": 1
  }
]
```

## Reference check

The built-in test evaluates `output[0]["document"] == "b"` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
