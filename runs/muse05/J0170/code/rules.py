"""Định nghĩa luật J0170 — viết và commit ở checkpoint đăng ký trước,
TRƯỚC khi chấm (xem DANG_KY_TRUOC.md). Mọi luật dự đoán giau_lon=1.

Hàng đặc trưng `r` là dict chuỗi như charts_features.csv (J0158) hoặc dict
từ extract_hd_features() đã ép về chuỗi. Luật cũ HD01/HD02/HD07 giữ nguyên
định nghĩa J0158. Luật mới N01–N10 là exploratory trên test đã lộ của J0158,
thiết kế theo giáo lý/cấu trúc, không dò lưới theo kết quả.
"""

OLD_RULES = [
    ("HD01", "center_Heart=1", lambda r: r["center_Heart"] == "1"),
    ("HD02", "channel_21_45=1", lambda r: r["channel_21_45"] == "1"),
    ("HD07", "center_Sacral=1", lambda r: r["center_Sacral"] == "1"),
]

CENTER_COLS = ["center_Head", "center_Ajna", "center_Throat", "center_G",
               "center_Heart", "center_Spleen", "center_Sacral",
               "center_SolarPlexus", "center_Root"]


def n_defined_centers(r):
    return sum(1 for c in CENTER_COLS if r[c] == "1")


def composite_score(r):
    """Điểm tổng hợp định sẵn 0–5 (N08): mỗi thành phần 1 điểm, trọng số bằng
    nhau, chốt trước khi chấm — không học trọng số từ dữ liệu."""
    return (int(r["center_Heart"] == "1")
            + int(r["channel_21_45"] == "1")
            + int(r["channel_26_44"] == "1")
            + int(r["center_Throat"] == "1")
            + int(r["type"] in ("Manifestor", "Manifesting Generator")))


NEW_RULES = [
    ("N01", "Type Manifestor hoặc Manifesting Generator (motor nối Throat)",
     lambda r: r["type"] in ("Manifestor", "Manifesting Generator")),
    ("N02", "Authority Ego (Manifested hoặc Projected)",
     lambda r: r["authority"] in ("Ego (Manifested)", "Ego (Projected)")),
    ("N03", "Số trung tâm định nghĩa >= 6",
     lambda r: n_defined_centers(r) >= 6),
    ("N04", "Definition = Single",
     lambda r: r["definition"] == "Single"),
    ("N05", "Profile hào 1 = 4 (4/6 hoặc 4/1)",
     lambda r: r["profile"].startswith("4/")),
    ("N06", "channel_26_44=1 (kênh Đầu hàng, Heart–Spleen)",
     lambda r: r["channel_26_44"] == "1"),
    ("N07", "center_Throat=1",
     lambda r: r["center_Throat"] == "1"),
    ("N08", "Điểm tổng hợp >= 3 (xem composite_score)",
     lambda r: composite_score(r) >= 3),
    ("N09", "center_G=1",
     lambda r: r["center_G"] == "1"),
    ("N10", "Profile hào 1 = 5 (5/1 hoặc 5/2)",
     lambda r: r["profile"].startswith("5/")),
]
