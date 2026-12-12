import json
from datetime import datetime, timezone

def record(path, event):
    with open(path, "a", encoding="utf8") as stream:
        stream.write(json.dumps(dict(time=datetime.now(timezone.utc).isoformat(),
                                     event=event)) + "\n")
