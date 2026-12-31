"""Pass the native application URL to the local launcher without logging it."""
import json
from pathlib import Path
import tempfile


def publish(target, url):
    target = Path(target)
    target.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as data:
        data.write(json.dumps({'url': url}).encode('utf-8'))
        tmp = Path(data.name)
    try:
        tmp.replace(target)
    finally:
        tmp.unlink(missing_ok=True)
