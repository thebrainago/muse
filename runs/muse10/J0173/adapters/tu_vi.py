"""Adapter Tử Vi Đẩu Số (紫微斗數) tối thiểu, tự viết.

Phạm vi: cần giờ sinh (thiếu giờ -> khong_du_du_kien). Cung chủ đề được ước
lượng bằng công thức đơn giản hóa tự viết từ tháng dương lịch và chi giờ;
đây là xấp xỉ thay cho lịch âm và phép an sao thật, phải ghi là "chưa chắc"
và không được trình bày như lá số Tử Vi thật. Phần Tứ Hóa (四化) theo can
năm lưu niên dùng bảng quy ước cổ điển phổ biến (Hóa Lộc/Quyền/Khoa/Kỵ),
diễn giải lại, không trích nguyên văn.

Muốn dùng thật cần thay adapter này bằng engine lập lá số có lịch âm và
an sao đầy đủ, giữ nguyên giao diện signal(person, event).
"""

from __future__ import annotations

from .common import (
    CAN,
    CHI,
    can_chi_nam,
    chi_gio,
    parse_date,
    quan_he_chi,
    aggregate_valence,
    signal_thieu_du_kien,
    signal_tu_valence,
)

# Tứ Hóa theo can: (Hóa Lộc, Hóa Quyền, Hóa Khoa, Hóa Kỵ) — quy ước cổ điển.
TU_HOA = {
    "Giáp": ("Liêm Trinh", "Phá Quân", "Vũ Khúc", "Thái Dương"),
    "Ất": ("Thiên Cơ", "Thiên Lương", "Tử Vi", "Thái Âm"),
    "Bính": ("Thiên Đồng", "Thiên Cơ", "Văn Xương", "Liêm Trinh"),
    "Đinh": ("Thái Âm", "Thiên Đồng", "Thiên Cơ", "Cự Môn"),
    "Mậu": ("Tham Lang", "Thái Âm", "Hữu Bật", "Thiên Cơ"),
    "Kỷ": ("Vũ Khúc", "Tham Lang", "Thiên Lương", "Văn Khúc"),
    "Canh": ("Thái Dương", "Vũ Khúc", "Thái Âm", "Thiên Đồng"),
    "Tân": ("Cự Môn", "Thái Dương", "Văn Khúc", "Văn Xương"),
    "Nhâm": ("Thiên Lương", "Tử Vi", "Tả Phụ", "Vũ Khúc"),
    "Quý": ("Phá Quân", "Cự Môn", "Thái Âm", "Tham Lang"),
}
# Sao gắn với chủ đề sự kiện (dùng để xét Hóa Lộc/Hóa Kỵ có chạm chủ đề không).
SAO_CHU_DE = {
    "tai_loc": {"Vũ Khúc", "Tham Lang", "Thái Âm"},
    "su_nghiep": {"Thái Dương", "Tử Vi", "Phá Quân"},
    "hon_nhan": {"Thái Âm", "Thiên Đồng", "Liêm Trinh"},
    "ly_hon": {"Thái Âm", "Thiên Đồng", "Liêm Trinh"},
    "suc_khoe": {"Thiên Lương", "Thiên Đồng"},
    "chuyen_noi_o": {"Thiên Cơ", "Thái Dương"},
    "hoc_van": {"Văn Xương", "Văn Khúc", "Thiên Cơ"},
    "mat_nguoi_than": {"Thái Dương", "Thái Âm"},
    "khac": set(),
}
# Độ lệch cung chủ đề so với cung Mệnh trong vòng 12 cung
# (Mệnh, Phụ Mẫu, Phúc Đức, Điền Trạch, Quan Lộc, Nô Bộc, Thiên Di,
#  Tật Ách, Tài Bạch, Tử Tức, Phu Thê, Huynh Đệ).
CUNG_CHU_DE = {
    "tai_loc": ("Tài Bạch", 8),
    "su_nghiep": ("Quan Lộc", 4),
    "hon_nhan": ("Phu Thê", 10),
    "ly_hon": ("Phu Thê", 10),
    "suc_khoe": ("Tật Ách", 7),
    "chuyen_noi_o": ("Thiên Di", 6),
    "hoc_van": ("Quan Lộc", 4),
    "mat_nguoi_than": ("Phụ Mẫu", 1),
    "khac": ("Mệnh", 0),
}


