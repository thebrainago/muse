"""Adapter Human Design tối thiểu, tự viết.

Chỉ dùng các mốc chu kỳ cơ bản nêu trong đề J0173 (Thổ Tinh phản hồi khoảng
29 tuổi, Thiên Vương tinh đối khoảng 40-42 tuổi) cộng hai mốc chu kỳ thiên văn
thông dụng khác (Mộc Tinh phản hồi chu kỳ khoảng 12 năm, Khải Long phản hồi
khoảng 50 tuổi, Thổ Tinh phản hồi lần hai khoảng 58-60 tuổi). Không tính
bodygraph, cổng/kênh, type/authority; không dùng tài liệu thương mại Human
Design. Valence theo loại sự kiện là giả định thiết kế của J0173.

Thiếu giờ sinh -> khong_du_du_kien (chu kỳ cần mốc sinh chính xác).
Thiếu tọa độ nơi sinh -> độ mạnh nhân 0,8.
"""

from __future__ import annotations

from .common import (
    aggregate_valence,
    signal_thieu_du_kien,
    signal_tu_valence,
    tuoi_tai,
)

# (mã luật, tuổi bắt đầu, tuổi kết thúc, valence theo loại sự kiện, mô tả)
CHU_KY_CO_DINH = [
    (
        "HD01_THO_TINH_PHAN_HOI_1", 28.0, 30.5,
        {"su_nghiep": 0.5, "chuyen_noi_o": 0.45, "hoc_van": 0.4, "tai_loc": 0.25,
         "hon_nhan": -0.3, "ly_hon": -0.35, "suc_khoe": -0.25, "mat_nguoi_than": -0.2, "khac": 0.2},
        "Thổ Tinh phản hồi lần một (khoảng 29 tuổi): giai đoạn tái cấu trúc đời sống.",
    ),
    (
        "HD02_THIEN_VUONG_TINH_DOI", 40.0, 42.5,
        {"chuyen_noi_o": 0.55, "su_nghiep": 0.45, "ly_hon": -0.45, "hon_nhan": -0.35,
         "tai_loc": 0.2, "hoc_van": 0.35, "suc_khoe": -0.3, "mat_nguoi_than": -0.2, "khac": 0.25},
        "Thiên Vương tinh đối (khoảng 40-42 tuổi): giai đoạn biến động, đổi hướng.",
    ),
    (
        "HD03_KHAI_LONG_PHAN_HOI", 49.0, 51.5,
        {"suc_khoe": -0.4, "hoc_van": 0.35, "su_nghiep": 0.3, "hon_nhan": 0.25,
         "tai_loc": 0.15, "chuyen_noi_o": 0.2, "ly_hon": -0.2, "mat_nguoi_than": -0.3, "khac": 0.1},
        "Khải Long phản hồi (khoảng 50 tuổi): giai đoạn nhìn lại và chữa lành theo quy ước chu kỳ.",
    ),
    (
        "HD04_THO_TINH_PHAN_HOI_2", 57.5, 60.5,
        {"su_nghiep": -0.3, "suc_khoe": -0.35, "chuyen_noi_o": 0.3, "tai_loc": -0.15,
         "hon_nhan": 0.2, "ly_hon": -0.25, "hoc_van": 0.2, "mat_nguoi_than": -0.35, "khac": -0.1},
        "Thổ Tinh phản hồi lần hai (khoảng 58-60 tuổi): giai đoạn thu xếp lại vai trò.",
    ),
]
VALENCE_MOC_TINH = {
    "tai_loc": 0.5, "su_nghiep": 0.45, "hoc_van": 0.45, "hon_nhan": 0.35,
    "chuyen_noi_o": 0.3, "suc_khoe": 0.25, "ly_hon": 0.2, "mat_nguoi_than": 0.1, "khac": 0.25,
}


def signal(person: dict, event: dict) -> dict:
    if not person.get("gio_sinh"):
        return signal_thieu_du_kien(
            "human_design", event,
            "Thiếu giờ sinh nên không xác định được mốc chu kỳ; Human Design báo thiếu dữ kiện thay vì đoán.",
        )
    tuoi = tuoi_tai(person, event)
    loai = event["loai_su_kien"]
    luat: list[str] = []
    ghi: list[str] = [f"Tuổi tại sự kiện khoảng {tuoi:.1f}."]
    thanh_phan: list[tuple[str, float]] = []

    for ma, bat_dau, ket_thuc, bang, mo_ta in CHU_KY_CO_DINH:
        if bat_dau <= tuoi <= ket_thuc:
            luat.append(ma)
            thanh_phan.append((ma, bang[loai]))
            ghi.append(mo_ta)

    # Mộc Tinh phản hồi: chu kỳ khoảng 11,86 năm; cửa sổ ±0,6 năm quanh mốc.
    chu_ky_moc = 11.86
    moc_gan_nhat = round(tuoi / chu_ky_moc) * chu_ky_moc
    if tuoi >= 10 and abs(tuoi - moc_gan_nhat) <= 0.6:
        luat.append("HD05_MOC_TINH_PHAN_HOI")
        thanh_phan.append(("HD05_MOC_TINH_PHAN_HOI", VALENCE_MOC_TINH[loai]))
        ghi.append(f"Gần mốc Mộc Tinh phản hồi khoảng {moc_gan_nhat:.1f} tuổi.")

    valence = aggregate_valence(thanh_phan)
    if not thanh_phan:
        ghi.append("Ngoài các cửa sổ chu kỳ tối thiểu; tín hiệu trung lập.")

    mau_thuan_noi_bo = []
    dau = {1 if v > 0.12 else -1 for _, v in thanh_phan if abs(v) > 0.12}
    if len(dau) > 1:
        mau_thuan_noi_bo.append(
            "Các chu kỳ Human Design kích hoạt ngược dấu nhau: "
            + ", ".join(f"{ma}={v:+.2f}" for ma, v in thanh_phan)
        )

    he_so = 1.0
    if person.get("vi_do") is None or person.get("kinh_do") is None:
        he_so = 0.8
        ghi.append("Thiếu tọa độ nơi sinh: độ mạnh nhân 0,8.")
    ghi.append("Adapter chu kỳ tối thiểu, không tính bodygraph/cổng/kênh.")
    return signal_tu_valence(
        "human_design", event, valence, luat, " ".join(ghi),
        mau_thuan_noi_bo=mau_thuan_noi_bo, he_so_do_manh=he_so,
    )
