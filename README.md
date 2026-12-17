# ReleaseScribe

Turn conventional commit messages into grouped release notes with a proposed version.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Use a stable major.minor.patch and one subject per commit. An exclamation mark before the colon marks a breaking change.

## Example input

```json
{
  "version": "1.4.2",
  "commits": [
    "feat(ui): add tabs",
    "fix: restore export"
  ]
}
```

## Example result

```json
{
  "version": "1.5.0",
  "notes": {
    "feat": [
      "add tabs"
    ],
    "fix": [
      "restore export"
    ]
  }
}
```

## Reference check

The built-in test evaluates `output["version"] == "1.5.0"` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
