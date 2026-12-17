# PerceptronPad

Train a linear perceptron and inspect convergence by epoch.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Provide equal-length feature vectors with labels -1 or 1. Nonseparable data may never converge.

## Example input

```json
{
  "rows": [
    [
      [
        -2
      ],
      -1
    ],
    [
      [
        1
      ],
      1
    ],
    [
      [
        2
      ],
      1
    ]
  ],
  "epochs": 10
}
```

## Example result

```json
{
  "weights": [
    2
  ],
  "bias": -1,
  "errors": [
    1,
    0
  ],
  "converged": true
}
```

## Reference check

The built-in test evaluates `output["converged"] and output["weights"][0] > 0` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
