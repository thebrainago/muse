# -*- coding: utf-8 -*-
"""J0156 — định nghĩa 8 luật Tử Vi đăng ký trước (TV01, TV02, TV03, TV05, TV06, TV07, TV08, TV10).

Mỗi luật: hàm bắn trên dict lá số của tuvi_v2.compute_tuvi_chart, trả True/False.
TV04 và TV09 (bài toán lanh_dao) KHÔNG đăng ký vì khung J0152 không có cột nhãn
lanh_dao (xem KHOANG_TRONG.md). Mỗi luật gắn đúng 1 bài toán + 1 hướng dự đoán:
hướng 1 = bắn → dự đoán nhãn 1; hướng 0 = bắn → dự đoán nhãn 0.
"""

SAT_PHU_THE = ["Kình Dương", "Đà La", "Hỏa Tinh", "Linh Tinh", "Địa Không", "Địa Kiếp"]
SAT_NANG = ["Hỏa Tinh", "Linh Tinh", "Địa Không", "Địa Kiếp"]
SAT_MENH = ["Kình Dương", "Đà La", "Hỏa Tinh", "Linh Tinh", "Địa Không", "Địa Kiếp"]


def _palace(chart, name):
    for p in chart["palaces"]:
        if p["ten_cung"] == name:
            return p
    raise KeyError(name)


def _minor(chart, name):
    return {m["ten"] for m in _palace(chart, name)["phu_tinh"]}


def _major(chart, name):
    return {m["ten"] for m in _palace(chart, name)["chinh_tinh"]}


def _hua_at(chart, name):
    return set(_palace(chart, name)["tu_hoa"])


def tv01(chart):
    """TV01 → giau_lon=1: Sát Phá Tham thủ Mệnh (Mệnh có Thất Sát/Phá Quân/Tham Lang)."""
    return bool(chart["cach_cuc"]["Sat_Pha_Tham"])


def tv02(chart):
    """TV02 → giau_lon=0: Cơ Nguyệt Đồng Lương thủ Mệnh (Mệnh có Thiên Cơ/Thái Âm/Thiên Đồng/Thiên Lương)."""
    return bool(chart["cach_cuc"]["Co_Nguyet_Dong_Luong"])


def tv03(chart):
    """TV03 → giau_lon=1: Hóa Lộc tọa thủ Tài Bạch hoặc Lộc Tồn tại Tài Bạch."""
    return ("Hóa Lộc" in _hua_at(chart, "Tài Bạch")) or ("Lộc Tồn" in _minor(chart, "Tài Bạch"))


def tv05(chart):
    """TV05 → hon_nhan=0: Hóa Kỵ tại Phu Thê, hoặc sát tinh (Kình/Đà/Hỏa/Linh/Không/Kiếp) tại Phu Thê."""
    return ("Hóa Kỵ" in _hua_at(chart, "Phu Thê")) or bool(_minor(chart, "Phu Thê") & set(SAT_PHU_THE))


def tv06(chart):
    """TV06 → hon_nhan=1: Phu Thê có Tả Phù/Hữu Bật/Thiên Khôi/Thiên Việt hoặc Hóa Lộc, và không sát."""
    quy = _minor(chart, "Phu Thê") & {"Tả Phù", "Hữu Bật", "Thiên Khôi", "Thiên Việt"}
    co_loc = "Hóa Lộc" in _hua_at(chart, "Phu Thê")
    khong_sat = not (_minor(chart, "Phu Thê") & set(SAT_PHU_THE))
    return bool(quy or co_loc) and khong_sat


def tv07(chart):
    """TV07 → tho=1: Thiên Lương/Thiên Đồng/Thái Âm thủ Mệnh và Phúc Đức không sát nặng (Hỏa/Linh/Không/Kiếp)."""
    menh = _major(chart, "Mệnh")
    co_sao_tho = bool(menh & {"Thiên Lương", "Thiên Đồng", "Thái Âm"})
    phuc_khong_sat_nang = not (_minor(chart, "Phúc Đức") & set(SAT_NANG))
    return co_sao_tho and phuc_khong_sat_nang


def tv08(chart):
    """TV08 → tho=0: Mệnh Vô Chính Diệu."""
    return bool(chart["cach_cuc"]["Menh_Vo_Chinh_Dieu"])


def tv10(chart):
    """TV10 → tho=0: Hóa Kỵ tại cung đối xung Mệnh (Thiên Di) hoặc ≥2 sát tinh tại Mệnh."""
    hoa_ky_xung = "Hóa Kỵ" in _hua_at(chart, "Thiên Di")  # đối cung của Mệnh
    dem_sat = len(_minor(chart, "Mệnh") & set(SAT_MENH))
    return hoa_ky_xung or dem_sat >= 2


# ma_luat -> (hàm, bài_toán, nhãn_dự_đoán_khi_bắn)
LAWS = {
    "TV01": (tv01, "giau_lon", 1),
    "TV02": (tv02, "giau_lon", 0),
    "TV03": (tv03, "giau_lon", 1),
    "TV05": (tv05, "hon_nhan", 0),
    "TV06": (tv06, "hon_nhan", 1),
    "TV07": (tv07, "tho", 1),
    "TV08": (tv08, "tho", 0),
    "TV10": (tv10, "tho", 0),
}