def signal(person: dict, event: dict) -> dict:
    if not person.get("gio_sinh"):
        return signal_thieu_du_kien(
            "tu_vi", event,
            "Thiếu giờ sinh nên không xác định được cung Mệnh/cung chủ đề; Tử Vi báo thiếu dữ kiện thay vì đoán.",
        )
    born = parse_date(person["ngay_sinh"])
    start = parse_date(event["thoi_gian_bat_dau"])
    can_nam, chi_nam = can_chi_nam(start.year)
    loai = event["loai_su_kien"]

    # Ước lượng cung Mệnh: tháng dương lịch (xấp xỉ tháng âm, chưa chắc)
    # kết hợp chi giờ theo hướng đếm thuận tháng, nghịch giờ của phép an Mệnh
    # cổ điển, rút gọn thành một công thức chỉ số tự viết.
    chi_menh = (2 + (born.month - 1) - chi_gio(person["gio_sinh"])) % 12
    ten_cung, lech = CUNG_CHU_DE[loai]
    chi_cung = (chi_menh - lech) % 12

    luat: list[str] = []
    ghi: list[str] = [
        f"Cung chủ đề ước lượng {ten_cung} tại chi {CHI[chi_cung]} "
        f"(xấp xỉ từ tháng dương lịch và giờ sinh, chưa chắc, không phải lá số thật)."
    ]
    thanh_phan: list[tuple[str, float]] = []

    quan_he = quan_he_chi(chi_nam, chi_cung)
    if quan_he == "hop":
        luat.append("TV01_LUU_NIEN_HOP_CUNG_CHU_DE")
        thanh_phan.append(("TV01_LUU_NIEN_HOP_CUNG_CHU_DE", 0.5))
        ghi.append(f"Lưu niên {CHI[chi_nam]} lục hợp cung {ten_cung}.")
    elif quan_he == "xung":
        luat.append("TV02_LUU_NIEN_XUNG_CUNG_CHU_DE")
        thanh_phan.append(("TV02_LUU_NIEN_XUNG_CUNG_CHU_DE", -0.55))
        ghi.append(f"Lưu niên {CHI[chi_nam]} xung cung {ten_cung} (xung chiếu).")
    elif quan_he == "trung":
        luat.append("TV03_LUU_NIEN_TRUNG_CUNG_CHU_DE")
        thanh_phan.append(("TV03_LUU_NIEN_TRUNG_CUNG_CHU_DE", 0.3))
        ghi.append(f"Lưu niên nhập cung {ten_cung}.")

    hoa_loc, _hoa_quyen, _hoa_khoa, hoa_ky = TU_HOA[CAN[can_nam]]
    sao = SAO_CHU_DE[loai]
    if hoa_loc in sao:
        luat.append("TV04_LUU_HOA_LOC_CHAM_CHU_DE")
        thanh_phan.append(("TV04_LUU_HOA_LOC_CHAM_CHU_DE", 0.4))
        ghi.append(f"Lưu Hóa Lộc tại {hoa_loc}, sao gắn chủ đề {loai}.")
    if hoa_ky in sao:
        luat.append("TV05_LUU_HOA_KY_CHAM_CHU_DE")
        thanh_phan.append(("TV05_LUU_HOA_KY_CHAM_CHU_DE", -0.5))
        ghi.append(f"Lưu Hóa Kỵ tại {hoa_ky}, sao gắn chủ đề {loai}.")

    valence = aggregate_valence(thanh_phan)
    if not thanh_phan:
        ghi.append("Không luật tối thiểu nào kích hoạt; tín hiệu trung lập.")

    mau_thuan_noi_bo = []
    dau = {1 if v > 0.12 else -1 for _, v in thanh_phan if abs(v) > 0.12}
    if len(dau) > 1:
        mau_thuan_noi_bo.append(
            "Các luật Tử Vi tối thiểu kích hoạt ngược dấu nhau: "
            + ", ".join(f"{ma}={v:+.2f}" for ma, v in thanh_phan)
        )
    return signal_tu_valence(
        "tu_vi", event, valence, luat, " ".join(ghi),
        mau_thuan_noi_bo=mau_thuan_noi_bo,
    )
