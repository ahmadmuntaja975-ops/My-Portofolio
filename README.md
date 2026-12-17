# PromptBudget

Plan context packing for a language model with a reserved generation allowance.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Each passage is an ID, precomputed token count and relevance. Greedy relevance-per-token packing is approximate.

## Example input

```json
{
  "limit": 100,
  "prompt": 20,
  "reserve": 30,
  "passages": [
    [
      "A",
      30,
      9
    ],
    [
      "B",
      40,
      8
    ],
    [
      "C",
      20,
      4
    ]
  ]
}
```

## Example result

```json
{
  "selected": [
    "A",
    "C"
  ],
  "skipped": [
    "B"
  ],
  "unused": 0
}
```

## Reference check

The built-in test evaluates `output["selected"] == ["A","C"] and output["unused"] == 0` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
