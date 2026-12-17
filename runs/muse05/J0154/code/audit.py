# J0154 — Kiểm toán J0151/J0152/J0153 bằng code. Chạy: python3 runs/muse05/J0154/code/audit.py
# Xuất audit_results.json; KIEM_TOAN.md/LIFT_THAT_VS_NHIEU.md viết theo số này.
import hashlib, json, os, re, subprocess, sys

BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REPO = os.path.abspath(os.path.join(BASE, "..", "..", ".."))


def run(cmd, cwd):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=900)
    return p.returncode, (p.stdout + p.stderr)[-2000:]


def sha_ok(manifest_rel):
    m = json.load(open(os.path.join(REPO, manifest_rel), encoding="utf-8"))
    bad = []
    jobdir = os.path.dirname(manifest_rel)
    for o in m.get("outputs", []):
        path = os.path.join(REPO, o["path"])
        if not os.path.exists(path) and "/" not in o["path"]:
            # J0151 ghi path trần (tên file) thay vì runs/<alias>/<JOB>/<file>
            path = os.path.join(REPO, jobdir, o["path"])
        if not os.path.exists(path):
            bad.append((o["path"], "missing"))
            continue
        data = open(path, "rb").read()
        if len(data) != o["bytes"] or hashlib.sha256(data).hexdigest() != o["sha256"]:
            bad.append((o["path"], "sha/bytes mismatch"))
    return m.get("status"), len(m.get("outputs", [])), bad


def first_commit_ts(path):
    p = subprocess.run(["git", "log", "--diff-filter=A", "--format=%H %ct", "--", path],
                       cwd=REPO, capture_output=True, text=True)
    lines = [l for l in p.stdout.splitlines() if l.strip()]
    if not lines:
        return None
    h, ts = lines[-1].split()
    return {"commit": h, "ts": int(ts)}


out = {}

# 1) unit test J0151
rc, tail = run([sys.executable, "-m", "unittest", "test_manhphai_v2"], os.path.join(REPO, "shared"))
out["j0151_unittest"] = {"rc": rc, "tail": tail.strip().splitlines()[-3:]}

# 2) verify J0153
rc, tail = run([sys.executable, "verify.py"], os.path.join(REPO, "runs", "muse05", "J0153"))
out["j0153_verify"] = {"rc": rc, "tail": tail.strip().splitlines()[-3:]}

# 3) sha256 MANIFESTs
out["manifest_sha"] = {}
for job in ("J0151", "J0152", "J0153"):
    st, n, bad = sha_ok(f"runs/muse05/{job}/MANIFEST.json")
    out["manifest_sha"][job] = {"status": st, "n_outputs": n, "bad": bad}

# 4) thứ tự commit J0153
order = {}
for name in ("DANG_KY_TRUOC.md", "DU_DOAN_TEST.csv", "LUAT_KHOA.md", "TY_LE.md", "results.json"):
    order[name] = first_commit_ts(f"runs/muse05/J0153/{name}")
out["j0153_commit_order"] = order
ts = [v["ts"] for v in order.values() if v]
out["j0153_order_ok"] = bool(order["DANG_KY_TRUOC.md"] and order["DU_DOAN_TEST.csv"]
                             and order["TY_LE.md"]
                             and order["DANG_KY_TRUOC.md"]["ts"] <= order["DU_DOAN_TEST.csv"]["ts"] <= order["TY_LE.md"]["ts"])

# 5) số luật khóa + phép kiểm chính
khoa = open(os.path.join(REPO, "runs/muse05/J0153/LUAT_KHOA.md"), encoding="utf-8").read()
codes = sorted(set(re.findall(r"MP\d{2}", khoa)))
res53 = json.load(open(os.path.join(REPO, "runs/muse05/J0153/results.json"), encoding="utf-8"))
out["j0153_n_rules_khoa"] = len([c for c in codes if c in res53["test_ctdt"]])
out["j0153_n_primary_tests"] = len(res53["test_ctdt"])

# 6) lift từng luật J0153 (test & train, cùng hướng)
lifts = {}
for code, s in res53["test_ctdt"].items():
    t = res53["train_ctdt"][code]
    def lift(x):
        return None if x["precision"] is None or x["base"] is None else round((x["precision"] - x["base"]) * 100, 1)
    lifts[code] = {
        "task": s["task"], "direction": s["direction"],
        "test_lift_pp": lift(s), "train_lift_pp": lift(t),
        "test_n_fired": s["n_fired"], "train_n_fired": t["n_fired"],
        "test_precision": s["precision"], "test_base": s["base"], "q": s.get("q_bh"),
        "dat": s.get("dat"),
    }
out["j0153_lifts"] = lifts

# 7) ứng viên lift thật theo tiêu chí (b) đã đăng ký, đọc đúng chữ:
# q<0,10 đợt 2; HOẶC lift +5..+15pp cùng hướng ở >=2 bài toán; HOẶC ở cả đợt 1
# lẫn đợt 2. Mỗi luật J0153 chỉ gắn một bài toán, đợt 1 không có luật định
# nghĩa trùng hệt (thang lực v1 khác Tác Công v2) -> nhánh này không tự động đạt.
cand = []
for code, L in lifts.items():
    reasons = []
    if L["q"] is not None and L["q"] < 0.10:
        reasons.append("q<0,10 đợt 2")
    cand.append({"code": code, "reasons": reasons,
                 "test_lift_in_band": bool(L["test_lift_pp"] is not None and 5 <= L["test_lift_pp"] <= 15),
                 "note": "lift trong băng ở đúng 1 bài toán, cần thêm bài/đợt cùng hướng mới đạt (b)" if (L["test_lift_pp"] is not None and 5 <= L["test_lift_pp"] <= 15) else ""})
out["lift_candidates_criterion_b"] = cand

with open(os.path.join(BASE, "audit_results.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)

print("J0151 unittest rc:", out["j0151_unittest"]["rc"], out["j0151_unittest"]["tail"])
print("J0153 verify rc:", out["j0153_verify"]["rc"], out["j0153_verify"]["tail"])
for j, v in out["manifest_sha"].items():
    print(j, "status=", v["status"], "outputs=", v["n_outputs"], "bad=", v["bad"])
print("J0153 order ok:", out["j0153_order_ok"], order)
print("rules khoa:", out["j0153_n_rules_khoa"], "primary tests:", out["j0153_n_primary_tests"])
for c, L in lifts.items():
    print(c, L["task"], "test_lift_pp=", L["test_lift_pp"], "train_lift_pp=", L["train_lift_pp"],
          "q=", L["q"], "fired test/train=", L["test_n_fired"], "/", L["train_n_fired"])
print("candidates:", cand)
