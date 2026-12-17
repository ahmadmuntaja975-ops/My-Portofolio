# BeamNotebook

Trace beam search through a token transition graph.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Supply positive transition probabilities per state. END is terminal. Scores are accumulated natural log probabilities without length normalization.

## Example input

```json
{
  "graph": {
    "START": {
      "A": 0.6,
      "B": 0.4
    },
    "A": {
      "END": 0.5,
      "C": 0.5
    },
    "B": {
      "END": 1
    }
  },
  "width": 2,
  "steps": 2
}
```

## Example result

```json
{
  "best": [
    "START",
    "B",
    "END"
  ],
  "history": [
    [
      [
        -0.5108256237659907,
        [
          "START",
          "A"
        ]
      ],
      [
        -0.916290731874155,
        [
          "START",
          "B"
        ]
      ]
    ],
    [
      [
        -0.916290731874155,
        [
          "START",
          "B",
          "END"
        ]
      ],
      [
        -1.203972804325936,
        [
          "START",
          "A",
          "END"
        ]
      ]
    ]
  ]
}
```

## Reference check

The built-in test evaluates `output["best"] == ["START","B","END"]` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
