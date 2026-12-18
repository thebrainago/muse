"""Tạo MANIFEST.json schema muse-manifest/1 cho J0170.

Chạy: python3 code/make_manifest.py <status> <finished_at_iso_or_empty>
outputs gồm path/bytes/sha256 mọi file trong J0170 trừ chính MANIFEST.json
và __pycache__ (đối chiếu MANIFEST J0168).
"""
import hashlib
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..")


def main(status, finished_at):
    outputs = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != "__pycache__"]
        for fn in sorted(filenames):
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT)
            if rel == "MANIFEST.json":
                continue
            data = open(full, "rb").read()
            outputs.append({"path": rel, "bytes": len(data),
                            "sha256": hashlib.sha256(data).hexdigest()})
    outputs.sort(key=lambda o: o["path"])
    manifest = {
        "schema": "muse-manifest/1",
        "job_id": "J0170",
        "alias": "muse05",
        "job_type": "chan-doan-va-sua-loi-human-design-v2",
        "status": status,
        "started_at": "2026-12-18T10:07:18Z",
        "finished_at": finished_at or None,
        "inputs": ["runs/muse05/J0158", "runs/muse05/J0157",
                   "runs/muse05/J0156", "runs/muse05/J0168"],
        "outputs": outputs,
    }
    with open(os.path.join(ROOT, "MANIFEST.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"MANIFEST status={status} outputs={len(outputs)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "")
