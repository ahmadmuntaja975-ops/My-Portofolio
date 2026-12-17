# DiceFoundry

Compute exact sums and tail probabilities for mixed dice using convolution.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Enter the number of sides for each independent fair die and an inclusive threshold.

## Example input

```json
{
  "sides": [
    6,
    6
  ],
  "threshold": 7
}
```

## Example result

```json
{
  "ways": {
    "2": 1,
    "3": 2,
    "4": 3,
    "5": 4,
    "6": 5,
    "7": 6,
    "8": 5,
    "9": 4,
    "10": 3,
    "11": 2,
    "12": 1
  },
  "tail": "7/12"
}
```

## Reference check

The built-in test evaluates `output["ways"][7] == 6 and output["tail"] == "7/12"` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
