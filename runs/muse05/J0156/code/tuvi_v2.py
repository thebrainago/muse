# -*- coding: utf-8 -*-
"""
tuvi_v2.py — Engine lập lá số Tử Vi Đẩu Số (紫微斗數) v2, job J0155.

API bắt buộc:
    compute_tuvi_chart(dt_local, tz, lat, lon, gender, *,
                       hour_mode="true_solar", school="VN", late_zi="same_day") -> dict
    extract_tuvi_features(chart) -> dict
    tam_phuong_tu_chinh(chart, cung) -> dict

Quy ước chính (chi tiết trong ENGINE_README.md):
- Giờ sinh dùng Chân Thái Dương Thời (true solar time):
    TST = giờ đồng hồ + 4 phút × (lon − kinh tuyến chuẩn của múi giờ) + EoT
  với EoT (equation of time, phút) theo xấp xỉ NOAA:
    B = 360/365 × (N − 81) [độ], N = ngày trong năm
    EoT = 9.87·sin(2B) − 7.53·cos(B) − 1.5·sin(B)   [phút, apparent − mean]
  hour_mode="clock" bỏ toàn bộ hiệu chỉnh (chỉ dùng giờ đồng hồ).
- Lịch âm: tuyên bố theo UTC+7 (Việt Nam). Engine dùng thư viện `lunardate`
  (lịch Trung Quốc, UTC+8) làm nền và áp bảng hiệu chỉnh các cửa sổ VN≠TQ
  đã biết (1985 lệch cả tháng nhuận; các năm Tết lệch 1 ngày 1968, 1969,
  2007, 2030, 2053 — chỉ hiệu chỉnh ngày mùng 1 Tết). Ngoài các cửa sổ này
  hai lịch trùng nhau trên ~96% số ngày (nguồn: 123tool.online).
- Tháng nhuận: nửa đầu tháng nhuận (ngày 1–15) tính như tháng chính đó,
  nửa sau (16+) tính như tháng kế tiếp — quy ước phổ biến của iztro/Wicklune.
- Giờ Tý muộn (23:00–24:00): late_zi="same_day" (mặc định) giữ ngày âm &
  can ngày hiện tại; late_zi="next_day" chuyển sang ngày hôm sau.
- Tứ Hóa năm sinh: school="VN" (mặc định, phái Việt phổ biến) và
  school="CO" (Toàn Thư). Điểm khác đã biết: Nhâm Hóa Khoa Tả Phù (VN) /
  Thiên Phủ (CO); Tân Hóa Quyền Thái Dương (VN) / Thiên Lương (CO).
"""

import math
from datetime import datetime, date, timedelta, timezone

try:
    from zoneinfo import ZoneInfo
except Exception:  # pragma: no cover
    ZoneInfo = None

__all__ = ["compute_tuvi_chart", "extract_tuvi_features", "tam_phuong_tu_chinh"]

CAN = ["Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ", "Canh", "Tân", "Nhâm", "Quý"]
CHI = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi", "Thân", "Dậu", "Tuất", "Hợi"]

# Thứ tự 12 cung đi thuận (tăng địa chi) từ cung Mệnh: Mệnh ở chỉ số 0.
# Theo chiều ngược (giảm địa chi) từ Mệnh: Huynh Đệ, Phu Thê, Tử Tức, ...
PALACE_ORDER_FORWARD = ["Mệnh", "Phụ Mẫu", "Phúc Đức", "Điền Trạch", "Quan Lộc",
                        "Nô Bộc", "Thiên Di", "Tật Ách", "Tài Bạch", "Tử Tức",
                        "Phu Thê", "Huynh Đệ"]

MAJOR_STARS = ["Tử Vi", "Thiên Cơ", "Thái Dương", "Vũ Khúc", "Thiên Đồng",
               "Liêm Trinh", "Thiên Phủ", "Thái Âm", "Tham Lang", "Cự Môn",
               "Thiên Tướng", "Thiên Lương", "Thất Sát", "Phá Quân"]

MINOR_STARS = ["Tả Phù", "Hữu Bật", "Văn Xương", "Văn Khúc", "Lộc Tồn",
               "Kình Dương", "Đà La", "Thiên Khôi", "Thiên Việt", "Hỏa Tinh",
               "Linh Tinh", "Địa Không", "Địa Kiếp", "Thiên Mã",
               "Đào Hoa", "Hồng Loan", "Thiên Hình"]

