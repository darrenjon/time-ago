from datetime import datetime, timezone

from flask import Flask, request

app = Flask(__name__)

PORT = 5004

UNITS = [
    ("year", 365 * 86400),
    ("month", 30 * 86400),
    ("day", 86400),
    ("hour", 3600),
    ("minute", 60),
]


def error(message):
    return {"status": "error", "message": message}, 400


def describe(seconds):
    for name, size in UNITS:
        if seconds >= size:
            count = int(seconds // size)
            return f"{count} {name}{'s' if count != 1 else ''} ago"
    return "just now"


@app.route("/time_ago", methods=["POST"])
def time_ago():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return error('Request body must be a JSON object like {"timestamp": "2026-12-01T07:30:00"}.')
    if "timestamp" not in data:
        return error('A "timestamp" field is required.')

    try:
        past = datetime.fromisoformat(data["timestamp"])
    except (TypeError, ValueError):
        return error('The "timestamp" field must be an ISO 8601 string like "2026-12-01T07:30:00".')

    if past.tzinfo is None:
        past = past.replace(tzinfo=timezone.utc)

    seconds = (datetime.now(timezone.utc) - past).total_seconds()
    if seconds < 0:
        return error("The timestamp must be in the past.")

    return {"status": "success", "time_ago": describe(seconds)}


if __name__ == "__main__":
    app.run(port=PORT)