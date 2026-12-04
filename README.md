# time_ago

A microservice that turns a past timestamp into text like "2 months ago".

## Requirements

* Python 3.11 or newer
* Flask
* requests (only for `test_client.py`)

## Setup

Create and activate a virtual environment, then install Flask and run the service:

```
python3 -m venv .venv
source .venv/bin/activate
pip install flask
python app.py
```

On Windows, use `python` instead of `python3`, and `.venv\Scripts\activate` instead of the `source` line.

```
pip install requests
python test_client.py
```

If you use uv: `uv sync`, then `uv run python app.py`.

## How to REQUEST data

Send an HTTP POST request to `/time_ago` with a JSON body.

* `timestamp`: a past date-time as an ISO 8601 string, like `2026-12-01T07:30:00` (string). If there is no time zone, UTC is used.

```
import requests

response = requests.post(
    "http://localhost:5004/time_ago",
    json={"timestamp": "2026-12-01T07:30:00"},
)
```

## How to RECEIVE data

The service returns JSON.

```
data = response.json()
print(data["time_ago"])
```

Example response (200):

```
{
  "status": "success",
  "time_ago": "5 hours ago"
}
```

Possible values: `just now` (under 1 minute), then minutes, hours, days, months (30 days) and years (365 days), like `1 day ago` or `2 months ago`.

A missing, badly formatted or future timestamp returns 400 with `{"status": "error", "message": "..."}`.