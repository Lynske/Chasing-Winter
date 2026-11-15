"""Restore large files stored as repository-local Base64 parts."""
from __future__ import annotations
import base64, hashlib, json, os, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "upload_chunks" / "manifest.json"

def main():
    for item in json.loads(MANIFEST.read_text(encoding="utf-8")):
        destination = ROOT / item["path"]
        if destination.exists():
            digest = hashlib.sha256(destination.read_bytes()).hexdigest()
            if digest != item["sha256"]:
                raise SystemExit(f"Refusing to replace a different file: {item['path']}")
            print(f"Already restored: {item['path']}")
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        digest, size = hashlib.sha256(), 0
        handle, temporary = tempfile.mkstemp(dir=destination.parent, suffix=".restore-tmp")
        try:
            with os.fdopen(handle, "wb") as output:
                for part in item["parts"]:
                    data = base64.b64decode((ROOT / part).read_text(encoding="ascii").strip(), validate=True)
                    output.write(data); digest.update(data); size += len(data)
            if size != item["size"] or digest.hexdigest() != item["sha256"]:
                raise SystemExit(f"Integrity check failed: {item['path']}")
            os.replace(temporary, destination)
            print(f"Restored: {item['path']}")
        finally:
            if os.path.exists(temporary): os.remove(temporary)

if __name__ == "__main__":
    main()
