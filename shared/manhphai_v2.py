# -*- coding: utf-8 -*-
"""manhphai_v2 — engine Manh Phái đợt 2 (J0151, alias muse05).

Chỉ dùng thư viện chuẩn Python (>=3.9, cần zoneinfo). Xem runs/muse05/J0151/QUY_UOC.md
để biết mọi quy ước và nguồn sách. API đã đăng ký trước trong DANG_KY_TRUOC.md
(commit fe3ec886a8603657c434bc941ba3631d565fb0c6).

Khái niệm: Chân Thái Dương Thời (真太阳时) = giờ đồng hồ địa phương + hiệu chỉnh
kinh độ 4 phút/độ + phương trình thời gian (EoT). Năm đổi theo Lập Xuân, Tháng đổi
theo 12 Tiết, đều theo kinh độ hoàng đạo Mặt Trời (Meeus độ chính xác thấp).
Thể–Dụng, Tân–Chủ (宾主), Tác Công (做功): Chế/Hợp/Hóa công, Khai Mộ/Khố, Phản Cục.
"""
from __future__ import annotations

import math
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# ---------------------------------------------------------------- hằng số căn bản
STEMS = "甲乙丙丁戊己庚辛壬癸"          # Giáp Ất Bính Đinh Mậu Kỷ Canh Tân Nhâm Quý
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"     # Tý Sửu Dần Mão Thìn Tỵ Ngọ Mùi Thân Dậu Tuất Hợi
EL_NAMES = ["mộc", "hỏa", "thổ", "kim", "thủy"]   # 0..4
STEM_EL = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
BR_EL = [4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4]
# Tàng can (thứ tự: bản khí trước) — bảng phổ biến, khớp thang_luc v1 đợt 1.
HIDDEN = {0: [9], 1: [5, 9, 7], 2: [0, 2, 4], 3: [1], 4: [4, 1, 9], 5: [2, 6, 4],
          6: [3, 5], 7: [5, 3, 1], 8: [6, 8, 4], 9: [7], 10: [4, 7, 3], 11: [8, 0]}
KE = {0: 2, 2: 4, 4: 1, 1: 3, 3: 0}       # khắc: mộc>thổ>thủy>hỏa>kim>mộc
SHENG = {0: 1, 1: 2, 2: 3, 3: 4, 4: 0}    # sinh
STEM_HE = {(0, 5): 2, (1, 6): 3, (2, 7): 4, (3, 8): 0, (4, 9): 1}  # can hợp -> ngũ hành hóa
BR_LIUHE = {(0, 1): 2, (2, 11): 0, (3, 10): 1, (4, 9): 3, (5, 8): 4, (6, 7): 2}
BR_XUNG = {(0, 6), (1, 7), (2, 8), (3, 9), (4, 10), (5, 11)}
# Tam hợp: (3 chi, ngũ hành cục)
BR_SANHOP = [((8, 0, 4), 4), ((2, 6, 10), 1), ((5, 9, 1), 3), ((11, 3, 7), 0)]
# Tam hình + tự hình (theo sách Manh Phái hiện đại)
BR_XING_GROUPS = [(1, 10, 7), (2, 5, 8)]       # Sửu-Tuất-Mùi, Dần-Tỵ-Thân
BR_XING_PAIRS = {(0, 3)}                        # Tý-Mão hình
TU_HINH = {2, 10, 1, 7}                         # Thìn Tuất Sửu Mùi tự hình
KHO = {2, 10, 1, 7}                             # tứ khố
KHO_CHINH = {2: 4, 10: 4, 1: 5, 7: 5}           # tàng can chính của khố (Thìn/Tuất: Mậu, Sửu/Mùi: Kỷ)
KHO_XUNG = {2: 10, 10: 2, 1: 7, 7: 1}
LOC = {0: 2, 1: 3, 2: 5, 3: 6, 4: 5, 5: 6, 6: 8, 7: 9, 8: 11, 9: 0}  # lộc của nhật can
POS_NAMES = ["nien", "nguyet", "nhat", "thoi"]   # niên nguyệt nhật thời
CHU_POS = {2, 3}                                  # Chủ = Nhật + Thời


def gz_name(stem: int, branch: int) -> str:
    return STEMS[stem] + BRANCHES[branch]


def luc_than(stem: int, day_stem: int) -> str:
    """Lục thân của một can (hoặc tàng can) so với nhật can."""
    el, d_el = STEM_EL[stem], STEM_EL[day_stem]
    same_polarity = (stem % 2) == (day_stem % 2)
    if el == d_el:
        return "ty_kien" if same_polarity else "cuop_tai"
    if SHENG[el] == d_el:                        # el sinh nhật can -> Ấn
        return "thien_an" if same_polarity else "chinh_an"
    if SHENG[d_el] == el:                        # nhật can sinh el -> Thực Thương
        return "thuc_than" if same_polarity else "thuong_quan"
    if KE[d_el] == el:                           # nhật can khắc el -> Tài
        return "thien_tai" if same_polarity else "chinh_tai"
    return "that_sat" if same_polarity else "chinh_quan"   # el khắc nhật can


