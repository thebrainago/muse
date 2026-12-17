# J0153 — Khóa: sinh LUAT_KHOA.md + DU_DOAN_TEST.csv từ đặc trưng, KHÔNG ghép nhãn.
# Chạy: python3 runs/muse05/J0153/code/lock_predictions.py
import csv, hashlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules import RULES, analyze_tru, rule_fired

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
REPO = os.path.abspath(os.path.join(BASE, "..", "..", ".."))
MASTER = os.path.join(REPO, "shared", "datasets", "adb_master_400.csv")

rows = list(csv.DictReader(open(MASTER, encoding="utf-8")))
test = [r for r in rows if r["split"] == "test"]

# LUAT_KHOA.md: nguyên văn bảng luật từ DANG_KY_TRUOC.md + sha256 của file đăng ký
reg = open(os.path.join(BASE, "DANG_KY_TRUOC.md"), encoding="utf-8").read()
reg_sha = hashlib.sha256(reg.encode("utf-8")).hexdigest()
header = f"""# J0153 — LUẬT KHÓA (nguyên văn như đăng ký trước)

Alias: muse05. File đăng ký: `DANG_KY_TRUOC.md` sha256={reg_sha}.
10 luật dưới đây không được thay đổi sau commit này. Bảng đầy đủ (phát biểu cổ
điển, nguồn sách, định nghĩa code) nằm trong `DANG_KY_TRUOC.md`; phần trích
nguyên văn phục vụ khóa:

| Mã | Bài toán | Hướng khi bắn | Điều kiện bắn (code) |
|---|---|---|---|
| MP01 | giau_lon | 1 | Tài Khố ở Chủ và đã mở |
| MP02 | giau_lon | 1 | Chủ chế Quan Sát (chính quan/thất sát) |
| MP03 | giau_lon | 0 | Có cướp tài (≠ nhật can) và n_che_chu==0 |
| MP04 | tho | 1 | Lộc nhật can hiện diện, không chi nào xung Lộc |
| MP05 | tho | 1 | Ấn Khố ở Chủ và đã mở |
| MP06 | tai_tieng | 1 | n_tan_che_chu >= 1 |
| MP07 | tai_tieng | 0 | n_che_chu >= 2 |
| MP08 | hon_nhan | 1 | n_hop_chu >= 1 |
| MP09 | hon_nhan | 0 | n_phan_cuc >= 1 |
| MP10 | giau_lon | 1 | n_hoa_thuc_sinh_tai_sinh_quan >= 1 |

Định nghĩa code đầy đủ: `code/rules.py` (`rule_fired`), dùng `shared/manhphai_v2.py`.
Dự đoán cho ca test nằm trong `DU_DOAN_TEST.csv` (cột `<MP>_fired` 1/0 và
`<MP>_pred` = nhãn dự đoán của luật đó cho bài toán của nó).
"""
open(os.path.join(BASE, "LUAT_KHOA.md"), "w", encoding="utf-8").write(header)

cols = ["id", "split", "tru_chan_thai_duong", "co_du_chan_thai_duong"]
for m in RULES:
    cols += [f"{m}_fired", f"{m}_pred"]
cols.append("ghi_chu")
n_lock = n_miss = 0
with open(os.path.join(BASE, "DU_DOAN_TEST.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(cols)
    for r in test:
        tru = r["tru_chan_thai_duong"].strip()
        if not tru:
            w.writerow([r["id"], "test", "", r["co_du_chan_thai_duong"]] + [""] * 20 + ["thieu_tru_ctdt"])
            n_miss += 1
            continue
        a, f = analyze_tru(tru)
        fired = rule_fired(a, f)
        row = [r["id"], "test", tru, r["co_du_chan_thai_duong"]]
        for m, (task, direction) in RULES.items():
            row += [1 if fired[m] else 0, direction if fired[m] else 1 - direction]
        row.append("")
        w.writerow(row)
        n_lock += 1
print(f"test rows={len(test)} locked={n_lock} missing_ctdt={n_miss}")