# --- Nạp âm 30 cặp của vòng 60 can chi -> (tên nạp âm, ngũ hành, số cục) ---
_NAP_AM_ELEMENTS = [
    ("Hải Trung Kim", "Kim"), ("Lô Trung Hỏa", "Hỏa"), ("Đại Lâm Mộc", "Mộc"),
    ("Lộ Bàng Thổ", "Thổ"), ("Kiếm Phong Kim", "Kim"), ("Sơn Đầu Hỏa", "Hỏa"),
    ("Giản Hạ Thủy", "Thủy"), ("Thành Đầu Thổ", "Thổ"), ("Bạch Lạp Kim", "Kim"),
    ("Dương Liễu Mộc", "Mộc"), ("Tuyền Trung Thủy", "Thủy"), ("Ốc Thượng Thổ", "Thổ"),
    ("Phúc Đăng Hỏa", "Hỏa"), ("Tùng Bách Mộc", "Mộc"), ("Trường Lưu Thủy", "Thủy"),
    ("Sa Trung Kim", "Kim"), ("Sơn Hạ Hỏa", "Hỏa"), ("Bình Địa Mộc", "Mộc"),
    ("Bích Thượng Thổ", "Thổ"), ("Kim Bạch Kim", "Kim"), ("Phú Đăng Hỏa", "Hỏa"),
    ("Thiên Hà Thủy", "Thủy"), ("Đại Dịch Thổ", "Thổ"), ("Thoa Xuyến Kim", "Kim"),
    ("Tang Chá Mộc", "Mộc"), ("Đại Khê Thủy", "Thủy"), ("Sa Trung Thổ", "Thổ"),
    ("Thiên Thượng Hỏa", "Hỏa"), ("Thạch Lựu Mộc", "Mộc"), ("Đại Hải Thủy", "Thủy"),
]
_CUC_BY_ELEMENT = {"Thủy": ("Thủy Nhị Cục", 2), "Mộc": ("Mộc Tam Cục", 3),
                   "Kim": ("Kim Tứ Cục", 4), "Thổ": ("Thổ Ngũ Cục", 5),
                   "Hỏa": ("Hỏa Lục Cục", 6)}

# --- Tứ Hóa năm sinh theo can năm ---
# VN: bảng phái Việt phổ biến (khớp thientue.vn và iztro cho các can đã kiểm chứng).
# CO: Toàn Thư — chỉ khác VN ở hai điểm đã biết (Nhâm Khoa, Tân Quyền).
_SIHUA_VN = {
    "Giáp": ("Liêm Trinh", "Phá Quân", "Vũ Khúc", "Thái Dương"),
    "Ất": ("Thiên Cơ", "Thiên Lương", "Tử Vi", "Thái Âm"),
    "Bính": ("Thiên Đồng", "Thiên Cơ", "Văn Xương", "Liêm Trinh"),
    "Đinh": ("Thái Âm", "Thiên Đồng", "Thiên Cơ", "Cự Môn"),
    "Mậu": ("Tham Lang", "Thái Âm", "Hữu Bật", "Thiên Cơ"),
    "Kỷ": ("Vũ Khúc", "Tham Lang", "Thiên Lương", "Văn Khúc"),
    "Canh": ("Thái Dương", "Vũ Khúc", "Thái Âm", "Thiên Lương"),
    "Tân": ("Cự Môn", "Thái Dương", "Văn Khúc", "Văn Xương"),
    "Nhâm": ("Thiên Lương", "Tử Vi", "Tả Phù", "Vũ Khúc"),
    "Quý": ("Phá Quân", "Cự Môn", "Thái Âm", "Tham Lang"),
}
_SIHUA_CO = dict(_SIHUA_VN)
_SIHUA_CO["Tân"] = ("Cự Môn", "Thiên Lương", "Văn Khúc", "Văn Xương")   # Quyền: Thiên Lương (CO)
_SIHUA_CO["Nhâm"] = ("Thiên Lương", "Tử Vi", "Thiên Phủ", "Vũ Khúc")    # Khoa: Thiên Phủ (CO)
_SIHUA_NAMES = ("Hóa Lộc", "Hóa Quyền", "Hóa Khoa", "Hóa Kỵ")

# --- Độ sáng miếu/vượng/đắc/bình/hãm của 14 chính tinh theo 12 địa chi ---
# Nguồn: bảng công khai tuvivan... (tuvivanhan.vn, ghi "theo Thái Thứ Lang")
# trùng khớp bảng lasochuan.com. Các bảng khác xếp khác vài ô (xem KHOANG_TRONG).
_BRIGHTNESS = {
    #          Tý  Sửu Dần Mão Thìn Tỵ  Ngọ  Mùi Thân Dậu Tuất Hợi
    "Tử Vi":     "B B M B V M M Đ M B V B".split(),
    "Thiên Cơ":  "Đ Đ H M M V Đ Đ V M M H".split(),
    "Thái Dương": "H Đ V V V M M Đ H H H H".split(),
    "Vũ Khúc":   "V M V Đ M H V M V Đ M H".split(),
    "Thiên Đồng": "V H M Đ H Đ H H M H H Đ".split(),
    "Liêm Trinh": "V Đ V H M H V Đ V H M H".split(),
    "Thiên Phủ": "M B M B V Đ M Đ M B V Đ".split(),
    "Thái Âm":   "V Đ H H H H H Đ V M M M".split(),
    "Tham Lang": "H M Đ H V H H M Đ H V H".split(),
    "Cự Môn":    "V H V M H H V H Đ M H Đ".split(),
    "Thiên Tướng": "V Đ M H V Đ V Đ M H V Đ".split(),
    "Thiên Lương": "V Đ V V M H M Đ V H M H".split(),
    "Thất Sát":  "M Đ M H H V M Đ M H H V".split(),
    "Phá Quân":  "M V H H Đ H M V H H Đ H".split(),
}
_BRIGHTNESS_FULL = {"M": "Miếu", "V": "Vượng", "Đ": "Đắc", "B": "Bình", "H": "Hãm"}

