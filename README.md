# EventStitch

Reconstruct user sessions from timestamped events with an inactivity cutoff.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Rows contain user, timestamp in seconds and event. A gap strictly larger than the cutoff opens a session.

## Example input

```json
{
  "events": [
    [
      "a",
      60,
      "read"
    ],
    [
      "a",
      0,
      "open"
    ],
    [
      "a",
      900,
      "return"
    ]
  ],
  "gap": 120
}
```

## Example result

```json
{
  "a": [
    {
      "start": 0,
      "end": 60,
      "events": [
        "open",
        "read"
      ]
    },
    {
      "start": 900,
      "end": 900,
      "events": [
        "return"
      ]
    }
  ]
}
```

## Reference check

The built-in test evaluates `len(output["a"]) == 2 and output["a"][0]["end"] == 60` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
