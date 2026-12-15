#!/usr/bin/env python3
"""J0118 — chỉ số đảng thế định lượng (công thức chốt trong DANG_KY_TRUOC.md mục 3).

Nhận ngày/giờ sinh + giới, xuất điểm năm hành, THE, DUNG, R, CHE_THAN và dự đoán H1/H2/H3.
Lá số: lunar_python, sect=1, năm/tháng theo tiết khí. Giờ None = lá số 3 trụ.
"""
from lunar_python import Solar

CAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
CHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
CAN_VI = {"甲": "Giáp", "乙": "Ất", "丙": "Bính", "丁": "Đinh", "戊": "Mậu", "己": "Kỷ", "庚": "Canh", "辛": "Tân", "壬": "Nhâm", "癸": "Quý"}
CHI_VI = {"子": "Tý", "丑": "Sửu", "寅": "Dần", "卯": "Mão", "辰": "Thìn", "巳": "Tỵ", "午": "Ngọ", "未": "Mùi", "申": "Thân", "酉": "Dậu", "戌": "Tuất", "亥": "Hợi"}
CAN_ELEM = {"甲": "Mộc", "乙": "Mộc", "丙": "Hỏa", "丁": "Hỏa", "戊": "Thổ", "己": "Thổ", "庚": "Kim", "辛": "Kim", "壬": "Thủy", "癸": "Thủy"}
CHI_ELEM = {"子": "Thủy", "丑": "Thổ", "寅": "Mộc", "卯": "Mộc", "辰": "Thổ", "巳": "Hỏa", "午": "Hỏa", "未": "Thổ", "申": "Kim", "酉": "Kim", "戌": "Thổ", "亥": "Thủy"}
# tàng can: (can, trọng số) bản 1.0 / trung 0.5 / dư 0.3
TANG = {
    "子": [("癸", 1.0)],
    "丑": [("己", 1.0), ("癸", 0.5), ("辛", 0.3)],
    "寅": [("甲", 1.0), ("丙", 0.5), ("戊", 0.3)],
    "卯": [("乙", 1.0)],
    "辰": [("戊", 1.0), ("乙", 0.5), ("癸", 0.3)],
    "巳": [("丙", 1.0), ("庚", 0.5), ("戊", 0.3)],
    "午": [("丁", 1.0), ("己", 0.5)],
    "未": [("己", 1.0), ("丁", 0.5), ("乙", 0.3)],
    "申": [("庚", 1.0), ("壬", 0.5), ("戊", 0.3)],
    "酉": [("辛", 1.0)],
    "戌": [("戊", 1.0), ("辛", 0.5), ("丁", 0.3)],
    "亥": [("壬", 1.0), ("甲", 0.5)],
}
SINH = {"Mộc": "Hỏa", "Hỏa": "Thổ", "Thổ": "Kim", "Kim": "Thủy", "Thủy": "Mộc"}   # hành sinh ra hành
KHAC = {"Mộc": "Thổ", "Thổ": "Thủy", "Thủy": "Hỏa", "Hỏa": "Kim", "Kim": "Mộc"}   # hành khắc hành
LOC = {"甲": "寅", "乙": "卯", "丙": "巳", "丁": "午", "戊": "巳", "己": "午", "庚": "申", "辛": "酉", "壬": "亥", "癸": "子"}
TAM_HOP = [({"申", "子", "辰"}, "Thủy", "子"), ({"亥", "卯", "未"}, "Mộc", "卯"), ({"寅", "午", "戌"}, "Hỏa", "午"), ({"巳", "酉", "丑"}, "Kim", "酉")]
TAM_HOI = [({"寅", "卯", "辰"}, "Mộc"), ({"巳", "午", "未"}, "Hỏa"), ({"申", "酉", "戌"}, "Kim"), ({"亥", "子", "丑"}, "Thủy")]
LUC_HOP = [({"子", "丑"}, "Thổ"), ({"寅", "亥"}, "Mộc"), ({"卯", "戌"}, "Hỏa"), ({"辰", "酉"}, "Kim"), ({"巳", "申"}, "Thủy"), ({"午", "未"}, "Hỏa")]
XUNG = [{"子", "午"}, {"丑", "未"}, {"寅", "申"}, {"卯", "酉"}, {"辰", "戌"}, {"巳", "亥"}]
ELEMS = ["Mộc", "Hỏa", "Thổ", "Kim", "Thủy"]


