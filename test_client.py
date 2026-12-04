from datetime import datetime, timedelta, timezone

import requests

URL = "http://127.0.0.1:5004/time_ago"


def ago(**delta):
    past = datetime.now(timezone.utc) - timedelta(**delta)
    return requests.post(URL, json={"timestamp": past.isoformat()})


res = ago(hours=5, minutes=40)
assert res.json() == {"status": "success", "time_ago": "5 hours ago"}

res = ago(days=65)
assert res.json() == {"status": "success", "time_ago": "2 months ago"}

res = ago(seconds=30)
assert res.json() == {"status": "success", "time_ago": "just now"}

res = requests.post(URL, json={})
assert res.status_code == 400

res = requests.post(URL, json={"timestamp": "yesterday"})
assert res.status_code == 400

res = ago(days=-1)
assert res.status_code == 400

print("All tests passed")