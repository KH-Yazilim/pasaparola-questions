"""Run after editing questions.json and increasing its version."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
data = (root / "questions.json").read_bytes()
bank = json.loads(data)
assert bank["schema"] == 1 and bank["version"] > 0
manifest = dict(schema=1, version=bank["version"], sha256=hashlib.sha256(data).hexdigest())
(root / "version.json").write_text(json.dumps(manifest, indent=2) + "\n")
