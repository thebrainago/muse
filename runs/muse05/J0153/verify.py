# J0153 — verify.py: chạy lại từ shared/ và tái tạo đúng các số trong TY_LE.md.
# Chạy: cd runs/muse05/J0153 && python3 verify.py
# Kiểm: (1) DU_DOAN_TEST.csv (đã khóa) khớp dự đoán tính lại;
#       (2) thống kê test trong results.json khớp tính lại từ đầu.
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "code"))
from rules import RULES, analyze_tru, rule_fired
from score import score_split, fired_ctdt

REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
rows = list(csv.DictReader(open(os.path.join(REPO, "shared", "datasets", "adb_master_400.csv"), encoding="utf-8")))
test = [r for r in rows if r["split"] == "test"]
by_id = {r["id"]: r for r in rows}

ok = True
# (1) khóa dự đoán
duo = list(csv.DictReader(open(os.path.join(HERE, "DU_DOAN_TEST.csv"), encoding="utf-8")))
n_checked = 0
for d in duo:
    tru = d["tru_chan_thai_duong"].strip()
    if not tru:
        if any(d[f"{m}_fired"] != "" for m in RULES):
            print("FAIL", d["id"], "thiếu trụ nhưng có fired"); ok = False
        continue
    a, f = analyze_tru(tru)
    fired = rule_fired(a, f)
    for m in RULES:
        if int(d[f"{m}_fired"]) != (1 if fired[m] else 0):
            print("FAIL", d["id"], m, "DU_DOAN != tính lại"); ok = False
    n_checked += 1
print(f"[1] DU_DOAN_TEST: {n_checked} ca test có trụ, fired khớp tính lại: {ok}")

# (2) thống kê test
res = json.load(open(os.path.join(HERE, "results.json"), encoding="utf-8"))
again = score_split(test, "tru_chan_thai_duong", fired_ctdt)
for code in RULES:
    a, b = res["test_ctdt"][code], again[code]
    for k in ("n", "n_fired", "k_correct"):
        if a[k] != b[k]:
            print("FAIL", code, k, a[k], "!=", b[k]); ok = False
    for k in ("precision", "coverage", "base", "wilson_lo", "wilson_hi", "p_perm"):
        va, vb = a[k], b[k]
        if (va is None) != (vb is None) or (va is not None and abs(va - vb) > 1e-9):
            print("FAIL", code, k, va, "!=", vb); ok = False
print("[2] Thống kê test trong results.json khớp tính lại (gồm p hoán vị seed cố định).")
print("VERIFY:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