# Lộc Tồn theo can năm; Kình Dương = Lộc+1, Đà La = Lộc−1
_LOC_TON = {"Giáp": 2, "Ất": 3, "Bính": 5, "Đinh": 6, "Mậu": 5,
            "Kỷ": 6, "Canh": 8, "Tân": 9, "Nhâm": 11, "Quý": 0}
# Thiên Khôi / Thiên Việt theo can năm
_THIEN_KHOI = {"Giáp": 1, "Ất": 0, "Bính": 11, "Đinh": 11, "Mậu": 1,
               "Kỷ": 0, "Canh": 1, "Tân": 6, "Nhâm": 3, "Quý": 3}
_THIEN_VIET = {"Giáp": 7, "Ất": 8, "Bính": 9, "Đinh": 9, "Mậu": 7,
               "Kỷ": 8, "Canh": 7, "Tân": 2, "Nhâm": 5, "Quý": 5}
# Hỏa Tinh/Linh Tinh khởi điểm (tại giờ Tý) theo nhóm chi năm
_HOA_START = {0: 1, 1: 1, 2: 1, 3: 3, 4: 8, 5: 5, 6: 5, 7: 5, 8: 2, 9: 5, 10: 1, 11: 9}
# nhóm chi năm: Dần Ngọ Tuất=0, Thân Tý Thìn=1, Tỵ Dậu Sửu=2, Hợi Mão Mùi=3 (xem _year_group)
_LINH_START_BY_GROUP = {0: 3, 1: 10, 2: 10, 3: 10}
_HOA_START_BY_GROUP = {0: 1, 1: 2, 2: 3, 3: 9}
# Đào Hoa theo chi năm; Hồng Loan = (3 − chi năm) mod 12
_DAO_HOA_BY_YEAR_CHI = {2: 3, 6: 3, 10: 3, 8: 9, 0: 9, 4: 9, 5: 6, 9: 6, 1: 6, 11: 0, 3: 0, 7: 0}

# Mệnh chủ theo chi cung Mệnh; Thân chủ theo chi năm
_MENH_CHU = {0: "Tham Lang", 1: "Cự Môn", 2: "Lộc Tồn", 3: "Văn Khúc",
             4: "Liêm Trinh", 5: "Vũ Khúc", 6: "Phá Quân", 7: "Vũ Khúc",
             8: "Văn Xương", 9: "Thiên Cơ", 10: "Thiên Lương", 11: "Thiên Đồng"}
_THAN_CHU = {0: "Hỏa Tinh", 1: "Thiên Tướng", 2: "Thiên Lương", 3: "Thiên Đồng",
             4: "Văn Xương", 5: "Thiên Cơ", 6: "Hỏa Tinh", 7: "Thiên Tướng",
             8: "Thiên Lương", 9: "Thiên Đồng", 10: "Văn Xương", 11: "Thiên Cơ"}

# Mốc can ngày: 2000-08-16 là ngày Bính Ngọ (chỉ số 42 trong vòng 60).
_DAY_ANCHOR_DATE = date(2000, 8, 16)
_DAY_ANCHOR_INDEX = 42


def _sexagenary_index(stem, branch):
    for n in range(60):
        if n % 10 == stem and n % 12 == branch:
            return n
    raise ValueError("can chi không hợp lệ")


def _gan_chi(stem, branch):
    return CAN[stem] + " " + CHI[branch]


def _equation_of_time_minutes(d):
    """Phương trình thời gian (phút) theo xấp xỉ NOAA. apparent − mean."""
    n = d.timetuple().tm_yday
    b = math.radians(360.0 / 365.0 * (n - 81))
    return 9.87 * math.sin(2 * b) - 7.53 * math.cos(b) - 1.5 * math.sin(b)


def _tz_offset_and_meridian(dt_local, tz):
    """Trả (offset_hours, kinh_tuyến_chuẩn). tz: tên IANA hoặc số giờ UTC."""
    if isinstance(tz, str):
        if ZoneInfo is None:
            raise ValueError("cần zoneinfo để dùng tz IANA")
        zi = ZoneInfo(tz)
        aware = dt_local.replace(tzinfo=zi)
        off = aware.utcoffset()
        hours = off.total_seconds() / 3600.0 if off else 0.0
        return hours, hours * 15.0
    hours = float(tz)
    return hours, hours * 15.0


