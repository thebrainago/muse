# -*- coding: utf-8 -*-
"""J0156 — lập lá số cho toàn mẫu (chỉ ca đủ tọa độ + múi giờ), xuất:
- charts_features.csv: đặc trưng tuvi_v2.extract_tuvi_features (Chân Thái Dương Thời)
  + cột so sánh giờ đồng hồ (menh_chi_clock, gio_tst, gio_dong_ho).
- DU_DOAN_TEST.csv: bắn/không bắn 8 luật cho từng ca test có lá số (chưa ghép nhãn).
- LUAT_KHOA.md: 8 giả thuyết nguyên văn như đăng ký.
Chạy trước khi ghép nhãn test; sha256 của LUAT_KHOA.md + DU_DOAN_TEST.csv phải
được ghi vào NOTES.md trước khi chạy code/score.py.
"""
import csv, pathlib, sys
from datetime import datetime
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from tuvi_v2 import compute_tuvi_chart, extract_tuvi_features
import laws

OUT = pathlib.Path(__file__).resolve().parent.parent


def chart_of(r, hour_mode="true_solar", dt_override=None):
    dt = dt_override or datetime.strptime(r["ngay_sinh"] + " " + r["gio_sinh_dong_ho"], "%Y-%m-%d %H:%M")
    gender = r["gioi_tinh"] if r["gioi_tinh"] in ("nam", "nu") else "nam"  # engine không dùng gender để an cung
    return compute_tuvi_chart(dt, r["ten_mui_gio"], float(r["vi_do"]), float(r["kinh_do"]),
                              gender, hour_mode=hour_mode)


def main():
    rows = list(csv.DictReader(open(OUT / "dataset_n400.csv", encoding="utf-8")))
    usable = [r for r in rows if r["co_du_chan_thai_duong"] == "1" and r["ten_mui_gio"]]
    feat_rows, pred_rows = [], []
    for r in usable:
        ch = chart_of(r)
        f = extract_tuvi_features(ch)
        ch_clock = chart_of(r, hour_mode="clock")
        f["id"] = r["id"]; f["split"] = r["split"]
        f["gioi_tinh_thieu"] = 0 if r["gioi_tinh"] in ("nam", "nu") else 1
        f["gio_dong_ho"] = r["gio_sinh_dong_ho"]
        f["gio_tst"] = ch["true_solar_time"]
        f["menh_chi_clock"] = ch_clock["menh_chi"]
        f["doi_cung_menh_clock_vs_tst"] = 1 if ch_clock["menh_chi"] != ch["menh_chi"] else 0
        feat_rows.append(f)
        if r["split"] == "test":
            pr = {"id": r["id"]}
            for code, (fn, _prob, _lab) in laws.LAWS.items():
                pr[code] = 1 if fn(ch) else 0
            pred_rows.append(pr)
    cols = sorted({k for f in feat_rows for k in f})
    with open(OUT / "charts_features.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(feat_rows)
    with open(OUT / "DU_DOAN_TEST.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["id"] + list(laws.LAWS)); w.writeheader(); w.writerows(pred_rows)

    lines = ["# J0156 — Luật khóa (nguyên văn như DANG_KY_TRUOC.md mục 4)", "",
             "Khóa trước khi ghép nhãn test. Định nghĩa code: `code/laws.py`. TV04/TV09 không đăng ký (không có nhãn lanh_dao).", "",
             "| Mã | Định nghĩa code (bắn khi) | Bài toán | Hướng |", "|---|---|---|---|"]
    desc = {
        "TV01": ("Mệnh có Thất Sát/Phá Quân/Tham Lang (Sát Phá Tham thủ Mệnh)", "giau_lon", "bắn → 1"),
        "TV02": ("Mệnh có Thiên Cơ/Thái Âm/Thiên Đồng/Thiên Lương (Cơ Nguyệt Đồng Lương thủ Mệnh)", "giau_lon", "bắn → 0"),
        "TV03": ("Hóa Lộc tại Tài Bạch hoặc Lộc Tồn tại Tài Bạch", "giau_lon", "bắn → 1"),
        "TV05": ("Hóa Kỵ tại Phu Thê hoặc sát tinh Kình/Đà/Hỏa/Linh/Không/Kiếp tại Phu Thê", "hon_nhan", "bắn → 0"),
        "TV06": ("Phu Thê có Tả Phù/Hữu Bật/Thiên Khôi/Thiên Việt hoặc Hóa Lộc, và không sát", "hon_nhan", "bắn → 1"),
        "TV07": ("Mệnh có Thiên Lương/Thiên Đồng/Thái Âm và Phúc Đức không có Hỏa/Linh/Không/Kiếp", "tho", "bắn → 1"),
        "TV08": ("Mệnh Vô Chính Diệu", "tho", "bắn → 0"),
        "TV10": ("Hóa Kỵ tại Thiên Di (đối xung Mệnh) hoặc ≥2 sát tinh tại Mệnh", "tho", "bắn → 0"),
    }
    for code in laws.LAWS:
        d, p, h = desc[code]
        lines.append(f"| {code} | {d} | {p} | {h} |")
    lines.append("")
    (OUT / "LUAT_KHOA.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"charts={len(feat_rows)} preds_test={len(pred_rows)} "
          f"doi_menh={sum(f['doi_cung_menh_clock_vs_tst'] for f in feat_rows)}")


if __name__ == "__main__":
    main()
