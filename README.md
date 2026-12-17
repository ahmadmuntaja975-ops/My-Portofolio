# DriftGauge

Detect categorical dataset drift with Jensen-Shannon divergence.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Compare two nonempty lists of labels. Divergence in bits ranges from zero for equal proportions to one for disjoint samples.

## Example input

```json
{
  "baseline": [
    "cat",
    "cat"
  ],
  "current": [
    "dog",
    "dog"
  ]
}
```

## Example result

```json
{
  "bits": 1.0,
  "categories": {
    "cat": {
      "delta": -1.0,
      "contribution": 0.5
    },
    "dog": {
      "delta": 1.0,
      "contribution": 0.5
    }
  }
}
```

## Reference check

The built-in test evaluates `output["bits"] == 1` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
