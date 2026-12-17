# TestFlare

Rank flaky test histories by how often outcomes change.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Use chronological P and F strings. Consecutive failures at the end indicate an unresolved failure streak.

## Example input

```json
{
  "history": {
    "parser": "PPFF",
    "ui": "PFPF",
    "model": "PPP"
  }
}
```

## Example result

```json
[
  {
    "test": "ui",
    "change_rate": 1.0,
    "pass_rate": 0.5,
    "fail_streak": 1
  },
  {
    "test": "parser",
    "change_rate": 0.3333333333333333,
    "pass_rate": 0.5,
    "fail_streak": 2
  },
  {
    "test": "model",
    "change_rate": 0.0,
    "pass_rate": 1.0,
    "fail_streak": 0
  }
]
```

## Reference check

The built-in test evaluates `output[0]["test"] == "ui" and output[1]["fail_streak"] == 2` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
