# MarkovWalk

Project a probability distribution through a finite Markov chain.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Each transition row and the initial distribution must be nonnegative and sum to one.

## Example input

```json
{
  "transition": [
    [
      0.8,
      0.2
    ],
    [
      0.5,
      0.5
    ]
  ],
  "start": [
    1,
    0
  ],
  "steps": 2
}
```

## Example result

```json
[
  [
    1,
    0
  ],
  [
    0.8,
    0.2
  ],
  [
    0.7400000000000001,
    0.26
  ]
]
```

## Reference check

The built-in test evaluates `abs(output[-1][0]-0.74) < 1e-9` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