def el_luc_than(el: int, day_stem: int) -> str:
    """Lục thân theo ngũ hành (dùng cho chi/khố): lấy can đại diện cùng hành, cùng dương."""
    rep = next(s for s in range(10) if STEM_EL[s] == el and s % 2 == 0)
    return luc_than(rep, day_stem)


# ------------------------------------------------------- phương trình thời gian (EoT)
def equation_of_time_minutes(dt: datetime) -> float:
    """EoT theo xấp xỉ NOAA: B = 360/365*(N-81) (độ);
    EoT = 9.87*sin(2B) - 7.53*cos(B) - 1.5*sin(B)  (phút).
    Dương = Mặt Trời sớm hơn giờ trung bình. Kiểm mốc: 11/2≈-14,2; 15/5≈+3,7;
    26/7≈-6,5; 3/11≈+16,4 (sai số cho phép ≤0,5 phút, xem test)."""
    n = dt.timetuple().tm_yday
    b = math.radians(360.0 / 365.0 * (n - 81))
    return 9.87 * math.sin(2 * b) - 7.53 * math.cos(b) - 1.5 * math.sin(b)


def longitude_correction_minutes(longitude_deg: float, std_offset_hours: float) -> float:
    """Hiệu chỉnh kinh độ: 4 phút mỗi độ lệch khỏi kinh tuyến chuẩn
    (15 độ × múi giờ chuẩn). Đông dương, tây âm."""
    return 4.0 * (longitude_deg - 15.0 * std_offset_hours)


def standard_offset_hours(dt: datetime) -> float:
    """Múi giờ chuẩn (không DST) của tzinfo tại thời điểm dt: lấy offset nhỏ hơn
    trong hai mốc 15/1 và 15/7 cùng năm (DST làm offset lớn hơn)."""
    tz = dt.tzinfo
    offs = []
    for mo in (1, 7):
        probe = datetime(dt.year, mo, 15, 12, 0, tzinfo=tz)
        offs.append(probe.utcoffset().total_seconds() / 3600.0)
    return min(offs)


def true_solar_time(dt_local: datetime, longitude_deg: float):
    """Đổi giờ địa phương (có tz) sang Chân Thái Dương Thời.

    Trả về (tst_naive, info). info gồm: eot_phut, hieu_chinh_kinh_do_phut,
    mui_gio_chuan_h, tong_hieu_chinh_phut."""
    if dt_local.tzinfo is None:
        raise ValueError("dt_local cần tzinfo (zoneinfo)")
    std_h = standard_offset_hours(dt_local)
    eot = equation_of_time_minutes(dt_local)
    lon_corr = longitude_correction_minutes(longitude_deg, std_h)
    total = lon_corr + eot
    tst = dt_local.replace(tzinfo=None) + timedelta(minutes=total)
    info = {"eot_phut": eot, "hieu_chinh_kinh_do_phut": lon_corr,
            "mui_gio_chuan_h": std_h, "tong_hieu_chinh_phut": total}
    return tst, info


# ------------------------------------------------------- vị trí Mặt Trời (Meeus)
def _julian_day(dt_utc: datetime) -> float:
    y, m, d = dt_utc.year, dt_utc.month, dt_utc.day
    frac = (dt_utc.hour + dt_utc.minute / 60.0 + dt_utc.second / 3600.0) / 24.0
    a = (14 - m) // 12
    y2, m2 = y + 4800 - a, m + 12 * a - 3
    jdn = d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - y2 // 100 + y2 // 400 - 32045
    return jdn + frac - 0.5


def sun_longitude_deg(dt_utc: datetime) -> float:
    """Kinh độ hoàng đạo biểu kiến của Mặt Trời, độ [0,360).
    Meeus, Astronomical Algorithms, độ chính xác thấp (sai số ~0,01-0,03 độ):
    L0, M, e theo thiên niên kỷ T; phương trình tâm C; hiệu chính nutation Omega."""
    if dt_utc.tzinfo is None:
        dt_utc = dt_utc.replace(tzinfo=timezone.utc)
    jd = _julian_day(dt_utc.astimezone(timezone.utc))
    t = (jd - 2451545.0) / 36525.0
    l0 = 280.46646 + t * (36000.76983 + 0.0003032 * t)
    m = math.radians(357.52911 + t * (35999.05029 - 0.0001537 * t))
    e = 0.016708634 - t * (0.000042037 + 0.0000001267 * t)
    c = ((1.914602 - t * (0.004817 + 0.000014 * t)) * math.sin(m)
         + (0.019993 - 0.000101 * t) * math.sin(2 * m) + 0.000289 * math.sin(3 * m))
    omega = math.radians(125.04 - 1934.136 * t)
    lon = l0 + c - 0.00569 - 0.00478 * math.sin(omega)
    return lon % 360.0


def _angle_diff(lon: float, target: float) -> float:
    return (lon - target + 180.0) % 360.0 - 180.0


