#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tạo MANIFEST.json schema muse-manifest/1, sha256 mọi file (trừ hash tự thân ghi null)."""
import hashlib, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for c in iter(lambda: fh.read(65536), b""):
            h.update(c)
    return h.hexdigest()


def main():
    res = json.load(open(os.path.join(ROOT, "code", "results.json"), encoding="utf-8"))
    files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != "__pycache__"]
        for name in sorted(filenames):
            if name.endswith(".pyc"):
                continue
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, ROOT)
            files.append({"path": rel, "bytes": os.path.getsize(full),
                          "sha256": None if rel == "MANIFEST.json" else sha(full)})
    files.sort(key=lambda x: x["path"])
    if not any(f["path"] == "MANIFEST.json" for f in files):
        files.append({"path": "MANIFEST.json", "bytes": 0, "sha256": None})
        files.sort(key=lambda x: x["path"])
    man = {
        "schema": "muse-manifest/1", "job_id": "J0146", "alias": "muse07",
        "job_type": "manh-phai-su-nghiep-giau", "status": res["status"],
        "n": res["n"], "label_counts": res["label_counts"],
        "rodden_counts": res["rodden_counts"],
        "locked_rule": res["locked_rule"],
        "test_precision": res["test_metrics"]["precision"],
        "test_coverage": res["test_metrics"]["coverage"],
        "p_perm": res["p_perm"], "passed_70": res["passed_70"],
        "note": "Local/public-source only; no git/SSH/token/repo. "
                "MANIFEST.json sha256 is null (self-reference); all other files hashed.",
        "files": files,
    }
    with open(os.path.join(ROOT, "MANIFEST.json"), "w", encoding="utf-8") as fh:
        json.dump(man, fh, ensure_ascii=False, indent=2)
    # cập nhật bytes của MANIFEST sau khi ghi (hash vẫn null theo ghi chú)
    man["files"] = [{**f, "bytes": os.path.getsize(os.path.join(ROOT, "MANIFEST.json"))}
                    if f["path"] == "MANIFEST.json" else f for f in files]
    with open(os.path.join(ROOT, "MANIFEST.json"), "w", encoding="utf-8") as fh:
        json.dump(man, fh, ensure_ascii=False, indent=2)
    print(f"MANIFEST status={res['status']} files={len(files)}")


if __name__ == "__main__":
    main()
