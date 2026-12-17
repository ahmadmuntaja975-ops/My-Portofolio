# ConfigCascade

Merge layered application settings and track overwritten values.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Objects merge recursively. Arrays and scalar fields replace previous values. Use fictitious settings only because the report shows prior values.

## Example input

```json
{
  "layers": [
    {
      "server": {
        "port": 80,
        "host": "local"
      }
    },
    {
      "server": {
        "port": 8080
      }
    }
  ]
}
```

## Example result

```json
{
  "merged": {
    "server": {
      "port": 8080,
      "host": "local"
    }
  },
  "overrides": [
    {
      "layer": 1,
      "path": [
        "server",
        "port"
      ],
      "previous": 80
    }
  ]
}
```

## Reference check

The built-in test evaluates `output["merged"]["server"] == {"host":"local","port":8080}` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
