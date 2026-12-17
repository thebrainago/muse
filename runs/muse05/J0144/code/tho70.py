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



# J0144 bổ sung nơi sinh của mẫu 100 người (tọa độ OpenStreetMap Nominatim truy cập 2026-12-17,
# sửa tay Asnières/Sceaux/Wynyard-Tasmania/Paris arrondissement; múi giờ chuẩn và năm giờ chuẩn
# theo quy ước đóng băng J0142: LMT trước năm giờ chuẩn, giờ chuẩn sau đó, BST cho Anh).
PLACES.update({
    'Amiens, France': (49.89, 2.3, 0.0, 1911),
    'Amsterdam, Netherlands': (52.37, 4.89, 1.0, 1940),
    'Angers, France': (47.47, -0.55, 0.0, 1911),
    'Ansbach, Germany': (49.29, 10.56, 1.0, 1893),
    'Argenteuil, France': (48.95, 2.25, 0.0, 1911),
    'Asnières, France': (48.91, 2.29, 0.0, 1911),
    'Bari, Italy': (41.13, 16.86, 1.0, 1893),
    'Beaumont, Texas, USA': (30.08, -94.1, -6.0, 1883),
    'Berlin, Germany': (52.52, 13.4, 1.0, 1893),
    'Besançon, France': (47.24, 6.02, 0.0, 1911),
    'Boston, Massachusetts, USA': (42.36, -71.06, -5.0, 1883),
    'Brussels, Belgium': (50.85, 4.35, 0.0, 1892),
    'Civitavecchia, Italy': (42.09, 11.79, 1.0, 1893),
    'Columbus, Ohio, USA': (39.96, -83.0, -5.0, 1883),
    'Courbevoie, France': (48.9, 2.26, 0.0, 1911),
    'Dresden, Germany': (51.05, 13.74, 1.0, 1893),
    'Edinburgh, Scotland': (55.95, -3.19, 0.0, 1847),
    'Elbeuf, France': (49.29, 1.01, 0.0, 1911),
    'Etterbeek, Belgium': (50.84, 4.39, 0.0, 1892),
    'Fort Worth, Texas, USA': (32.75, -97.33, -6.0, 1883),
    'Frankfurt am Main, Germany': (50.11, 8.68, 1.0, 1893),
    'Franklin, Texas, USA': (33.2, -95.22, -6.0, 1883),
    'Guatemala City, Guatemala': (14.64, -90.51, -6.0, 1918),
    'Guntersville, Alabama, USA': (34.36, -86.29, -6.0, 1883),
    'Haarlem, Netherlands': (52.38, 4.64, 1.0, 1940),
    'Hamburg, Germany': (53.55, 10.0, 1.0, 1893),
    'Harrisburg (Harris County), Texas, USA': (29.72, -95.28, -6.0, 1883),
    'Knoxville, Tennessee, USA': (35.96, -83.92, -5.0, 1883),
    'Lake Providence, Louisiana, USA': (32.8, -91.17, -6.0, 1883),
    'Landerneau, France': (48.45, -4.26, 0.0, 1911),
    'Lindau/Bodensee, Germany': (47.57, 9.7, 1.0, 1893),
    'Los Angeles, California, USA': (34.05, -118.24, -8.0, 1883),
    'Lower Merion, Pennsylvania, USA': (40.03, -75.28, -5.0, 1883),
    'Mainz, Germany': (50.0, 8.27, 1.0, 1893),
    'Managua, Nicaragua': (12.11, -86.25, -6.0, 1890),
    'Manhattan, New York, USA': (40.76, -73.99, -5.0, 1883),
    'Marseille, France': (43.3, 5.38, 0.0, 1911),
    'Mexico City, Mexico': (19.32, -99.15, -6.0, 1922),
    'Milan, Italy': (45.46, 9.19, 1.0, 1893),
    'Milwaukee, Wisconsin, USA': (43.04, -87.91, -6.0, 1883),
    'Montsûrs, France': (48.13, -0.55, 0.0, 1911),
    'Napoli, Italy': (40.84, 14.25, 1.0, 1893),
    'Ninove, Belgium': (50.82, 4.0, 0.0, 1892),
    'Oldenburg, Germany': (53.14, 8.21, 1.0, 1893),
    'Olten, Switzerland': (47.35, 7.9, 1.0, 1894),
    'Oslo, Norway': (59.91, 10.74, 1.0, 1895),
    'Palermo, Italy': (38.11, 13.35, 1.0, 1893),
    'Paris Arrondissement 5, France': (48.84, 2.35, 0.0, 1911),
    'Paris Arrondissement 9, France': (48.88, 2.33, 0.0, 1911),
    'Paris, France': (48.86, 2.32, 0.0, 1911),
    'Peebles, Scotland': (55.65, -3.19, 0.0, 1847),
    'Perugia, Italy': (43.11, 12.4, 1.0, 1893),
    'Pittsburgh, Pennsylvania, USA': (40.44, -80.0, -5.0, 1883),
    'Port-Sainte-Marie, France': (44.25, 0.4, 0.0, 1911),
    'Potenza, Italy': (40.52, 15.82, 1.0, 1893),
    'Rome, Italy': (41.89, 12.48, 1.0, 1893),
    'Roscrea, Ireland': (52.96, -7.8, 0.0, 1916),
    'Rota, Spain': (36.62, -6.36, 1.0, 1940),
    'Saint-Pierre, France': (48.38, 7.47, 0.0, 1911),
    'San Francisco, California, USA': (37.79, -122.41, -8.0, 1883),
    'Sandringham, England': (52.84, 0.43, 0.0, 1847),
    'Santa Monica, California, USA': (34.02, -118.49, -8.0, 1883),
    'Saubion (Landes), France': (43.67, -1.35, 0.0, 1911),
    'Sceaux, France': (48.78, 2.29, 0.0, 1911),
    'Siena, Italy': (43.17, 11.47, 1.0, 1893),
    'Sioux City, Iowa, USA': (42.5, -96.41, -6.0, 1883),
    'Sousse, Tunisia': (35.83, 10.64, 1.0, 1911),
    'South Bend, Indiana, USA': (41.68, -86.25, -5.0, 1883),
    'Spokane, Washington, USA': (47.66, -117.42, -8.0, 1883),
    'St.Gilles, Belgium': (50.83, 4.34, 0.0, 1892),
    'St.Priest, France': (44.72, 4.55, 0.0, 1911),
    'Stockholm, Sweden': (59.33, 18.07, 1.0, 1900),
    'Stuttgart, Germany': (48.78, 9.18, 1.0, 1893),
    'São Paulo, Brazil': (-23.55, -46.63, -3.0, 1914),
    'Uerdingen, Germany': (51.36, 6.65, 1.0, 1893),
    'Verona, Italy': (45.44, 10.99, 1.0, 1893),
    'Villar Perosa, Italy': (44.92, 7.25, 1.0, 1893),
    'Villeneuve-lès-Béziers, France': (43.32, 3.28, 0.0, 1911),
    'Waco, Texas, USA': (31.55, -97.13, -6.0, 1883),
    'Wynyard, Australia': (-40.99, 145.73, 10.0, 1895),
    'Yorktown, Texas, USA': (28.98, -97.5, -6.0, 1883),
    'Zwolle, Netherlands': (52.51, 6.09, 1.0, 1940),
})
UK_PLACES.update({'Sandringham, England', 'Peebles, Scotland', 'Edinburgh, Scotland'})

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