# ---------------------------------------------------------------------------
# Âm lịch: nền lunardate (UTC+8) + hiệu chỉnh cửa sổ VN≠TQ đã biết
# ---------------------------------------------------------------------------
# Tết VN sớm hơn TQ 1 ngày: năm -> ngày Tết VN (dương lịch).
# Nguồn: 123tool.online / lichvansu.com (thuật toán Hồ Ngọc Đức).
_VN_TET_EARLY = {1968: date(1968, 1, 29), 1969: date(1969, 2, 16),
                 2007: date(2007, 2, 17), 2030: date(2030, 2, 2),
                 2053: date(2053, 2, 1)}


def _solar_to_lunar_vn(solar_date):
    """Đổi ngày dương -> (năm, tháng, ngày, nhuận) theo lịch VN (UTC+7).

    Dùng lunardate (TQ/UTC+8) làm nền; hiệu chỉnh:
    - Cửa sổ 1985: Tết VN 21/01/1985 (TQ 20/02/1985), VN nhuận tháng 2/1985,
      TQ nhuận tháng 10/1984. Ánh xạ toàn năm âm 1985 theo cửa sổ ngày.
    - Các năm Tết lệch 1 ngày (1968, 1969, 2007, 2030, 2053): ngày Tết VN
      được gán (năm,1,1). Các ngày còn lại trong tháng giêng của các năm này
      có thể lệch 1 ngày so với TQ — ghi trong KHOANG_TRONG.md.
    """
    from lunardate import LunarDate
    ld = LunarDate.from_solar_date(solar_date.year, solar_date.month, solar_date.day)
    y, m, d, leap = ld.year, ld.month, ld.day, bool(ld.isLeapMonth)

    # --- Hiệu chỉnh cửa sổ 1985 ---
    if date(1985, 1, 21) <= solar_date < date(1986, 2, 9):
        if solar_date < date(1985, 2, 20):
            # VN tháng giêng 1985 (TQ vẫn là tháng 12 năm 1984)
            return 1985, 1, (solar_date - date(1985, 1, 21)).days + 1, False
        # Từ 20/02/1985: TQ tháng 1 = VN tháng 2; TQ tháng 2 = VN nhuận tháng 2;
        # TQ tháng k (3..12) = VN tháng k.
        if leap:  # không xảy ra trong cửa sổ này ở lịch TQ, vẫn phòng thủ
            return 1985, m, d, True
        if m == 1:
            return 1985, 2, d, False
        if m == 2:
            return 1985, 2, d, True
        return 1985, m, d, False

    # --- Tết lệch 1 ngày ---
    for yr, tet in _VN_TET_EARLY.items():
        if solar_date == tet:
            return yr, 1, 1, False
    return y, m, d, leap


def _effective_month(month, day, is_leap):
    """Tháng hiệu lực để an cung: tháng nhuận, ngày 1–15 tính tháng đó,
    ngày 16+ tính tháng sau (quy ước iztro/Wicklune)."""
    if is_leap and day >= 16:
        return month + 1 if month < 12 else 1
    return month


def _year_group(year_branch):
    """Nhóm chi năm cho Thiên Mã/Hỏa/Linh/Đào Hoa: 0=DầnNgọTuất 1=ThânTýThìn
    2=TỵDậuSửu 3=HợiMãoMùi."""
    if year_branch in (2, 6, 10):
        return 0
    if year_branch in (8, 0, 4):
        return 1
    if year_branch in (5, 9, 1):
        return 2
    return 3


def _thien_ma_branch(year_branch):
    return {0: 8, 1: 2, 2: 11, 3: 5}[_year_group(year_branch)]


