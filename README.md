# LabelMatrix

Evaluate multi-class predictions with per-class F1 scores.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Each pair is the true label and predicted label. Undefined precision or recall is assigned zero.

## Example input

```json
{
  "pairs": [
    [
      "cat",
      "cat"
    ],
    [
      "cat",
      "dog"
    ],
    [
      "dog",
      "dog"
    ]
  ]
}
```

## Example result

```json
{
  "labels": {
    "cat": {
      "precision": 1.0,
      "recall": 0.5,
      "f1": 0.6666666666666666,
      "support": 2
    },
    "dog": {
      "precision": 0.5,
      "recall": 1.0,
      "f1": 0.6666666666666666,
      "support": 1
    }
  },
  "macro_f1": 0.6666666666666666
}
```

## Reference check

The built-in test evaluates `abs(output["macro_f1"]-2/3) < 1e-9` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
