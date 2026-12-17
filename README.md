# BayesStream

Update discrete hypothesis probabilities as evidence arrives.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Use a prior vector and one likelihood vector per observation. Likelihoods are conditional on each hypothesis and earlier observations.

## Example input

```json
{
  "prior": [
    0.5,
    0.5
  ],
  "likelihoods": [
    [
      0.8,
      0.2
    ],
    [
      0.5,
      0.5
    ]
  ]
}
```

## Example result

```json
{
  "posterior": [
    0.8,
    0.2
  ],
  "history": [
    [
      0.5,
      0.5
    ],
    [
      0.8,
      0.2
    ],
    [
      0.8,
      0.2
    ]
  ]
}
```

## Reference check

The built-in test evaluates `output["posterior"] == [0.8,0.2]` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
