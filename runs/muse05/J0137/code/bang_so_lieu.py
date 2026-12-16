#!/usr/bin/env python3
"""J0137: kiểm tra BANG_SO_LIEU.csv và tính lại các đếm tổng hợp.
Chạy: python3 bang_so_lieu.py <BANG_SO_LIEU.csv>
- vuot_nen phải khớp phép so ty_le_trung > ty_le_nen khi cả hai có số
  (ngoại lệ đã ghi trong TU_KIEM.md: dòng mà tiêu chí đăng ký của job gốc
  đòi thêm p < 0,05, hoặc AUC quy đổi; script liệt kê để đối chiếu tay).
- Đếm dòng/job, vuot_nen co/khong/trong, p < 0,05, đăng ký trước, hồi tố.
"""
import csv, json, sys
from collections import Counter

rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None

lech = []
for r in rows:
    hit, base = num(r["ty_le_trung"]), num(r["ty_le_nen"])
    if hit is not None and base is not None and r["vuot_nen"] in ("co", "khong"):
        if (hit > base) != (r["vuot_nen"] == "co"):
            lech.append(f"{r['job']} {r['loai']}: trung {hit} nen {base} vuot_nen={r['vuot_nen']} p={r['p_hoan_vi']}")

stats = {
    "so_dong": len(rows),
    "so_job": len({r["job"] for r in rows}),
    "job": sorted({r["job"] for r in rows}),
    "vuot_nen": dict(Counter(r["vuot_nen"] or "trong" for r in rows)),
    "p_nho_hon_0_05": [f"{r['job']} {r['loai']} p={r['p_hoan_vi']}" for r in rows
                       if num(r["p_hoan_vi"]) is not None and num(r["p_hoan_vi"]) < 0.05],
    "dang_ky_truoc": dict(Counter(r["dang_ky_truoc"] or "trong" for r in rows)),
    "hoi_to": dict(Counter(r["hoi_to"] or "trong" for r in rows)),
    "mu": dict(Counter(r["mu"] or "trong" for r in rows)),
    "thieu_ty_le_nen": sum(1 for r in rows if num(r["ty_le_nen"]) is None),
    "thieu_p": sum(1 for r in rows if num(r["p_hoan_vi"]) is None),
    "lech_vuot_nen_so_voi_so": lech,
}
print(json.dumps(stats, ensure_ascii=False, indent=1))