def chart_from_birth(ngay_sinh, gio_sinh):
    """ngay_sinh 'YYYY-MM-DD'; gio_sinh 'HH:MM' hoặc None. Trả list trụ [(can, chi, chủ_vị_bool)] năm/tháng/ngày(/giờ)."""
    y, m, d = map(int, ngay_sinh.split("-"))
    hh, mm = (12, 0)
    if gio_sinh:
        hh, mm = map(int, gio_sinh.split(":"))
    ec = Solar.fromYmdHms(y, m, d, hh, mm, 0).getLunar().getEightChar()
    ec.setSect(1)
    pillars = [(ec.getYear()[0], ec.getYear()[1], False),
               (ec.getMonth()[0], ec.getMonth()[1], False),
               (ec.getDay()[0], ec.getDay()[1], True)]
    if gio_sinh:
        pillars.append((ec.getTime()[0], ec.getTime()[1], True))
    return pillars


def element_scores(pillars, adjust=True):
    """Điểm năm hành theo mục 3.1–3.2 của đăng ký. adjust=False: bỏ điều chỉnh hợp/xung (độ nhạy)."""
    chis = [c for _, c, _ in pillars]
    tang_elems = {CAN_ELEM[can] for chi in chis for can, _ in TANG[chi]}
    score = {e: 0.0 for e in ELEMS}
    for idx, (can, chi, chu_vi) in enumerate(pillars):
        w_can = 1.0 * (1.2 if CAN_ELEM[can] in tang_elems else 1.0) * (1.15 if chu_vi else 1.0)
        score[CAN_ELEM[can]] += w_can
        lenh = 1.5 if idx == 1 else 1.0
        for tcan, w in TANG[chi]:
            score[CAN_ELEM[tcan]] += w * lenh * (1.15 if chu_vi else 1.0)
    n_hop = n_xung = 0
    if adjust:
        chi_set = set(chis)
        for group, elem, de_vuong in TAM_HOP:
            inter = chi_set & group
            if len(inter) == 3:
                score[elem] += 1.5; n_hop += 1
            elif len(inter) == 2:
                score[elem] += 0.75 if de_vuong in inter else 0.4; n_hop += 1
        for group, elem in TAM_HOI:
            inter = chi_set & group
            if len(inter) == 3:
                score[elem] += 1.5; n_hop += 1
            elif len(inter) == 2:
                score[elem] += 0.5; n_hop += 1
        for pair, elem in LUC_HOP:
            if pair <= chi_set:
                score[elem] += 0.5; n_hop += 1
        for pair in XUNG:
            if pair <= chi_set:
                for chi in pair:
                    score[CHI_ELEM[chi]] -= 0.5
                n_xung += 1
        for e in ELEMS:
            score[e] = max(0.0, score[e])
    return score, n_hop, n_xung, tang_elems


def dang_the(pillars, adjust=True):
    """Trả dict chỉ số đảng thế theo mục 3.3 của đăng ký."""
    score, n_hop, n_xung, tang_elems = element_scores(pillars, adjust=adjust)
    nhat_chu = pillars[2][0]
    e_than = CAN_ELEM[nhat_chu]
    e_an = [e for e in ELEMS if SINH[e] == e_than][0]
    e_tai = KHAC[e_than]
    e_qs = [e for e in ELEMS if KHAC[e] == e_than][0]
    e_tt = SINH[e_than]
    chis = [c for _, c, _ in pillars]
    loc = 1.0 if LOC[nhat_chu] in chis else 0.0
    THE = score[e_than] + score[e_an] + loc
    DUNG = score[e_tai] + score[e_qs] + score[e_tt]
    R = DUNG / (THE + DUNG) if (THE + DUNG) > 0 else 0.5
    qs_co_can = e_qs in tang_elems
    che_than = 1 if (qs_co_can and score[e_qs] >= 2.0 and score[e_qs] > score[e_an]) else 0
    return {
        "diem_hanh": {e: round(score[e], 4) for e in ELEMS},
        "THE": round(THE, 4), "DUNG": round(DUNG, 4), "R": round(R, 4),
        "diem_quan_sat": round(score[e_qs], 4), "diem_an": round(score[e_an], 4),
        "diem_tai": round(score[e_tai], 4), "diem_thuc_thuong": round(score[e_tt], 4),
        "loc": loc, "CHE_THAN": che_than, "n_hop": n_hop, "n_xung": n_xung,
        "du_doan_H1": "CO" if R >= 0.55 else "KHONG",
        "du_doan_H2": "CO" if che_than == 1 else "KHONG",
        "du_doan_H3": "CO" if R >= 0.55 else "KHONG",
    }


def pillar_vi(pillars):
    return " / ".join(f"{CAN_VI[c]} {CHI_VI[z]}" for c, z, _ in pillars) + ("" if len(pillars) == 4 else " / -")


if __name__ == "__main__":
    import json, sys
    # tự kiểm: lá số mẫu Giáp Tý ngày
    p = chart_from_birth("1984-02-02", "12:00")
    print(pillar_vi(p))
    print(json.dumps(dang_the(p), ensure_ascii=False, indent=1))