def jie_moment_utc(year: int, target_deg: float) -> datetime:
    """Thời điểm UTC trong năm `year` mà Mặt Trời đạt kinh độ target_deg (một Tiết).
    Đoán mốc từ xuân phân 20/3, rồi phân đôi nhị phân ±3 ngày trên hiệu góc."""
    # Mốc ngày xấp xỉ của từng Tiết trong năm dương lịch `year` (để phân đôi
    # không nhảy sang mốc cùng góc của năm kề).
    approx = {315.0: (2, 4), 330.0: (2, 19), 345.0: (3, 6), 0.0: (3, 20),
              15.0: (4, 5), 45.0: (5, 6), 75.0: (6, 6), 105.0: (7, 7),
              135.0: (8, 8), 165.0: (9, 8), 195.0: (10, 8), 225.0: (11, 8),
              255.0: (12, 7), 285.0: (1, 6)}
    if target_deg in approx:
        mo, da = approx[target_deg]
        guess = datetime(year, mo, da, tzinfo=timezone.utc)
    else:
        base = datetime(year, 3, 20, tzinfo=timezone.utc)
        delta = target_deg if target_deg <= 180.0 else target_deg - 360.0
        guess = base + timedelta(days=(delta / 360.0) * 365.2422)
    lo, hi = guess - timedelta(days=4), guess + timedelta(days=4)
    d_lo = _angle_diff(sun_longitude_deg(lo), target_deg)
    for _ in range(60):
        mid = lo + (hi - lo) / 2
        d_mid = _angle_diff(sun_longitude_deg(mid), target_deg)
        if (d_lo < 0) == (d_mid < 0):
            lo, d_lo = mid, d_mid
        else:
            hi = mid
    return lo + (hi - lo) / 2


# ------------------------------------------------------------------- tứ trụ
def _jdn(y: int, m: int, d: int) -> int:
    a = (14 - m) // 12
    y2, m2 = y + 4800 - a, m + 12 * a - 3
    return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - y2 // 100 + y2 // 400 - 32045


DAY_GZ_OFFSET = 49   # gz = (JDN + 49) % 60; mốc kiểm: 2024-02-04 (JDN 2460345) -> 34 = Mậu Tuất (sxtwl)

# 12 Tiết (节) đổi tháng, cách nhau 30 độ kinh độ hoàng đạo, bắt đầu từ Lập Xuân:
# 315 立春, 345 惊蛰, 15 清明, 45 立夏, 75 芒种, 105 小暑,
# 135 立秋, 165 白露, 195 寒露, 225 立冬, 255 大雪, 285 小寒.
JIE_SEQUENCE = [(315.0 + 30.0 * i) % 360.0 for i in range(12)]
MONTH_STEM_AT_DAN = {0: 2, 5: 2, 1: 4, 6: 4, 2: 6, 7: 6, 3: 8, 8: 8, 4: 0, 9: 0}  # Giáp/Kỷ->Bính...


def _tst_boundary(dt_local_aware: datetime, longitude_deg: float, tz) -> datetime:
    """Chuyển một thời điểm giao tiết (giờ địa phương) sang thang Chân Thái Dương Thời."""
    tst, _ = true_solar_time(dt_local_aware, longitude_deg)
    return tst


