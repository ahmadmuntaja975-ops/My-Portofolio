# PatchMeter

Measure additions and deletions by file in unified text diffs.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Provide a unified patch with standard old and new file headers. Binary changes and renames without hunks are not counted.

## Example input

```json
{
  "patch": "--- a/a.py\n+++ b/a.py\n@@ -1 +1,2 @@\n-old\n+new\n+line"
}
```

## Example result

```json
{
  "b/a.py": {
    "added": 2,
    "removed": 1
  }
}
```

## Reference check

The built-in test evaluates `output["b/a.py"] == {"added":2,"removed":1}` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
