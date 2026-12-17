# MarkdownCompass

Build nested Markdown outlines and detect skipped heading levels.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Supports ATX headings and triple-backtick fenced code blocks. Line numbers start at one.

## Example input

```json
{
  "text": "# Report\n### Design\n## Results"
}
```

## Example result

```json
{
  "outline": [
    {
      "level": 1,
      "title": "Report",
      "children": [
        {
          "level": 3,
          "title": "Design",
          "children": []
        },
        {
          "level": 2,
          "title": "Results",
          "children": []
        }
      ]
    }
  ],
  "skipped": [
    2
  ]
}
```

## Reference check

The built-in test evaluates `output["skipped"] == [2] and len(output["outline"][0]["children"]) == 2` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