def pillars_from_datetime(dt_local: datetime, longitude_deg: float) -> dict:
    """Tứ trụ theo Chân Thái Dương Thời từ giờ địa phương (có tz) + kinh độ nơi sinh.

    Quy ước cố định: 23:00-23:59 thuộc ngày hôm sau (muộn Tý đổi ngày).
    Trả về dict gồm tru (4 cặp can/chi chỉ số + tên), chan_thai_duong_thoi,
    hieu_chinh, nam_bat_tu, giao_tiet_gan_nhat, near_jie (trong ±30 phút quanh giao tiết)."""
    if dt_local.tzinfo is None:
        raise ValueError("dt_local cần tzinfo")
    tz = dt_local.tzinfo
    tst, info = true_solar_time(dt_local, longitude_deg)

    # các mốc Lập Xuân (315 độ) của năm tst-1, tst, tst+1 trên thang TST
    lapxuan = {}
    for y in (tst.year - 1, tst.year, tst.year + 1):
        utc = jie_moment_utc(y, 315.0)
        local = utc.astimezone(tz)
        lapxuan[y] = _tst_boundary(local, longitude_deg, tz)
    bazi_year = tst.year
    if tst < lapxuan[tst.year]:
        bazi_year = tst.year - 1
    year_gz = (bazi_year - 1984) % 60      # 1984 = Giáp Tý
    year_stem, year_branch = year_gz % 10, year_gz % 12

    # tháng: tiết mới nhất <= tst, tính từ Lập Xuân của bazi_year (12 tiết, mỗi tiết 1 tháng)
    boundaries = []
    for k in range(13):
        ang = (315.0 + 30.0 * k) % 360.0
        # Tiết thứ 12 (285° 小寒) rơi vào tháng 1 năm dương lịch bazi_year+1;
        # mốc thứ 13 (k=12) là Lập Xuân năm sau.
        yy = bazi_year if k < 11 else bazi_year + 1
        utc = jie_moment_utc(yy, ang)
        boundaries.append((k, _tst_boundary(utc.astimezone(tz), longitude_deg, tz)))
    month_idx = 0
    for k, bnd in boundaries:
        if tst >= bnd:
            month_idx = k
    if month_idx > 11:                     # đã qua Lập Xuân năm sau (đã xử lý bởi bazi_year) -> về 0
        month_idx = 0
    month_branch = (2 + month_idx) % 12    # Dần bắt đầu
    month_stem = (MONTH_STEM_AT_DAN[year_stem] + month_idx) % 10

    # ngày: theo ngày TST, muộn Tý (23h) đổi sang ngày hôm sau
    eff_date = tst.date()
    late_ty = tst.hour == 23
    if late_ty:
        eff_date = eff_date + timedelta(days=1)
    day_gz = (_jdn(eff_date.year, eff_date.month, eff_date.day) + DAY_GZ_OFFSET) % 60
    day_stem, day_branch = day_gz % 10, day_gz % 12

    hour_branch = ((tst.hour + 1) // 2) % 12
    hour_stem = ((day_stem % 5) * 2 + hour_branch) % 10

    stems = [year_stem, month_stem, day_stem, hour_stem]
    branches = [year_branch, month_branch, day_branch, hour_branch]
    near = min(abs((tst - b).total_seconds()) for _, b in boundaries) <= 30 * 60
    return {
        "tru": [{"vi_tri": POS_NAMES[i], "can": stems[i], "chi": branches[i],
                 "ten": gz_name(stems[i], branches[i])} for i in range(4)],
        "can": stems, "chi": branches,
        "chan_thai_duong_thoi": tst.isoformat(),
        "gio_dong_ho": dt_local.isoformat(),
        "kinh_do": longitude_deg,
        "hieu_chinh": info,
        "nam_bat_tu": bazi_year,
        "muon_ty_doi_ngay": late_ty,
        "near_jie": near,
        "giao_tiet_gan_nhat_tst": min(boundaries, key=lambda kb: abs((tst - kb[1]).total_seconds()))[1].isoformat(),
    }


# ------------------------------------------------------------- Tân–Chủ & Thể–Dụng
def _side(pos: int) -> str:
    return "chu" if pos in CHU_POS else "tan"


def label_pillars(stems, branches) -> dict:
    """Tân–Chủ (宾主): Chủ = Nhật trụ + Thời trụ; Tân = Niên trụ + Nguyệt trụ.
    Gắn nhãn cho từng can, từng chi và từng tàng can."""
    day_stem = stems[2]
    return {
        "can": [{"vi_tri": POS_NAMES[i], "can": stems[i], "ten": STEMS[stems[i]],
                 "ben": _side(i)} for i in range(4)],
        "chi": [{"vi_tri": POS_NAMES[i], "chi": branches[i], "ten": BRANCHES[branches[i]],
                 "ben": _side(i)} for i in range(4)],
        "tang_can": [{"vi_tri": POS_NAMES[i], "chi": branches[i], "ten": BRANCHES[branches[i]],
                      "ben": _side(i),
                      "cac_can": [{"can": c, "ten": STEMS[c], "luc_than": luc_than(c, day_stem)}
                                  for c in HIDDEN[branches[i]]]} for i in range(4)],
    }


def the_dung(stems, branches) -> dict:
    """Thể–Dụng theo định nghĩa đã chọn (xem QUY_UOC.md): Thể = Tỷ Kiếp, Ấn (chính/thiên)
    và Lộc của nhật can; Dụng = các can còn lại (Tài, Quan Sát, Thực Thương).
    Chi thuộc Thể nếu là Lộc hoặc ngũ hành chi là hành của Thể (Tỷ/Ấn)."""
    day_stem = stems[2]
    day_el = STEM_EL[day_stem]
    an_el = next(e for e in range(5) if SHENG[e] == day_el)
    the_can, dung_can = [], []
    for i in range(4):
        lt = luc_than(stems[i], day_stem)
        (the_can if lt in ("ty_kien", "cuop_tai", "chinh_an", "thien_an") else dung_can).append(i)
    loc_branch = LOC[day_stem]
    the_chi = [i for i in range(4) if branches[i] == loc_branch or BR_EL[branches[i]] in (day_el, an_el)]
    dung_chi = [i for i in range(4) if i not in the_chi]
    return {"the_can": the_can, "dung_can": dung_can, "the_chi": the_chi, "dung_chi": dung_chi,
            "loc_cua_nhat_can": loc_branch,
            "dinh_nghia": "Thể = Tỷ Kiếp + Ấn + Lộc nhật can; Dụng = phần còn lại theo lục thân"}


# ------------------------------------------------------------------ điểm lực (v1)
def _rel_score(i, j, el_i, stems, branches) -> int:
    """Thang điểm nguyên nhỏ kế thừa thang_luc v1 (J0145): gốc 2 + khoảng cách trụ
    + có gốc tàng can + đắc lệnh tháng + chạm Chủ vị + hỗ trợ từ các trụ khác."""
    s = 2
    dist = abs(i - j)
    s += 2 if dist == 1 else (1 if dist == 2 else 0)
    if any(stems[i] in HIDDEN[branches[k]] for k in range(4)):
        s += 1
    month_el = BR_EL[branches[1]]
    if el_i == month_el or SHENG[month_el] == el_i:
        s += 1
    elif KE[month_el] == el_i:
        s -= 1
    if i >= 2 or j >= 2:
        s += 1
    support = sum(1 for k in range(4) if k not in (i, j)
                  and (STEM_EL[stems[k]] == el_i or BR_EL[branches[k]] == el_i))
    s += min(support, 2)
    return s


def _cong(loai, chu_the, doi_tuong, stems, branches, ly_do, **kw):
    d = {"loai": loai, "chu_the": chu_the, "doi_tuong": doi_tuong,
         "ben_chu_the": _side(chu_the) if isinstance(chu_the, int) else None,
         "diem_luc": _rel_score(chu_the, doi_tuong, STEM_EL[stems[chu_the]], stems, branches)
                     if isinstance(chu_the, int) and isinstance(doi_tuong, int) else None,
         "ly_do": ly_do}
    d.update(kw)
    return d


# ------------------------------------------------------------------- Tác Công
def che_cong(stems, branches) -> list:
    """Chế công (制功): bên chế khắc được đối tượng. Quan hệ: can khắc can,
    can khắc chi (theo ngũ hành chi), chi Xung mà hai hành có khắc, chi Hình có khắc.
    Chỉ tính là công của Chủ khi bên chế thuộc Chủ; trường hợp bên chế ở Tân vẫn
    liệt kê với ben_che_o_tan=True để J0153 dùng."""
    out = []
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            ei, ej = STEM_EL[stems[i]], BR_EL[branches[j]]
            if KE[ei] == ej:
                out.append(_cong("che_can_khac_chi", i, j, stems, branches,
                                 f"can {STEMS[stems[i]]} ({POS_NAMES[i]}) khắc chi {BRANCHES[branches[j]]} ({POS_NAMES[j]})",
                                 ben_che_o_tan=i not in CHU_POS, tinh_la_cong_chu=i in CHU_POS))
    for i in range(4):
        for j in range(i + 1, 4):
            ei, ej = STEM_EL[stems[i]], STEM_EL[stems[j]]
            for a, b, ea, eb in ((i, j, ei, ej), (j, i, ej, ei)):
                if KE[ea] == eb:
                    out.append(_cong("che_can_khac_can", a, b, stems, branches,
                                     f"can {STEMS[stems[a]]} ({POS_NAMES[a]}) khắc can {STEMS[stems[b]]} ({POS_NAMES[b]})",
                                     ben_che_o_tan=a not in CHU_POS, tinh_la_cong_chu=a in CHU_POS))
            ba, bb = branches[i], branches[j]
            pair = tuple(sorted((ba, bb)))
            if pair in BR_XUNG and KE[BR_EL[ba]] == BR_EL[bb]:
                out.append(_cong("che_xung", i, j, stems, branches,
                                 f"chi {BRANCHES[ba]} xung {BRANCHES[bb]}, hành {BRANCHES[ba]} khắc {BRANCHES[bb]}",
                                 ben_che_o_tan=i not in CHU_POS, tinh_la_cong_chu=i in CHU_POS))
            elif pair in BR_XUNG and KE[BR_EL[bb]] == BR_EL[ba]:
                out.append(_cong("che_xung", j, i, stems, branches,
                                 f"chi {BRANCHES[bb]} xung {BRANCHES[ba]}, hành {BRANCHES[bb]} khắc {BRANCHES[ba]}",
                                 ben_che_o_tan=j not in CHU_POS, tinh_la_cong_chu=j in CHU_POS))
            if _hinh_pair(ba, bb) and KE[BR_EL[ba]] == BR_EL[bb]:
                out.append(_cong("che_hinh", i, j, stems, branches,
                                 f"chi {BRANCHES[ba]} hình chế {BRANCHES[bb]}",
                                 ben_che_o_tan=i not in CHU_POS, tinh_la_cong_chu=i in CHU_POS))
    return out


def _hinh_pair(a: int, b: int) -> bool:
    pair = tuple(sorted((a, b)))
    if pair in BR_XING_PAIRS:
        return True
    return any(a in g and b in g for g in BR_XING_GROUPS)


def hop_cong(stems, branches) -> list:
    """Hợp công (合功): can hợp, chi Lục Hợp, Tam Hợp, Bán Hợp.
    Tính là công khi có ít nhất một phía thuộc Chủ. Hợp hóa chỉ là ứng viên
    (cần điều kiện mùa/thế) — engine không tự khẳng định đã hóa."""
    out = []
    for i in range(4):
        for j in range(i + 1, 4):
            pair = tuple(sorted((stems[i], stems[j])))
            if pair in STEM_HE:
                chu = i in CHU_POS or j in CHU_POS
                out.append(_cong("hop_can", i, j, stems, branches,
                                 f"can {STEMS[stems[i]]} hợp {STEMS[stems[j]]}, hóa ứng viên {EL_NAMES[STEM_HE[pair]]}",
                                 co_phia_chu=chu, tinh_la_cong_chu=chu,
                                 ngu_hanh_hoa=STEM_HE[pair], hoa_co_dieu_kien=True))
            bp = tuple(sorted((branches[i], branches[j])))
            if bp in BR_LIUHE:
                chu = i in CHU_POS or j in CHU_POS
                out.append(_cong("hop_chi_luc", i, j, stems, branches,
                                 f"chi {BRANCHES[branches[i]]} lục hợp {BRANCHES[branches[j]]}, hóa ứng viên {EL_NAMES[BR_LIUHE[bp]]}",
                                 co_phia_chu=chu, tinh_la_cong_chu=chu,
                                 ngu_hanh_hoa=BR_LIUHE[bp], hoa_co_dieu_kien=True))
    pos_of = {}
    for i, b in enumerate(branches):
        pos_of.setdefault(b, []).append(i)
    for group, el in BR_SANHOP:
        present = [b for b in group if b in pos_of]
        if len(present) == 3:
            poss = sorted(p for b in group for p in pos_of[b])
            chu = any(p in CHU_POS for p in poss)
            out.append({"loai": "hop_chi_tam", "chu_the": poss[0], "doi_tuong": poss[-1],
                        "cac_vi_tri": poss, "ben_chu_the": _side(poss[0]), "diem_luc": None,
                        "ly_do": f"tam hợp {''.join(BRANCHES[b] for b in group)} thành cục {EL_NAMES[el]}",
                        "co_phia_chu": chu, "tinh_la_cong_chu": chu,
                        "ngu_hanh_hoa": el, "hoa_co_dieu_kien": True})
        elif len(present) == 2:
            poss = sorted(p for b in present for p in pos_of[b])
            chu = any(p in CHU_POS for p in poss)
            out.append({"loai": "hop_chi_ban", "chu_the": poss[0], "doi_tuong": poss[-1],
                        "cac_vi_tri": poss, "ben_chu_the": _side(poss[0]), "diem_luc": None,
                        "ly_do": f"bán hợp {''.join(BRANCHES[b] for b in present)} ứng viên cục {EL_NAMES[el]}",
                        "co_phia_chu": chu, "tinh_la_cong_chu": chu,
                        "ngu_hanh_hoa": el, "hoa_co_dieu_kien": True})
    return out


def hoa_cong(stems, branches, hop=None) -> list:
    """Hóa công (化功) theo DANG_KY_BO_SUNG: (i) chuỗi Thực Thương sinh Tài sinh Quan
    (thực_el -> mid_el -> quan_el theo vòng sinh; đây là dạng khả thi duy nhất vì
    Thực Thương sinh thẳng Quan Sát là không thể trong vòng sinh-khắc);
    (ii) hợp hóa ứng viên mà ngũ hành hóa thuộc Dụng và hợp có phía thuộc Chủ."""
    day_stem = stems[2]
    day_el = STEM_EL[day_stem]
    thuc_el = SHENG[day_el]
    quan_el = next(e for e in range(5) if KE[e] == day_el)
    mid_el = SHENG[thuc_el]
    out = []
    if SHENG[mid_el] == quan_el:
        can_pos = {EL_NAMES[e]: [] for e in range(5)}
        for i in range(4):
            can_pos[EL_NAMES[STEM_EL[stems[i]]]].append(i)
            can_pos[EL_NAMES[BR_EL[branches[i]]]].append(i)
        thuc_pos = can_pos[EL_NAMES[thuc_el]]
        mid_pos = can_pos[EL_NAMES[mid_el]]
        quan_pos = can_pos[EL_NAMES[quan_el]]
        for a in thuc_pos:
            for c in quan_pos:
                chu = a in CHU_POS or c in CHU_POS
                out.append({"loai": "hoa_thuc_sinh_tai_sinh_quan", "chu_the": a, "doi_tuong": c,
                            "ben_chu_the": _side(a), "diem_luc": None,
                            "ly_do": (f"chuỗi Thực Thương ({EL_NAMES[thuc_el]}) sinh {EL_NAMES[mid_el]} "
                                      f"sinh Quan Sát ({EL_NAMES[quan_el]}); vị trí trung gian {mid_pos}"),
                            "co_phia_chu": chu, "tinh_la_cong_chu": chu})
    if hop is None:
        hop = hop_cong(stems, branches)
    for h in hop:
        if h.get("tinh_la_cong_chu") and h.get("ngu_hanh_hoa") is not None:
            lt = el_luc_than(h["ngu_hanh_hoa"], day_stem)
            if lt in ("chinh_tai", "thien_tai", "chinh_quan", "that_sat", "thuc_than", "thuong_quan"):
                out.append({"loai": "hoa_hop", "chu_the": h["chu_the"], "doi_tuong": h["doi_tuong"],
                            "ben_chu_the": h.get("ben_chu_the"), "diem_luc": None,
                            "ly_do": f"hợp hóa ứng viên {EL_NAMES[h['ngu_hanh_hoa']]} ({lt}) thuộc Dụng, hợp có phía Chủ",
                            "co_phia_chu": True, "tinh_la_cong_chu": True,
                            "ngu_hanh_hoa": h["ngu_hanh_hoa"], "hoa_co_dieu_kien": True})
    return out


_KHO_NAME = {"chinh_tai": "Tai Kho", "thien_tai": "Tai Kho", "chinh_quan": "Quan Sat Kho",
             "that_sat": "Quan Sat Kho", "chinh_an": "An Kho", "thien_an": "An Kho",
             "thuc_than": "Thuc Thuong Kho", "thuong_quan": "Thuc Thuong Kho",
             "ty_kien": "Ty Kiep Kho", "cuop_tai": "Ty Kiep Kho"}


def khai_kho(stems, branches) -> list:
    """Khai Mộ/Khố (开库): tứ khố Thìn Tuất Sửu Mùi; mở bằng Xung (Thìn-Tuất, Sửu-Mùi)
    hoặc Hình (Sửu-Tuất-Mùi tam hình; tự hình khi khố lặp). Loại khố theo lục thân của
    tàng can chính so với nhật can. Ghi khố ở Chủ/Tân và ai mở khố."""
    day_stem = stems[2]
    out = []
    for i in range(4):
        b = branches[i]
        if b not in KHO:
            continue
        lt = luc_than(KHO_CHINH[b], day_stem)
        openers = []
        for j in range(4):
            if j == i:
                continue
            if branches[j] == KHO_XUNG[b]:
                openers.append({"vi_tri": j, "cach_mo": "xung"})
            elif any(b in g and branches[j] in g for g in BR_XING_GROUPS) and b in (1, 10, 7):
                openers.append({"vi_tri": j, "cach_mo": "hinh_tam"})
            elif branches[j] == b and b in TU_HINH:
                openers.append({"vi_tri": j, "cach_mo": "tu_hinh"})
        out.append({"loai": "kho", "vi_tri_kho": i, "chi_kho": b, "ten_chi": BRANCHES[b],
                    "ben_kho": _side(i), "loai_kho": _KHO_NAME.get(lt, lt), "luc_than_kho_chinh": lt,
                    "da_mo": bool(openers), "nguoi_mo": openers,
                    "ly_do": f"khố {BRANCHES[b]} ở {POS_NAMES[i]} ({_side(i)}), tàng chính {STEMS[KHO_CHINH[b]]} là {lt}"})
    return out


def phan_cuc(stems, branches, che=None, hop=None) -> list:
    """Phản Cục/Phá Công: hợp bị Xung phá; chế bị hợp phá (bên chế bị hợp đi);
    Tân chế vào phía Chủ mà đối tượng thuộc Thể (Tân–Chủ đảo ngược cục bộ)."""
    if che is None:
        che = che_cong(stems, branches)
    if hop is None:
        hop = hop_cong(stems, branches)
    day_stem = stems[2]
    day_el = STEM_EL[day_stem]
    an_el = next(e for e in range(5) if SHENG[e] == day_el)
    out = []
    # hợp bị xung phá
    hop_branch_pos = set()
    for h in hop:
        if h["loai"] in ("hop_chi_luc", "hop_chi_tam", "hop_chi_ban"):
            hop_branch_pos.update(h.get("cac_vi_tri", [h["chu_the"], h["doi_tuong"]]))
    for h in hop:
        if h["loai"] not in ("hop_chi_luc", "hop_chi_tam", "hop_chi_ban"):
            continue
        members = h.get("cac_vi_tri", [h["chu_the"], h["doi_tuong"]])
        for i in members:
            for j in range(4):
                if j not in members and tuple(sorted((branches[i], branches[j]))) in BR_XUNG:
                    out.append({"loai": "pha_hop", "chu_the": i, "doi_tuong": j,
                                "ben_chu_the": _side(i), "diem_luc": None,
                                "ly_do": f"hợp chứa chi {BRANCHES[branches[i]]} ({POS_NAMES[i]}) bị {BRANCHES[branches[j]]} ({POS_NAMES[j]}) xung phá",
                                "cong_goc": h["loai"]})
    # chế bị hợp phá + Tân chế Chủ
    hop_pos = set()
    for h in hop:
        hop_pos.update(h.get("cac_vi_tri", [h["chu_the"], h["doi_tuong"]]))
    for c in che:
        a, t = c["chu_the"], c["doi_tuong"]
        if a in hop_pos and any(p != a for p in hop_pos):
            out.append({"loai": "pha_che", "chu_the": a, "doi_tuong": t,
                        "ben_chu_the": _side(a), "diem_luc": None,
                        "ly_do": f"bên chế {POS_NAMES[a]} tham gia quan hệ hợp nên chế công bị phá",
                        "cong_goc": c["loai"]})
        target_el = STEM_EL[stems[t]] if c["loai"] == "che_can_khac_can" else BR_EL[branches[t]]
        if a not in CHU_POS and t in CHU_POS and target_el in (day_el, an_el):
            out.append({"loai": "tan_che_chu", "chu_the": a, "doi_tuong": t,
                        "ben_chu_the": _side(a), "diem_luc": None,
                        "ly_do": f"bên Tân {POS_NAMES[a]} chế vào phía Chủ {POS_NAMES[t]} thuộc Thể — Tân–Chủ đảo ngược cục bộ",
                        "cong_goc": c["loai"]})
    return out


# ------------------------------------------------------------------ tổng hợp
def analyze(stems, branches) -> dict:
    """Phân tích đầy đủ từ tứ trụ (can/chi chỉ số, thứ tự Niên-Nguyệt-Nhật-Thời)."""
    if len(stems) != 4 or len(branches) != 4:
        raise ValueError("cần đúng 4 can và 4 chi")
    che = che_cong(stems, branches)
    hop = hop_cong(stems, branches)
    return {
        "tu_tru": [gz_name(stems[i], branches[i]) for i in range(4)],
        "can": list(stems), "chi": list(branches),
        "nhan_chu_tan": label_pillars(stems, branches),
        "the_dung": the_dung(stems, branches),
        "che_cong": che,
        "hop_cong": hop,
        "hoa_cong": hoa_cong(stems, branches, hop),
        "khai_kho": khai_kho(stems, branches),
        "phan_cuc": phan_cuc(stems, branches, che, hop),
    }


FEATURE_NAMES = [
    "n_che_chu", "n_che_tan", "luc_che_chu", "luc_che_tan",
    "n_hop_chu", "n_hop_tan", "n_hop_can", "n_hop_chi_luc", "n_hop_tam", "n_hop_ban",
    "n_hoa_thuc_sinh_tai_sinh_quan", "n_hoa_hop",
    "n_kho", "n_kho_mo", "n_kho_tai", "n_kho_quan", "n_kho_an", "n_kho_thuc", "n_kho_o_chu", "n_kho_o_tan",
    "n_phan_cuc", "n_pha_hop", "n_pha_che", "n_tan_che_chu",
    "n_the_can", "n_dung_can", "n_the_chi", "n_dung_chi",
    "luc_hop_chu", "luc_che_sach_chu",
]


def to_features(analysis: dict) -> dict:
    """Vector đặc trưng phẳng với khóa cố định (FEATURE_NAMES) để J0153 dùng.
    Thiếu khóa trong analysis -> 0, không thêm khóa mới."""
    che = analysis.get("che_cong", [])
    hop = analysis.get("hop_cong", [])
    hoa = analysis.get("hoa_cong", [])
    kho = analysis.get("khai_kho", [])
    pha = analysis.get("phan_cuc", [])
    td = analysis.get("the_dung", {})
    f = {k: 0 for k in FEATURE_NAMES}
    f["n_che_chu"] = sum(1 for c in che if c.get("tinh_la_cong_chu"))
    f["n_che_tan"] = sum(1 for c in che if c.get("ben_che_o_tan"))
    f["luc_che_chu"] = sum(c.get("diem_luc") or 0 for c in che if c.get("tinh_la_cong_chu"))
    f["luc_che_tan"] = sum(c.get("diem_luc") or 0 for c in che if c.get("ben_che_o_tan"))
    f["n_hop_chu"] = sum(1 for h in hop if h.get("tinh_la_cong_chu"))
    f["n_hop_tan"] = sum(1 for h in hop if not h.get("co_phia_chu"))
    f["n_hop_can"] = sum(1 for h in hop if h["loai"] == "hop_can")
    f["n_hop_chi_luc"] = sum(1 for h in hop if h["loai"] == "hop_chi_luc")
    f["n_hop_tam"] = sum(1 for h in hop if h["loai"] == "hop_chi_tam")
    f["n_hop_ban"] = sum(1 for h in hop if h["loai"] == "hop_chi_ban")
    f["luc_hop_chu"] = sum(h.get("diem_luc") or 0 for h in hop if h.get("tinh_la_cong_chu"))
    f["n_hoa_thuc_sinh_tai_sinh_quan"] = sum(1 for h in hoa if h["loai"] == "hoa_thuc_sinh_tai_sinh_quan" and h.get("tinh_la_cong_chu"))
    f["n_hoa_hop"] = sum(1 for h in hoa if h["loai"] == "hoa_hop")
    f["n_kho"] = len(kho)
    f["n_kho_mo"] = sum(1 for k in kho if k.get("da_mo"))
    f["n_kho_tai"] = sum(1 for k in kho if k.get("loai_kho") == "Tai Kho")
    f["n_kho_quan"] = sum(1 for k in kho if k.get("loai_kho") == "Quan Sat Kho")
    f["n_kho_an"] = sum(1 for k in kho if k.get("loai_kho") == "An Kho")
    f["n_kho_thuc"] = sum(1 for k in kho if k.get("loai_kho") == "Thuc Thuong Kho")
    f["n_kho_o_chu"] = sum(1 for k in kho if k.get("ben_kho") == "chu")
    f["n_kho_o_tan"] = sum(1 for k in kho if k.get("ben_kho") == "tan")
    f["n_phan_cuc"] = len(pha)
    f["n_pha_hop"] = sum(1 for p in pha if p["loai"] == "pha_hop")
    f["n_pha_che"] = sum(1 for p in pha if p["loai"] == "pha_che")
    f["n_tan_che_chu"] = sum(1 for p in pha if p["loai"] == "tan_che_chu")
    f["n_the_can"] = len(td.get("the_can", []))
    f["n_dung_can"] = len(td.get("dung_can", []))
    f["n_the_chi"] = len(td.get("the_chi", []))
    f["n_dung_chi"] = len(td.get("dung_chi", []))
    sach = [c.get("diem_luc") or 0 for c in che if c.get("tinh_la_cong_chu")]
    f["luc_che_sach_chu"] = max(sach) if sach else 0
    return f