def compute_tuvi_chart(dt_local, tz, lat, lon, gender, *, hour_mode="true_solar",
                       school="VN", late_zi="same_day"):
    """Lập lá số Tử Vi Đẩu Số v2.

    dt_local: datetime giờ đồng hồ nơi sinh (naive = giờ địa phương tại tz).
    tz: tên IANA (vd "Asia/Bangkok") hoặc độ lệch UTC dạng số (vd 7).
    lat, lon: vĩ độ/kinh độ thập phân (bắc/đông dương). lat chỉ để ghi nhận,
              không dùng trong phép an sao (giờ Tý–Hợi chỉ cần kinh độ).
    gender: "nam" hoặc "nu".
    hour_mode: "true_solar" (mặc định, Chân Thái Dương Thời) hoặc "clock".
    school: "VN" (mặc định) hoặc "CO" cho Tứ Hóa năm sinh.
    late_zi: "same_day" (mặc định) hoặc "next_day" cho giờ 23:00–24:00.
    """
    if hour_mode not in ("true_solar", "clock"):
        raise ValueError("hour_mode phải là 'true_solar' hoặc 'clock'")
    if school not in ("VN", "CO"):
        raise ValueError("school phải là 'VN' hoặc 'CO'")
    if late_zi not in ("same_day", "next_day"):
        raise ValueError("late_zi phải là 'same_day' hoặc 'next_day'")
    if gender not in ("nam", "nu"):
        raise ValueError("gender phải là 'nam' hoặc 'nu'")

    offset_hours, meridian = _tz_offset_and_meridian(dt_local, tz)
    eot = _equation_of_time_minutes(dt_local.date())
    lon_corr = 4.0 * (float(lon) - meridian)  # phút
    if hour_mode == "true_solar":
        tst = dt_local + timedelta(minutes=lon_corr + eot)
    else:
        tst = dt_local

    # Ngày dùng để đổi âm lịch & tính can ngày (xử lý giờ Tý muộn)
    chart_date = tst.date()
    late_zi_applied = False
    if tst.hour >= 23 and late_zi == "next_day":
        chart_date = chart_date + timedelta(days=1)
        late_zi_applied = True

    ly, lm, ld_, is_leap = _solar_to_lunar_vn(chart_date)
    eff_month = _effective_month(lm, ld_, is_leap)

    # --- Can chi năm/tháng/ngày/giờ ---
    year_stem = (ly - 4) % 10
    year_branch = (ly - 4) % 12
    # Tháng giêng = Dần; can tháng giêng theo Ngũ Hổ Độn
    dan_month_stem = (2 + (year_stem % 5) * 2) % 10
    month_stem = (dan_month_stem + eff_month - 1) % 10
    month_branch = (2 + eff_month - 1) % 12
    day_index = (chart_date.toordinal() - _DAY_ANCHOR_DATE.toordinal()
                 + _DAY_ANCHOR_INDEX) % 60
    day_stem, day_branch = day_index % 10, day_index % 12
    hour_branch = ((tst.hour + 1) // 2) % 12
    # Can giờ theo can ngày (Ngũ Thử Độn): ngày Giáp/Kỷ -> Tý giờ Giáp...
    hour_stem_base = (day_stem % 5) * 2
    hour_stem = (hour_stem_base + hour_branch) % 10

    # --- Cung Mệnh / cung Thân ---
    month_base_branch = (2 + eff_month - 1) % 12  # chi của tháng sinh (Dần=tháng giêng)
    menh_branch = (month_base_branch - hour_branch) % 12
    than_branch = (month_base_branch + hour_branch) % 12

    # --- Can 12 cung (Ngũ Hổ Độn từ Dần) và Cục theo nạp âm cung Mệnh ---
    def palace_stem(branch):
        return (dan_month_stem + ((branch - 2) % 12)) % 10

    menh_stem = palace_stem(menh_branch)
    menh_idx60 = _sexagenary_index(menh_stem, menh_branch)
    nap_am_name, nap_am_elem = _NAP_AM_ELEMENTS[menh_idx60 // 2]
    cuc_name, cuc_num = _CUC_BY_ELEMENT[nap_am_elem]

    # --- An Tử Vi theo cục & ngày âm ---
    # Quy tắc cổ điển: k = ceil(ngày/cục), rem = k*cục − ngày.
    # Từ Dần đi thuận (k−1) bước; nếu rem chẵn đi tiếp rem bước thuận,
    # nếu rem lẻ đi nghịch rem bước. (Đối chiếu bảng Tử Vi theo ngày/cục
    # của tuvikeuoanhtran.com và x-iztro: khớp 150/150 ô — xem TEST_REPORT.)
    q = -(-ld_ // cuc_num)  # ceil
    rem = q * cuc_num - ld_
    _off = (q - 1) + rem if rem % 2 == 0 else (q - 1) - rem
    tuvi_branch = (2 + _off) % 12
    # Thiên Phủ đối xứng qua trục Dần–Thân: offset từ Dần đảo ngược
    t_offset = (tuvi_branch - 2) % 12
    thien_phu_branch = (2 + ((12 - t_offset) % 12)) % 12

    major_at = {b: [] for b in range(12)}
    def put(star, branch):
        major_at[branch % 12].append(star)

    put("Tử Vi", tuvi_branch)
    put("Thiên Cơ", tuvi_branch - 1)
    put("Thái Dương", tuvi_branch - 3)
    put("Vũ Khúc", tuvi_branch - 4)
    put("Thiên Đồng", tuvi_branch - 5)
    put("Liêm Trinh", tuvi_branch - 8)
    put("Thiên Phủ", thien_phu_branch)
    put("Thái Âm", thien_phu_branch + 1)
    put("Tham Lang", thien_phu_branch + 2)
    put("Cự Môn", thien_phu_branch + 3)
    put("Thiên Tướng", thien_phu_branch + 4)
    put("Thiên Lương", thien_phu_branch + 5)
    put("Thất Sát", thien_phu_branch + 6)
    put("Phá Quân", thien_phu_branch + 10)

    # --- Tứ Hóa năm sinh ---
    sihua_table = _SIHUA_VN if school == "VN" else _SIHUA_CO
    loc, quyen, khoa, ky = sihua_table[CAN[year_stem]]
    sihua = {"Hóa Lộc": loc, "Hóa Quyền": quyen, "Hóa Khoa": khoa, "Hóa Kỵ": ky}
    star_to_hua = {}
    for hua_name, star in sihua.items():
        star_to_hua.setdefault(star, []).append(hua_name)

    # --- Phụ tinh ---
    minor_at = {b: [] for b in range(12)}
    def putm(star, branch):
        minor_at[branch % 12].append(star)

    # Theo tháng (tháng hiệu lực): Tả Phù, Hữu Bật, Thiên Hình
    putm("Tả Phù", (eff_month + 3) % 12)
    putm("Hữu Bật", (11 - eff_month) % 12)
    putm("Thiên Hình", (eff_month + 8) % 12)
    # Theo giờ: Văn Xương (Tuất khởi Tý, nghịch), Văn Khúc (Thìn khởi Tý, thuận),
    # Địa Kiếp (Hợi khởi Tý, thuận), Địa Không (Hợi khởi Tý, nghịch)
    putm("Văn Xương", (10 - hour_branch) % 12)
    putm("Văn Khúc", (4 + hour_branch) % 12)
    putm("Địa Kiếp", (11 + hour_branch) % 12)
    putm("Địa Không", (11 - hour_branch) % 12)
    # Theo can năm: Lộc Tồn, Kình Dương, Đà La, Thiên Khôi, Thiên Việt
    loc_branch = _LOC_TON[CAN[year_stem]]
    putm("Lộc Tồn", loc_branch)
    putm("Kình Dương", loc_branch + 1)
    putm("Đà La", loc_branch - 1)
    putm("Thiên Khôi", _THIEN_KHOI[CAN[year_stem]])
    putm("Thiên Việt", _THIEN_VIET[CAN[year_stem]])
    # Theo chi năm: Thiên Mã, Hỏa Tinh, Linh Tinh, Đào Hoa, Hồng Loan
    putm("Thiên Mã", _thien_ma_branch(year_branch))
    grp = _year_group(year_branch)
    putm("Hỏa Tinh", (_HOA_START_BY_GROUP[grp] + hour_branch) % 12)
    putm("Linh Tinh", (_LINH_START_BY_GROUP[grp] + hour_branch) % 12)
    putm("Đào Hoa", _DAO_HOA_BY_YEAR_CHI[year_branch])
    putm("Hồng Loan", (3 - year_branch) % 12)

    # --- Dựng 12 cung (thứ tự chi Tý..Hợi) ---
    palaces = []
    for branch in range(12):
        rel = (menh_branch - branch) % 12  # 0=Mệnh, 1=Huynh Đệ, ... 11=Phụ Mẫu
        name = PALACE_ORDER_FORWARD[(-rel) % 12] if False else None
        # PALACE_ORDER_FORWARD đi thuận từ Mệnh: Phụ Mẫu = Mệnh+1 (rel=11)
        name = PALACE_ORDER_FORWARD[(12 - rel) % 12] if rel != 0 else "Mệnh"
        stem = palace_stem(branch)
        majors = []
        for s in major_at[branch]:
            code = _BRIGHTNESS[s][branch]
            majors.append({"ten": s, "do_sang": _BRIGHTNESS_FULL[code],
                           "do_sang_ma": code,
                           "tu_hoa": star_to_hua.get(s, [])})
        minors = []
        for s in minor_at[branch]:
            minors.append({"ten": s, "tu_hoa": star_to_hua.get(s, [])})
        hua_here = [h for h, st in sihua.items()
                    if st in major_at[branch] or st in minor_at[branch]]
        palaces.append({
            "chi_idx": branch, "chi": CHI[branch],
            "can": CAN[stem], "can_chi": _gan_chi(stem, branch),
            "ten_cung": name,
            "chinh_tinh": majors,
            "phu_tinh": minors,
            "tu_hoa": hua_here,
            "la_cung_menh": branch == menh_branch,
            "la_cung_than": branch == than_branch,
        })

    menh_majors = [m["ten"] for m in palaces[menh_branch]["chinh_tinh"]]
    menh_vo_chinh_dieu = len(menh_majors) == 0
    doi_cung_branch = (menh_branch + 6) % 12
    doi_cung_majors = [m["ten"] for m in palaces[doi_cung_branch]["chinh_tinh"]]

    def has_any(stars, group):
        return any(s in stars for s in group)

    cach_cuc = {
        "Tu_Phu_Vu_Tuong": has_any(menh_majors, ["Tử Vi", "Thiên Phủ", "Vũ Khúc", "Thiên Tướng"]),
        "Sat_Pha_Tham": has_any(menh_majors, ["Thất Sát", "Phá Quân", "Tham Lang"]),
        "Co_Nguyet_Dong_Luong": has_any(menh_majors, ["Thiên Cơ", "Thái Âm", "Thiên Đồng", "Thiên Lương"]),
        "Cu_Nhat": has_any(menh_majors, ["Cự Môn", "Thái Dương"]),
        "Nhat_Nguyet_Tinh_Minh": ("Thái Dương" in menh_majors and "Thái Âm" in menh_majors),
        "Menh_Vo_Chinh_Dieu": menh_vo_chinh_dieu,
        "Menh_Vo_Chinh_Dieu_muon_cung_xung_chieu": doi_cung_majors if menh_vo_chinh_dieu else [],
    }
    # Cờ Tứ Hóa theo cung
    tu_hoa_theo_cung = {}
    for p in palaces:
        if p["tu_hoa"]:
            tu_hoa_theo_cung[p["ten_cung"]] = p["tu_hoa"]
    cach_cuc["Tu_Hoa_theo_cung"] = tu_hoa_theo_cung

    chart = {
        "gender": gender, "school": school, "hour_mode": hour_mode,
        "late_zi": late_zi, "late_zi_applied_next_day": late_zi_applied,
        "input": {"dt_local": dt_local.isoformat(), "tz": str(tz),
                  "lat": lat, "lon": lon},
        "tz_offset_hours": offset_hours,
        "standard_meridian": meridian,
        "lon_correction_minutes": round(lon_corr, 3),
        "equation_of_time_minutes": round(eot, 3),
        "clock_time": dt_local.isoformat(),
        "true_solar_time": tst.isoformat(),
        "chart_solar_date": chart_date.isoformat(),
        "lunar": {"year": ly, "month": lm, "day": ld_, "is_leap": is_leap,
                  "effective_month": eff_month},
        "can_chi": {
            "nam": {"can": CAN[year_stem], "chi": CHI[year_branch],
                    "gan_chi": _gan_chi(year_stem, year_branch)},
            "thang": {"can": CAN[month_stem], "chi": CHI[month_branch],
                      "gan_chi": _gan_chi(month_stem, month_branch)},
            "ngay": {"can": CAN[day_stem], "chi": CHI[day_branch],
                     "gan_chi": _gan_chi(day_stem, day_branch)},
            "gio": {"can": CAN[hour_stem], "chi": CHI[hour_branch],
                    "gan_chi": _gan_chi(hour_stem, hour_branch)},
        },
        "menh_chi_idx": menh_branch, "menh_chi": CHI[menh_branch],
        "menh_can_chi": _gan_chi(menh_stem, menh_branch),
        "than_chi_idx": than_branch, "than_chi": CHI[than_branch],
        "menh_chu": _MENH_CHU[menh_branch], "than_chu": _THAN_CHU[year_branch],
        "cuc": {"ten": cuc_name, "so": cuc_num, "nap_am": nap_am_name,
                "nap_am_hanh": nap_am_elem},
        "tu_vi_chi": CHI[tuvi_branch], "tu_vi_chi_idx": tuvi_branch,
        "thien_phu_chi": CHI[thien_phu_branch],
        "thien_phu_chi_idx": thien_phu_branch,
        "tu_hoa_nam_sinh": {"school": school, "can_nam": CAN[year_stem],
                            "Hóa Lộc": loc, "Hóa Quyền": quyen,
                            "Hóa Khoa": khoa, "Hóa Kỵ": ky},
        "palaces": palaces,
        "cach_cuc": cach_cuc,
    }
    return chart


def _palace_by_name(chart, cung):
    for p in chart["palaces"]:
        if p["ten_cung"] == cung:
            return p
    # Cho phép truyền địa chi, vd "Tý"
    for p in chart["palaces"]:
        if p["chi"] == cung:
            return p
    raise ValueError(f"không tìm thấy cung: {cung}")


def tam_phuong_tu_chinh(chart, cung):
    """Tam phương tứ chính của một cung: bản cung + 2 cung tam hợp + cung xung chiếu.

    cung: tên cung (vd "Mệnh") hoặc địa chi (vd "Tý").
    Trả dict gồm 4 cung liên quan và toàn bộ sao trong các cung đó.
    """
    base = _palace_by_name(chart, cung)
    b = base["chi_idx"]
    branches = [b, (b + 4) % 12, (b + 8) % 12, (b + 6) % 12]
    labels = ["ban_cung", "tam_hop_1", "tam_hop_2", "xung_chieu"]
    by_branch = {p["chi_idx"]: p for p in chart["palaces"]}
    cung_list = []
    all_major, all_minor, all_hua = [], [], {}
    for lab, br in zip(labels, branches):
        p = by_branch[br]
        cung_list.append({"loai": lab, "ten_cung": p["ten_cung"],
                          "chi": p["chi"], "chi_idx": br,
                          "can_chi": p["can_chi"],
                          "chinh_tinh": [m["ten"] for m in p["chinh_tinh"]],
                          "phu_tinh": [m["ten"] for m in p["phu_tinh"]],
                          "tu_hoa": p["tu_hoa"]})
        all_major += [m["ten"] for m in p["chinh_tinh"]]
        all_minor += [m["ten"] for m in p["phu_tinh"]]
        for h in p["tu_hoa"]:
            all_hua[h] = p["ten_cung"]
    return {"cung": base["ten_cung"], "chi": base["chi"],
            "cac_cung": cung_list,
            "chinh_tinh": all_major, "phu_tinh": all_minor,
            "tu_hoa_theo_cung": all_hua}


def _slug(name):
    import unicodedata
    s = unicodedata.normalize("NFD", name)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.replace("đ", "d").replace("Đ", "D").lower()
    return "".join(ch if ch.isalnum() else "_" for ch in s).strip("_")


def extract_tuvi_features(chart):
    """Đặc trưng phẳng (0/1 và phân loại) từ lá số, dùng cho thống kê sau này."""
    f = {}
    f["menh_chi"] = chart["menh_chi"]
    f["than_chi"] = chart["than_chi"]
    f["menh_can_chi"] = chart["menh_can_chi"]
    f["menh_chu"] = chart["menh_chu"]
    f["than_chu"] = chart["than_chu"]
    f["cuc_ten"] = chart["cuc"]["ten"]
    f["cuc_so"] = chart["cuc"]["so"]
    f["can_nam"] = chart["can_chi"]["nam"]["can"]
    f["chi_nam"] = chart["can_chi"]["nam"]["chi"]
    f["thang_am_hieu_luc"] = chart["lunar"]["effective_month"]
    f["la_thang_nhuan"] = 1 if chart["lunar"]["is_leap"] else 0
    f["menh_vo_chinh_dieu"] = 1 if chart["cach_cuc"]["Menh_Vo_Chinh_Dieu"] else 0

    by_name = {p["ten_cung"]: p for p in chart["palaces"]}

    # Chính tinh tại Mệnh (0/1 từng sao) + độ sáng
    menh = by_name["Mệnh"]
    menh_stars = {m["ten"]: m for m in menh["chinh_tinh"]}
    for s in MAJOR_STARS:
        f[f"menh_co_{_slug(s)}"] = 1 if s in menh_stars else 0
        f[f"menh_{_slug(s)}_do_sang"] = menh_stars[s]["do_sang"] if s in menh_stars else ""
    f["menh_chinh_tinh"] = ",".join(m["ten"] for m in menh["chinh_tinh"])

    # Chính tinh tại tam phương tứ chính Mệnh
    tp = tam_phuong_tu_chinh(chart, "Mệnh")
    f["tp_menh_chinh_tinh"] = ",".join(tp["chinh_tinh"])
    for s in MAJOR_STARS:
        f[f"tp_menh_co_{_slug(s)}"] = 1 if s in tp["chinh_tinh"] else 0

    # Tứ Hóa năm sinh rơi vào cung nào
    th = chart["tu_hoa_nam_sinh"]
    for hua in _SIHUA_NAMES:
        star = th[hua]
        palace_name = ""
        for p in chart["palaces"]:
            names = [m["ten"] for m in p["chinh_tinh"]] + [m["ten"] for m in p["phu_tinh"]]
            if star in names:
                palace_name = p["ten_cung"]
                break
        f[f"tu_hoa_{_slug(hua)}_sao"] = star
        f[f"tu_hoa_{_slug(hua)}_cung"] = palace_name

    # Phụ tinh/sát tinh tại các cung trọng điểm
    for cung in ["Mệnh", "Tài Bạch", "Quan Lộc", "Phu Thê", "Phúc Đức"]:
        p = by_name[cung]
        present = {m["ten"] for m in p["phu_tinh"]}
        for s in MINOR_STARS:
            f[f"{_slug(cung)}_co_{_slug(s)}"] = 1 if s in present else 0
        f[f"{_slug(cung)}_phu_tinh"] = ",".join(m["ten"] for m in p["phu_tinh"])
        f[f"{_slug(cung)}_chinh_tinh"] = ",".join(m["ten"] for m in p["chinh_tinh"])

    # Cờ cách cục
    for k, v in chart["cach_cuc"].items():
        if isinstance(v, bool):
            f[f"cach_cuc_{_slug(k)}"] = 1 if v else 0
    return f
