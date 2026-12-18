"""Adapter Manh Phái (盲派) tối thiểu, tự viết.

Phạm vi: chỉ dùng quan hệ chi năm sinh với chi năm sự kiện (lưu niên, 流年),
chi đại vận xấp xỉ theo thập niên tuổi, và sinh/khắc ngũ hành của can năm.
Đây KHÔNG phải lá số Bát Tự đầy đủ: không lập trụ tháng/ngày/giờ, không xác
định dụng thần, không xét đảng thế/tượng pháp chi tiết. Luật "xung khai khố"
(沖開庫) cho tài lộc lấy theo ví dụ nêu trong đề J0173, diễn giải lại bằng
lời của người viết, không trích cổ thư.

Thiếu giờ sinh không làm adapter mất dữ kiện hoàn toàn (vẫn còn năm sinh)
nhưng độ mạnh bị nhân 0,7 và ghi rõ trong giải thích.
"""

from __future__ import annotations

from .common import (
    CAN,
    CAN_HANH,
    CHI,
    KHAC,
    SINH,
    can_chi_nam,
    parse_date,
    quan_he_chi,
    aggregate_valence,
    signal_thieu_du_kien,
    signal_tu_valence,
    tuoi_tai,
)

# Valence khi chi lưu niên xung (沖) chi năm sinh, theo loại sự kiện.
# Tài lộc dương theo ý "xung khai khố tài"; hôn nhân/sức khỏe âm theo ý xung phá.
VALENCE_XUNG = {
    "tai_loc": 0.65,
    "su_nghiep": 0.35,
    "hon_nhan": -0.55,
    "ly_hon": -0.6,
    "suc_khoe": -0.6,
    "chuyen_noi_o": 0.55,
    "hoc_van": -0.2,
    "mat_nguoi_than": -0.5,
    "khac": -0.3,
}
VALENCE_HOP = {
    "tai_loc": 0.45,
    "su_nghiep": 0.4,
    "hon_nhan": 0.6,
    "ly_hon": 0.4,
    "suc_khoe": 0.35,
    "chuyen_noi_o": 0.2,
    "hoc_van": 0.4,
    "mat_nguoi_than": 0.2,
    "khac": 0.3,
}
VALENCE_TRUNG = {
    "tai_loc": -0.25,
    "su_nghiep": -0.2,
    "hon_nhan": -0.3,
    "ly_hon": -0.3,
    "suc_khoe": -0.4,
    "chuyen_noi_o": 0.3,
    "hoc_van": -0.15,
    "mat_nguoi_than": -0.35,
    "khac": -0.25,
}


def signal(person: dict, event: dict) -> dict:
    if not person.get("ngay_sinh"):
        return signal_thieu_du_kien(
            "manh_phai", event, "Thiếu ngày sinh nên không lập được chi năm sinh."
        )
    born = parse_date(person["ngay_sinh"])
    start = parse_date(event["thoi_gian_bat_dau"])
    can_sinh, chi_sinh = can_chi_nam(born.year)
    can_nam, chi_nam = can_chi_nam(start.year)
    loai = event["loai_su_kien"]
    luat: list[str] = []
    ghi: list[str] = []
    thanh_phan: list[tuple[str, float]] = []

    quan_he = quan_he_chi(chi_nam, chi_sinh)
    if quan_he == "xung":
        ma = "MP01_XUNG_KHAI_KHO" if loai == "tai_loc" else "MP02_LUU_NIEN_XUNG"
        luat.append(ma)
        thanh_phan.append((ma, VALENCE_XUNG[loai]))
        ghi.append(
            f"Lưu niên {CAN[can_nam]} {CHI[chi_nam]} xung chi năm sinh {CHI[chi_sinh]}"
            + ("; với tài lộc đọc theo hướng xung khai khố tài." if loai == "tai_loc" else ".")
        )
    elif quan_he == "hop":
        luat.append("MP03_LUU_NIEN_LUC_HOP")
        thanh_phan.append(("MP03_LUU_NIEN_LUC_HOP", VALENCE_HOP[loai]))
        ghi.append(f"Lưu niên {CHI[chi_nam]} lục hợp chi năm sinh {CHI[chi_sinh]}.")
    elif quan_he == "trung":
        luat.append("MP04_LUU_NIEN_TRUNG_CHI")
        thanh_phan.append(("MP04_LUU_NIEN_TRUNG_CHI", VALENCE_TRUNG[loai]))
        ghi.append(f"Lưu niên trùng chi năm sinh {CHI[chi_sinh]} (năm tuổi theo chi).")

    # Đại vận xấp xỉ: mỗi thập niên tuổi tiến một chi kể từ chi năm sinh.
    # Đây là đơn giản hóa tự viết, không thay cách khởi đại vận theo tháng sinh.
    tuoi = tuoi_tai(person, event)
    chi_dai_van = (chi_sinh + int(max(tuoi, 0) // 10)) % 12
    if quan_he_chi(chi_nam, chi_dai_van) == "xung":
        luat.append("MP05_DAI_VAN_XUNG_LUU_NIEN")
        thanh_phan.append(("MP05_DAI_VAN_XUNG_LUU_NIEN", -0.25))
        ghi.append(
            f"Đại vận xấp xỉ chi {CHI[chi_dai_van]} bị lưu niên {CHI[chi_nam]} xung."
        )

    # Sinh/khắc giữa hành can năm sinh và can lưu niên.
    hanh_sinh, hanh_nam = CAN_HANH[can_sinh], CAN_HANH[can_nam]
    if SINH[hanh_nam] == hanh_sinh:
        luat.append("MP06_CAN_LUU_NIEN_SINH_CAN_SINH")
        thanh_phan.append(("MP06_CAN_LUU_NIEN_SINH_CAN_SINH", 0.3))
        ghi.append(f"Can lưu niên {CAN[can_nam]} ({hanh_nam}) sinh can năm sinh ({hanh_sinh}).")
    elif KHAC[hanh_nam] == hanh_sinh:
        luat.append("MP07_CAN_LUU_NIEN_KHAC_CAN_SINH")
        thanh_phan.append(("MP07_CAN_LUU_NIEN_KHAC_CAN_SINH", -0.3))
        ghi.append(f"Can lưu niên {CAN[can_nam]} ({hanh_nam}) khắc can năm sinh ({hanh_sinh}).")

    valence = aggregate_valence(thanh_phan)
    if not thanh_phan:
        ghi.append("Không luật tối thiểu nào kích hoạt; tín hiệu trung lập.")

    mau_thuan_noi_bo = []
    dau = {1 if v > 0.12 else -1 for _, v in thanh_phan if abs(v) > 0.12}
    if len(dau) > 1:
        mau_thuan_noi_bo.append(
            "Các luật Manh Phái tối thiểu kích hoạt ngược dấu nhau: "
            + ", ".join(f"{ma}={v:+.2f}" for ma, v in thanh_phan)
        )

    he_so = 1.0
    if not person.get("gio_sinh"):
        he_so = 0.7
        ghi.append("Thiếu giờ sinh: độ mạnh nhân 0,7 vì chưa xét trụ giờ.")
    ghi.append("Adapter tối thiểu, chưa phải lá số Bát Tự đầy đủ (chưa chắc ở sự kiện tháng 1-2 do chưa xét ranh giới Lập Xuân).")
    return signal_tu_valence(
        "manh_phai", event, valence, luat, " ".join(ghi),
        mau_thuan_noi_bo=mau_thuan_noi_bo, he_so_do_manh=he_so,
    )
