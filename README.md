# CalibrationAtlas

Measure classifier calibration by confidence bin.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Rows contain probability of the positive class and its binary outcome. The expected calibration error weights each occupied bin by size.

## Example input

```json
{
  "rows": [
    [
      0.25,
      0
    ],
    [
      0.75,
      1
    ]
  ],
  "bins": 2
}
```

## Example result

```json
{
  "ece": 0.25,
  "bins": [
    {
      "bin": 0,
      "size": 1,
      "expected": 0.25,
      "actual": 0.0
    },
    {
      "bin": 1,
      "size": 1,
      "expected": 0.75,
      "actual": 1.0
    }
  ]
}
```

## Reference check

The built-in test evaluates `output["ece"] == 0.25` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
