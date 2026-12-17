# RetryCanvas

Simulate exponential backoff with capped full jitter and a time budget.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

All durations are seconds. The schedule is deterministic for a fixed seed and performs no network calls.

## Example input

```json
{
  "base": 1,
  "cap": 8,
  "attempts": 5,
  "budget": 40,
  "seed": 7
}
```

## Example result

```json
{
  "attempts": [
    {
      "retry": 1,
      "wait": 0.32383276483316237,
      "at": 0.32383276483316237
    },
    {
      "retry": 2,
      "wait": 0.30169834784900385,
      "at": 0.6255311126821662
    },
    {
      "retry": 3,
      "wait": 2.603737892159415,
      "at": 3.2292690048415813
    },
    {
      "retry": 4,
      "wait": 0.5794902933403421,
      "at": 3.8087592981819234
    },
    {
      "retry": 5,
      "wait": 4.287056034453514,
      "at": 8.095815332635437
    }
  ],
  "elapsed": 8.095815332635437
}
```

## Reference check

The built-in test evaluates `len(output["attempts"]) == 5 and output["elapsed"] <= 23` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
