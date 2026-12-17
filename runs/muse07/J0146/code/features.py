#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J0146: tính tứ trụ + đặc trưng Manh Phái vận hành.

Tái dùng logic trụ năm/tháng/ngày từ code local J0127
(~/workspace/out/J0127/code/predict.py): tiết khí xấp xỉ cố định,
Lập Xuân 4/2, Ngũ Hổ Độn, trụ ngày sexagenary offset 49.
Mở rộng trụ giờ: Ngũ Thử Độn, giờ đồng hồ địa phương, không đổi ngày lúc 23:00,
không hiệu chỉnh giờ mặt trời thật.
"""
STEMS = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
STEM_VI = ["Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ", "Canh", "Tân", "Nhâm", "Quý"]
BRANCHES = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
BRANCH_VI = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi",
             "Thân", "Dậu", "Tuất", "Hợi"]
STEM_ELEM = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]          # Mộc Hỏa Thổ Kim Thủy
BRANCH_ELEM = [4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4]
ELEM_VI = ["Mộc", "Hỏa", "Thổ", "Kim", "Thủy"]
SOLAR_TERMS = [(1, 6, 1), (2, 4, 2), (3, 6, 3), (4, 5, 4), (5, 6, 5), (6, 6, 6),
               (7, 7, 7), (8, 8, 8), (9, 8, 9), (10, 8, 10), (11, 7, 11), (12, 7, 0)]


def jdn(y, m, d):
    a = (14 - m) // 12
    y2 = y + 4800 - a
    m2 = m + 12 * a - 3
    return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - y2 // 100 + y2 // 400 - 32045


def pillars(date_str, time_str):
    y, m, d = map(int, date_str.split("-"))
    hh = int(time_str.split(":")[0])
    year_cycle = y if (m, d) >= (2, 4) else y - 1
    yi = (year_cycle - 1984) % 60
    y_stem, y_branch = yi % 10, yi % 12
    m_branch = 0
    for tm, td, br in SOLAR_TERMS:
        if (m, d) >= (tm, td):
            m_branch = br
    first_month_stem = {0: 2, 5: 2, 1: 4, 6: 4, 2: 6, 7: 6, 3: 8, 8: 8, 4: 0, 9: 0}[y_stem]
    m_stem = (first_month_stem + (m_branch - 2) % 12) % 10
    di = (jdn(y, m, d) + 49) % 60
    d_stem, d_branch = di % 10, di % 12
    h_branch = ((hh + 1) // 2) % 12
    first_hour_stem = {0: 0, 5: 0, 1: 2, 6: 2, 2: 4, 7: 4, 3: 6, 8: 6, 4: 8, 9: 8}[d_stem]
    h_stem = (first_hour_stem + h_branch) % 10
    return (y_stem, y_branch), (m_stem, m_branch), (d_stem, d_branch), (h_stem, h_branch)


def pillar_str(p):
    return f"{STEMS[p[0]]}{BRANCHES[p[1]]} ({STEM_VI[p[0]]} {BRANCH_VI[p[1]]})"


def ten_god_class(day_elem, other_elem):
    if other_elem == day_elem:
        return "Tỷ Kiếp"
    if (day_elem + 1) % 5 == other_elem:
        return "Thực Thương"
    if (day_elem + 2) % 5 == other_elem:
        return "Tài"
    if (day_elem + 3) % 5 == other_elem:
        return "Quan Sát"
    return "Ấn"


XUNG = {frozenset(x) for x in [(0, 6), (1, 7), (2, 8), (3, 9), (4, 10), (5, 11)]}
HOP = {frozenset(x) for x in [(0, 1), (2, 11), (3, 10), (4, 9), (5, 8), (6, 7)]}
HAI = {frozenset(x) for x in [(0, 7), (1, 6), (2, 5), (3, 4), (8, 11), (9, 10)]}
CAN_HOP = {frozenset(x) for x in [(0, 5), (1, 6), (2, 7), (3, 8), (4, 9)]}
KHO_OF_ELEM = {0: 7, 1: 10, 2: 4, 3: 1, 4: 4}  # Mộc Mùi, Hỏa Tuất, Thổ Thìn, Kim Sửu, Thủy Thìn


def _pair_count(branches, pairset):
    return sum(1 for i in range(4) for j in range(i + 1, 4)
               if branches[i] != branches[j] and frozenset((branches[i], branches[j])) in pairset)


def _hinh_count(branches):
    n = 0
    s = set(branches)
    for group in [(2, 5, 8), (1, 7, 10)]:
        present = [b for b in group if b in s]
        n += len(present) * (len(present) - 1) // 2
    if 0 in s and 3 in s:
        n += 1
    for b in (4, 6, 9, 11):
        c = branches.count(b)
        if c >= 2:
            n += c * (c - 1) // 2
    return n


def features(date_str, time_str):
    (ys, yb), (ms, mb), (ds, db), (hs, hb) = pillars(date_str, time_str)
    day_elem = STEM_ELEM[ds]
    # token: (vị, hành, là_can, chỉ_số_can_hoặc_None)
    tokens = [
        ("tan", STEM_ELEM[ys], True, ys), ("tan", BRANCH_ELEM[yb], False, None),
        ("tan", STEM_ELEM[ms], True, ms), ("tan", BRANCH_ELEM[mb], False, None),
        ("chu", BRANCH_ELEM[db], False, None),
        ("chu", STEM_ELEM[hs], True, hs), ("chu", BRANCH_ELEM[hb], False, None),
    ]
    classes = [ten_god_class(day_elem, e) for _, e, _, _ in tokens]
    cnt = {c: classes.count(c) for c in ["Tỷ Kiếp", "Thực Thương", "Tài", "Quan Sát", "Ấn"]}
    branches = [yb, mb, db, hb]
    wealth_elem = (day_elem + 2) % 5
    kho = KHO_OF_ELEM[wealth_elem]
    tai_kho_co = int(kho in branches)
    kho_mo = 0
    if tai_kho_co:
        if any(b != kho and frozenset((kho, b)) in XUNG for b in branches):
            kho_mo = 1
        if kho in (1, 7, 10) and any(b in (1, 7, 10) and b != kho for b in branches):
            kho_mo = 1
        if kho == 4 and branches.count(4) >= 2:
            kho_mo = 1
    tai_chu = int(any(v == "chu" and c == "Tài" for (v, *_), c in zip(tokens, classes)))
    tai_tan = int(any(v == "tan" and c == "Tài" for (v, *_), c in zip(tokens, classes)))
    quan_chu = int(any(v == "chu" and c == "Quan Sát" for (v, *_), c in zip(tokens, classes)))
    quan_tan = int(any(v == "tan" and c == "Quan Sát" for (v, *_), c in zip(tokens, classes)))
    che_thuc = int(cnt["Thực Thương"] >= 1 and cnt["Quan Sát"] >= 1)
    che_ty = int(cnt["Tỷ Kiếp"] >= 1 and cnt["Quan Sát"] >= 1)
    che_sach = int(1 <= cnt["Quan Sát"] <= 2 and cnt["Thực Thương"] + cnt["Tỷ Kiếp"] >= cnt["Quan Sát"]
                   and cnt["Thực Thương"] + cnt["Tỷ Kiếp"] >= 1)
    che_khong_sach = int(cnt["Quan Sát"] >= 3 or
                         (cnt["Quan Sát"] >= 1 and cnt["Thực Thương"] + cnt["Tỷ Kiếp"] == 0))
    tan_branches, chu_branches = [yb, mb], [db, hb]
    hop_ve = any(frozenset((a, b)) in HOP and a != b for a in tan_branches for b in chu_branches)
    can_tai_hop = any(v == "tan" and is_can and c == "Tài" and frozenset((idx, ds)) in CAN_HOP
                      for (v, _, is_can, idx), c in zip(tokens, classes))
    tai_ve_chu_hop = int(tai_tan and (hop_ve or can_tai_hop))
    duong_chuoi = int(cnt["Quan Sát"] >= 1 and cnt["Thực Thương"] >= 1 and cnt["Tài"] >= 1)
    duong_ty = int(cnt["Tỷ Kiếp"] >= 1 and cnt["Tài"] >= 1)
    dang_the = cnt["Tỷ Kiếp"] + cnt["Ấn"]
    dang_manh = int(dang_the >= 3)
    tai_thuc = int(BRANCH_ELEM[mb] == wealth_elem or cnt["Tài"] >= 2)
    tai_positions = [i for i, c in enumerate(classes) if c == "Tài"]
    tai_hu = int(len(tai_positions) == 1 and tai_positions[0] in (0, 1))
    diem = kho_mo + tai_chu + che_sach + duong_chuoi + tai_thuc + dang_manh
    return {
        "tru_nam": pillar_str((ys, yb)), "tru_thang": pillar_str((ms, mb)),
        "tru_ngay": pillar_str((ds, db)), "tru_gio": pillar_str((hs, hb)),
        "nhat_chu": f"{STEMS[ds]} {STEM_VI[ds]} {ELEM_VI[day_elem]}",
        "hanh_tai": ELEM_VI[wealth_elem],
        "tai_kho_branch": f"{BRANCHES[kho]} ({BRANCH_VI[kho]})",
        "tai_kho_co": tai_kho_co, "tai_kho_mo": kho_mo,
        "tai_count": cnt["Tài"], "quan_count": cnt["Quan Sát"],
        "thuc_thuong_count": cnt["Thực Thương"], "ty_kiep_count": cnt["Tỷ Kiếp"],
        "an_count": cnt["Ấn"],
        "che_quan_thuc": che_thuc, "che_quan_ty": che_ty,
        "che_quan_any": int(bool(che_thuc or che_ty)),
        "che_sach": che_sach, "che_khong_sach": che_khong_sach,
        "tai_chu_vi": tai_chu, "tai_tan_vi": tai_tan,
        "quan_chu_vi": quan_chu, "quan_tan_vi": quan_tan,
        "tai_ve_chu_hop": tai_ve_chu_hop,
        "duong_tai_chuoi": duong_chuoi, "duong_tai_ty": duong_ty,
        "dang_the": dang_the, "dang_manh": dang_manh,
        "tai_thuc": tai_thuc, "tai_hu": tai_hu,
        "xung_count": _pair_count(branches, XUNG),
        "hop_count": _pair_count(branches, HOP),
        "hai_count": _pair_count(branches, HAI),
        "hinh_count": _hinh_count(branches),
        "diem_giau": diem,
    }


RULES = [
    ("R01", "tai_kho_mo", lambda f: f["tai_kho_mo"] == 1),
    ("R02", "tai_kho_co", lambda f: f["tai_kho_co"] == 1),
    ("R03", "tai_kho_mo & tai_chu_vi", lambda f: f["tai_kho_mo"] and f["tai_chu_vi"]),
    ("R04", "tai_kho_mo & che_sach", lambda f: f["tai_kho_mo"] and f["che_sach"]),
    ("R05", "che_sach", lambda f: f["che_sach"] == 1),
    ("R06", "che_quan_thuc", lambda f: f["che_quan_thuc"] == 1),
    ("R07", "che_quan_ty", lambda f: f["che_quan_ty"] == 1),
    ("R08", "tai_chu_vi & quan_chu_vi", lambda f: f["tai_chu_vi"] and f["quan_chu_vi"]),
    ("R09", "tai_chu_vi & che_sach", lambda f: f["tai_chu_vi"] and f["che_sach"]),
    ("R10", "tai_ve_chu_hop", lambda f: f["tai_ve_chu_hop"] == 1),
    ("R11", "duong_tai_chuoi", lambda f: f["duong_tai_chuoi"] == 1),
    ("R12", "tai_thuc & dang_manh", lambda f: f["tai_thuc"] and f["dang_manh"]),
    ("R13", "tai_count >= 2", lambda f: f["tai_count"] >= 2),
    ("R14", "tai_chu_vi & tai_thuc", lambda f: f["tai_chu_vi"] and f["tai_thuc"]),
    ("R15", "diem_giau >= 4", lambda f: f["diem_giau"] >= 4),
    ("R16", "diem_giau >= 3", lambda f: f["diem_giau"] >= 3),
    ("R17", "diem_giau >= 5", lambda f: f["diem_giau"] >= 5),
    ("R18", "tai_kho_mo & tai_ve_chu_hop & che_sach",
     lambda f: f["tai_kho_mo"] and f["tai_ve_chu_hop"] and f["che_sach"]),
    ("R19", "quan_chu_vi & che_quan_any", lambda f: f["quan_chu_vi"] and f["che_quan_any"]),
    ("R20", "tai_count>=1 & tai_hu=0 & che_sach",
     lambda f: f["tai_count"] >= 1 and f["tai_hu"] == 0 and f["che_sach"]),
]
