# GapMender

Interpolate missing time series readings while retaining an imputation log.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Use strictly increasing numeric timestamps and null for missing readings. Outside the known range the closest value is held.

## Example input

```json
{
  "samples": [
    [
      0,
      2
    ],
    [
      1,
      null
    ],
    [
      3,
      8
    ],
    [
      5,
      null
    ]
  ]
}
```

## Example result

```json
{
  "values": [
    2,
    4.0,
    8,
    8
  ],
  "imputed_at": [
    1,
    5
  ]
}
```

## Reference check

The built-in test evaluates `output["values"] == [2,4,8,8]` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
