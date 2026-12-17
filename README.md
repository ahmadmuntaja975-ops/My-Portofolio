# LatencyLedger

Summarize endpoint performance and error rates from request traces.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Rows are route, latency in milliseconds and HTTP status. Percentiles use nearest rank. Errors count status codes of 400 and above.

## Example input

```json
{
  "rows": [
    [
      "/api",
      15,
      200
    ],
    [
      "/api",
      70,
      500
    ],
    [
      "/home",
      5,
      200
    ]
  ]
}
```

## Example result

```json
{
  "/api": {
    "p50": 15,
    "p95": 70,
    "p99": 70,
    "count": 2,
    "errors": 0.5
  },
  "/home": {
    "p50": 5,
    "p95": 5,
    "p99": 5,
    "count": 1,
    "errors": 0.0
  }
}
```

## Reference check

The built-in test evaluates `output["/api"]["p95"] == 70 and output["/api"]["errors"] == 0.5` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
