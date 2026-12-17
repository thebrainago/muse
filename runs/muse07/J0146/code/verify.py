#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J0146 tự kiểm độc lập: CSV, split hash, số liệu test, manifest hash, SUMMARY."""
import csv, hashlib, json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEED = "J0146-20261217"
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def read_csv(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for c in iter(lambda: fh.read(65536), b""):
            h.update(c)
    return h.hexdigest()


mau = read_csv("MAU.csv")
dac = read_csv("DAC_TRUNG.csv")
du_doan = read_csv("DU_DOAN_TEST.csv")
with open(os.path.join(ROOT, "code", "results.json"), encoding="utf-8") as fh:
    res = json.load(fh)
check("MAU không rỗng và khớp n", len(mau) == res["n"] and len(mau) > 0, f"n={len(mau)}")
check("DAC_TRUNG khớp MAU", len(dac) == len(mau))
test_rows = [r for r in mau if r["split"] == "test"]
check("DU_DOAN_TEST khớp số ca test", len(du_doan) == len(test_rows),
      f"{len(du_doan)} vs {len(test_rows)}")
ok_split = all(
    r["split"] == ("train" if int(hashlib.sha256(f"{SEED}|{r['id_ca']}".encode()).hexdigest(), 16) % 2 == 0 else "test")
    for r in mau)
check("Split khớp luật hash đăng ký", ok_split)
check("Rodden chỉ AA/A", set(r["rodden"] for r in mau) <= {"AA", "A"},
      str(sorted(set(r["rodden"] for r in mau))))
check("Mọi ca có URL nguồn sinh http", all(r["url_nguon_sinh"].startswith("http") for r in mau))
label = {r["id_ca"]: int(r["nhan_giau_lon"]) for r in mau}
fired = [r for r in du_doan if r["du_doan_giau_lon"] == "1"]
tp = sum(1 for r in fired if label[r["id_ca"]] == 1)
prec = tp / len(fired) if fired else 0.0
cov = len(fired) / len(du_doan) if du_doan else 0.0
check("Precision test tính lại khớp results.json",
      abs(prec - res["test_metrics"]["precision"]) < 1e-9 and tp == res["test_metrics"]["tp"],
      f"{tp}/{len(fired)}={prec:.4f}")
check("Coverage test tính lại khớp", abs(cov - res["test_metrics"]["coverage"]) < 1e-9)
summary = open(os.path.join(ROOT, "SUMMARY.md"), encoding="utf-8").read()
check("SUMMARY <=30 dòng", len(summary.strip().splitlines()) <= 30,
      f"{len(summary.strip().splitlines())} dòng")
check("SUMMARY chứa luật khóa và precision test",
      res["locked_rule"] in summary and f"{100*prec:.1f}%" in summary)
manifest_path = os.path.join(ROOT, "MANIFEST.json")
if os.path.exists(manifest_path):
    man = json.load(open(manifest_path, encoding="utf-8"))
    bad = []
    for entry in man.get("files", []):
        p = os.path.join(ROOT, entry["path"])
        if entry["path"] == "MANIFEST.json":
            continue
        if not os.path.exists(p) or sha(p) != entry["sha256"]:
            bad.append(entry["path"])
    check("Manifest hash khớp file (trừ MANIFEST tự thân)", not bad, ",".join(bad))
    check("Manifest job/alias/status", man.get("job_id") == "J0146"
          and man.get("alias") == "muse07" and man.get("status") == res["status"])
else:
    check("MANIFEST.json tồn tại", False)
print("KẾT QUẢ:", "PASS toàn bộ" if not fails else f"FAIL {fails}")
sys.exit(1 if fails else 0)
