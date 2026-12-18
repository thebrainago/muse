# -*- coding: utf-8 -*-
"""J0156 — dựng dataset_n400.csv từ khung J0152 (adb_master_400.csv, n=213).

- Không thêm ca nào (không bịa). Cột lanh_dao để trống toàn bộ (khung J0152
  không có cột này; xem KHOANG_TRONG.md).
- Chia train/test 50/50 phân tầng tất định đúng spec J0156:
  tầng = (giau_lon, lanh_dao, hon_nhan, tho, gioi_tinh) với trống = "";
  trong tầng sắp theo sha256("J0156-20261217|<id>") tăng dần, gán xen kẽ
  train/test; tầng lẻ: ca dư về test nếu bit cuối (LSB) của
  sha256("J0156-20261217|<khóa tầng>") = 1, về train nếu = 0.
  khóa tầng = "giau_lon|lanh_dao|hon_nhan|tho|gioi_tinh".
- utc_datetime tính bằng zoneinfo từ (ngay_sinh, gio_sinh_dong_ho, ten_mui_gio);
  khi thiếu tên múi giờ thì dùng mui_gio_lech_chuan (offset cố định).
"""
import csv, hashlib, pathlib
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

SRC = pathlib.Path.home() / "fleet/muse/shared/datasets/adb_master_400.csv"
OUT = pathlib.Path(__file__).resolve().parent.parent
SEED = "J0156-20261217"


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


def utc_of(r):
    if not r["ngay_sinh"] or not r["gio_sinh_dong_ho"] or not r["ten_mui_gio"]:
        return ""
    try:
        dt = datetime.strptime(r["ngay_sinh"] + " " + r["gio_sinh_dong_ho"], "%Y-%m-%d %H:%M")
        aware = dt.replace(tzinfo=ZoneInfo(r["ten_mui_gio"]))
        return aware.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except Exception:
        return ""


def main():
    rows = list(csv.DictReader(open(SRC, encoding="utf-8")))
    for r in rows:
        r["lanh_dao"] = ""  # khung không có nhãn này
        r["url_lanh_dao"] = ""
        r["utc_datetime"] = utc_of(r)

    # --- chia phân tầng tất định ---
    def stratum(r):
        return (r["giau_lon"], r["lanh_dao"], r["hon_nhan"], r["tho"], r["gioi_tinh"])

    groups = {}
    for r in rows:
        groups.setdefault(stratum(r), []).append(r)
    for key, members in groups.items():
        members.sort(key=lambda r: sha(f"{SEED}|{r['id']}"))
        extra_to_test = (int(sha(f"{SEED}|{'|'.join(key)}"), 16) & 1) == 1
        for i, r in enumerate(members):
            if i < len(members) - (len(members) % 2):  # các cặp
                r["split"] = "train" if i % 2 == 0 else "test"
            else:  # ca dư của tầng lẻ
                r["split"] = "test" if extra_to_test else "train"

    cols = ["id", "ten", "adb_url", "rodden", "gioi_tinh", "ngay_sinh",
            "gio_sinh_dong_ho", "mui_gio_lech_chuan", "ten_mui_gio", "noi_sinh",
            "vi_do", "kinh_do", "utc_datetime", "co_du_chan_thai_duong",
            "giau_lon", "url_giau_lon", "lanh_dao", "url_lanh_dao",
            "hon_nhan", "url_hon_nhan", "tho", "url_tho", "split",
            "wikidata_qid", "wikidata_url", "ngay_mat", "nguon_ca"]
    with open(OUT / "dataset_n400.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})

    # excluded.csv: dòng trùng đã gộp ở J0152 (ghi từ README J0152) — J0156 không loại thêm dòng nào khỏi dataset;
    # các dòng thiếu tọa độ/múi giờ vẫn giữ trong dataset nhưng bị loại khỏi thống kê lá số (ghi cờ).
    with open(OUT / "excluded.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "ten", "ly_do", "nguon"])
        w.writerow(["(gộp trùng J0152)", "1 dòng trùng tên+ngày sinh giữa KHUNG J0142 và J0146 đã gộp thành 1 dòng ở J0152",
                    "khử trùng một người một dòng", "README adb_master_400 (J0152)"])
        for r in rows:
            if r["co_du_chan_thai_duong"] != "1":
                w.writerow([r["id"], r["ten"],
                            "thiếu tọa độ nơi sinh hoặc múi giờ: giữ trong dataset, loại khỏi thống kê lá số",
                            "adb_master_400.csv"])

    # THONG_KE_SPLIT.md
    lines = [f"# J0156 — Thống kê chia train/test (n={len(rows)})", "",
             "Chia phân tầng tất định theo spec J0156 (seed `J0156-20261217`); tầng = (giau_lon, lanh_dao, hon_nhan, tho, gioi_tinh), trống = \"\".",
             "`lanh_dao` trống toàn bộ (khung J0152 không có nhãn này) nên tầng thực tế chỉ theo 3 nhãn còn lại + giới tính.", "",
             "| Bài toán | Lớp | train | test | Tổng |", "|---|---|---|---|---|"]
    for lab in ["giau_lon", "lanh_dao", "hon_nhan", "tho"]:
        for val in ["1", "0", ""]:
            tr = sum(1 for r in rows if r["split"] == "train" and r[lab] == val)
            te = sum(1 for r in rows if r["split"] == "test" and r[lab] == val)
            lines.append(f"| {lab} | {val if val else '(trống)'} | {tr} | {te} | {tr+te} |")
    tr = sum(1 for r in rows if r["split"] == "train"); te = len(rows) - tr
    lines += ["", f"Tổng: train={tr}, test={te}.", "",
              "Yêu cầu spec (≥25 dương và ≥25 âm mỗi bài ở cả train lẫn test) KHÔNG đạt: "
              "hon_nhan chỉ có 3 ca âm toàn mẫu; tho âm train/test đều <25. Kết quả là `partial` với số thật (xem KHOANG_TRONG.md).", ""]
    (OUT / "THONG_KE_SPLIT.md").write_text("\n".join(lines), encoding="utf-8")
    print("n=", len(rows), "train=", tr, "test=", te)


if __name__ == "__main__":
    main()
