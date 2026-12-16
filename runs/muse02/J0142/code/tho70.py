#!/usr/bin/env python3
"""J0142 — cài quy tắc dự đoán thọ trên 70 của J0111 (Q2) thành script.

Quy tắc nguyên văn J0111 (`runs/muse04/J0111/CA_MOI.md`): Q2 thọ trên 70
khi Shani ở 1/4/5/7/9/10 hoặc Guru ở 1/5/9. Lá số sidereal Lahiri,
whole-sign bhava tính từ Lagna. Script chỉ dùng dữ kiện sinh (ngày, giờ,
nơi sinh) đã ẩn danh; không đọc tuổi mất khi dự đoán.

Chạy tái lập J0111:
  python3 code/tho70.py --reproduce-j0111 J0086_NHAN_VAT.csv J0111_NHAN_VAT_MOI.csv J0111_NHAN_DINH_TRUOC.csv
Dự đoán một ca:
  python3 code/tho70.py --predict 1900-01-01 12:00 London
"""
import argparse, csv, json, sys
import swisseph as swe

swe.set_sid_mode(swe.SIDM_LAHIRI)
SIGNS = ["Mesha", "Vrishabha", "Mithuna", "Karka", "Simha", "Kanya",
         "Tula", "Vrishchika", "Dhanu", "Makara", "Kumbha", "Meena"]

# Nơi sinh: (vĩ độ, kinh độ, múi giờ chuẩn hiện đại theo giờ UTC, năm bắt đầu giờ chuẩn)
PLACES = {
    "Porbandar": (21.64, 69.63, 5.5, 1906),
    "Allahabad": (25.44, 81.85, 5.5, 1906),
    "Kolkata": (22.57, 88.36, 5.5, 1906),
    "Ulm": (48.40, 9.99, 1.0, 1893),
    "San Francisco": (37.77, -122.42, -8.0, 1883),
    "Los Angeles": (34.05, -118.24, -8.0, 1883),
    "Liverpool": (53.41, -2.99, 0.0, 1847),
    "Kim Lien": (18.68, 105.68, 7.0, 1911),
    "Ajaccio": (41.92, 8.74, 1.0, 1911),
    "Hodgenville": (37.57, -85.74, -5.0, 1883),
    "Warsaw": (52.23, 21.01, 1.0, 1915),
    "Louisville": (38.25, -85.76, -5.0, 1883),
    "Grantham": (52.91, -0.64, 0.0, 1847),
    "Smiljan": (44.57, 15.37, 1.0, 1893),
    "London": (51.51, -0.13, 0.0, 1847),
    "Malaga": (36.72, -4.42, 1.0, 1901),
    "Coyoacan": (19.35, -99.16, -6.0, 1922),
    "Honolulu": (21.31, -157.86, -10.0, 1896),
    "Chicago": (41.88, -87.63, -6.0, 1883),
    "Sandringham": (52.83, 0.51, 0.0, 1847),
}
UK_PLACES = {"Liverpool", "London", "Grantham", "Sandringham"}


def utc_offset(place, y, m, d):
    """Giờ địa phương -> UTC: LMT trước năm giờ chuẩn, giờ chuẩn sau đó;
    BST (+1) cho Anh từ 1916 trong tháng 4–9, riêng 1939–1945 kéo tới tháng 10 (xấp xỉ lịch sử, ghi rõ trong đăng ký)."""
    lat, lon, std, std_year = PLACES[place]
    if y < std_year:
        return lon * 4.0 / 60.0
    off = std
    if place in UK_PLACES and y >= 1916 and (4 <= m <= 9 or (1939 <= y <= 1945 and m == 10)):
        off += 1.0
    return off


def chart(ngay_sinh, gio_sinh, noi_sinh):
    y, m, d = map(int, ngay_sinh.split("-"))
    hh, mm = map(int, gio_sinh.split(":"))
    lat, lon, _, _ = PLACES[noi_sinh]
    ut = hh + mm / 60.0 - utc_offset(noi_sinh, y, m, d)
    jd = swe.julday(y, m, d, ut)
    flags = swe.FLG_SIDEREAL | swe.FLG_SWIEPH
    asc = swe.houses_ex(jd, lat, lon, b"P", flags)[0][0] % 360.0
    lagna_sign = int(asc // 30)
    out = {"lagna": SIGNS[lagna_sign], "lagna_deg": round(asc % 30, 1)}
    for name, pid in (("Shani", swe.SATURN), ("Guru", swe.JUPITER)):
        lon_p = swe.calc_ut(jd, pid, flags)[0][0] % 360.0
        sign = int(lon_p // 30)
        out[name] = {"sign": SIGNS[sign], "deg": round(lon_p % 30, 1),
                     "house": (sign - lagna_sign) % 12 + 1}
    return out


def predict_tho70(ch):
    return 1 if (ch["Shani"]["house"] in (1, 4, 5, 7, 9, 10)
                 or ch["Guru"]["house"] in (1, 5, 9)) else 0


def reproduce(j0086_path, moi_path, dinh_path):
    people = []
    for path in (j0086_path, moi_path):
        for r in csv.DictReader(open(path, encoding="utf-8-sig")):
            place = r["noi_sinh"].strip()
            place = {"Ho Chi Minh": "Kim Lien"}.get(r["ten"], place)
            if place not in PLACES:
                place = next((k for k in PLACES if k.lower() in place.lower()), place)
            people.append({"ten": r["ten"], "ngay_sinh": r["ngay_sinh"],
                           "gio_sinh": r["gio_sinh"], "noi_sinh": place,
                           "lagna_file": r.get("lagna", "")})
    truth = {r["ten"]: r for r in csv.DictReader(open(dinh_path, encoding="utf-8-sig"))}
    rows, hits, scored, pred_match = [], 0, 0, 0
    for p in people:
        ch = chart(p["ngay_sinh"], p["gio_sinh"], p["noi_sinh"])
        pred = predict_tho70(ch)
        t = truth[p["ten"]]
        outcome = t["ket_qua_Q1_Q5"].split()[1]
        pred_file = int(t["Q2_tho70"])
        pred_match += (pred == pred_file)
        if outcome in "01":
            scored += 1
            hits += (pred == int(outcome))
        rows.append({**p, "lagna": f"{ch['lagna']} {ch['lagna_deg']}",
                     "shani_house": ch["Shani"]["house"], "guru_house": ch["Guru"]["house"],
                     "pred": pred, "pred_file": pred_file, "outcome": outcome})
    return rows, {"hits": hits, "scored": scored, "pred_match": pred_match, "n": len(rows)}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--reproduce-j0111", nargs=3)
    ap.add_argument("--predict", nargs=3, metavar=("NGAY", "GIO", "NOI"))
    args = ap.parse_args()
    if args.reproduce_j0111:
        rows, s = reproduce(*args.reproduce_j0111)
        for r in rows:
            print(f"{r['ten']}: Lagna {r['lagna']} (file {r['lagna_file']}) | Shani nhà {r['shani_house']} "
                  f"Guru nhà {r['guru_house']} | dự đoán {r['pred']} (file {r['pred_file']}) | thật {r['outcome']}")
        print(json.dumps(s, ensure_ascii=False))
    elif args.predict:
        ch = chart(*args.predict)
        print(json.dumps({**ch, "tho70": predict_tho70(ch)}, ensure_ascii=False))
