# -*- coding: utf-8 -*-
"""
Áp các luật kiem_dinh_duoc_bang_code=true trong rules.json lên tứ trụ
minh họa TỰ TẠO (không phải người thật) để chứng minh điều kiện luật
chạy được. Xuất DEMO_AP_DUNG.md.

Giả mã của mỗi luật được eval trong namespace đóng (không builtins)
chứa biến/hàm ngữ cảnh của tứ trụ; luật false không chạy vì cần phán
đoán định tính. Đại vận/lưu niên trong demo là giả định minh họa cho
nhóm luật ứng kỳ, không gắn với năm dương lịch cụ thể.
"""
from __future__ import annotations

import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bazi_relations as br

# Tứ trụ tự tạo: (can, chi) cho năm/tháng/ngày/giờ + đại vận/lưu niên giả định.
DEMO = [
    {
        "ten": "Demo A — tài khố Thìn, nhật chủ Giáp",
        "tru": {"nam": ("Mau", "Thin"), "thang": ("Canh", "Than"),
                "ngay": ("Giap", "Ty"), "gio": ("Binh", "Dan")},
        "dai_van": ("Tan", "Dau"), "luu_nien": ("Mau", "Tuat"),
    },
    {
        "ten": "Demo B — quan sát và ấn, nhật chủ Đinh",
        "tru": {"nam": ("Nham", "Tuat"), "thang": ("Quy", "Mao"),
                "ngay": ("Dinh", "Ty2"), "gio": ("At", "Ty2")},
        "dai_van": ("Giap", "Dan"), "luu_nien": ("Binh", "Ngo"),
    },
    {
        "ten": "Demo C — hỏa cục Dần-Ngọ-Tuất chờ điền, nhật chủ Canh",
        "tru": {"nam": ("Binh", "Ngo"), "thang": ("Mau", "Tuat"),
                "ngay": ("Canh", "Than"), "gio": ("Nham", "Ngo")},
        "dai_van": ("Ky", "Mui"), "luu_nien": ("Giap", "Dan"),
    },
    {
        "ten": "Demo D — mộc khố Mùi, nhật chủ Ất",
        "tru": {"nam": ("Quy", "Hoi"), "thang": ("At", "Mao"),
                "ngay": ("At", "Mui"), "gio": ("Dinh", "Mao")},
        "dai_van": ("Binh", "Ty2"), "luu_nien": ("Ky", "Suu"),
    },
]


def _nghich(bang):
    return {v: k for k, v in bang.items()}


def dung_ngu_canh(demo):
    tru = demo["tru"]
    for vi_tri, (can, chi) in tru.items():
        assert br.CAN.index(can) % 2 == br.CHI.index(chi) % 2, \
            f"cặp can chi sai âm dương: {vi_tri} {can}-{chi}"
    can = {k: v[0] for k, v in tru.items()}
    chi = {k: v[1] for k, v in tru.items()}
    nc = can["ngay"]
    can_list = [can[k] for k in ("nam", "thang", "ngay", "gio")]
    chi_list = [chi[k] for k in ("nam", "thang", "ngay", "gio")]
    can_luu_nien, chi_luu_nien = demo["luu_nien"]
    can_dai_van, chi_dai_van = demo["dai_van"]

    # Thập thần xuất hiện: can năm/tháng/giờ + tàng can mọi chi.
    tt_can = [br.thap_than(nc, can[k]) for k in ("nam", "thang", "gio")]
    tt_tang = [t for c in chi_list for t in br.thap_than_tang_can(nc, c)]
    tt_toan = tt_can + tt_tang
    dem = Counter(tt_toan)

    def tt_o(vi_tri_list):
        ket = []
        for vt in vi_tri_list:
            if vt != "ngay":
                ket.append(br.thap_than(nc, can[vt]))
            ket += br.thap_than_tang_can(nc, chi[vt])
        return set(ket)

    tt_chu = tt_o(["ngay", "gio"])
    tt_khach = tt_o(["nam", "thang"])
    hanh_nc = br.HANH_CAN[nc]
    hanh_co_mat = {br.HANH_CAN[c] for c in can_list} | {
        br.HANH_CAN[t] for c in chi_list for t in br.TANG_CAN[c]}

    def co_cap(ham):
        return any(ham(chi_list[i], chi_list[j])
                   for i in range(4) for j in range(i + 1, 4))

    def co_cap_can(ham):
        return any(ham(can_list[i], can_list[j])
                   for i in range(4) for j in range(i + 1, 4))

    def hop_hoa_co_lenh():
        hanh_lenh = br.HANH_CHI[chi["thang"]]
        return any(br.hanh_hoa_hop_can(can_list[i], can_list[j]) == hanh_lenh
                   for i in range(4) for j in range(i + 1, 4))

    def co_thong_quan():
        for a in hanh_co_mat:
            for b in hanh_co_mat:
                if br.khac(a, b) and any(
                        br.sinh(a, c) and br.sinh(c, b) for c in hanh_co_mat):
                    return True
        return False

    def luu_nien_dien_thuc_tam_hop():
        tap = set(chi_list)
        for _h, bo in br.TAM_HOP.items():
            thieu = set(bo) - tap
            if thieu == {chi_luu_nien} and bo[1] in tap:
                return True
        return False

    ngu_canh = {
        # biến trụ
        "nhat_chu": nc,
        "can_nam": can["nam"], "can_thang": can["thang"],
        "can_ngay": can["ngay"], "can_gio": can["gio"],
        "chi_nam": chi["nam"], "chi_thang": chi["thang"],
        "chi_ngay": chi["ngay"], "chi_gio": chi["gio"],
        "can_list": can_list, "chi_list": chi_list,
        "can_luu_nien": can_luu_nien, "chi_luu_nien": chi_luu_nien,
        "can_dai_van": can_dai_van, "chi_dai_van": chi_dai_van,
        "loc_nhat_chu": br.LOC[nc], "nhan_nhat_chu": br.NHAN[nc],
        "hanh_nhat_chu": hanh_nc,
        "hanh_tai": br.KHAC[hanh_nc],
        "hanh_quan": _nghich(br.KHAC)[hanh_nc],
        "hanh_thuc_thuong": br.SINH[hanh_nc],
        "hanh_an": _nghich(br.SINH)[hanh_nc],
        # hàm quan hệ từ bazi_relations
        "xung": br.xung, "hop_chi": br.hop_chi, "hop_can": br.hop_can,
        "xung_can": br.xung_can, "hinh": br.hinh, "hai": br.hai,
        "xuyen": br.xuyen, "la_kho": br.la_kho, "kho_cua": br.kho_cua,
        "khai_kho": br.khai_kho, "sinh": br.sinh, "khac": br.khac,
        "la_the": br.la_the, "la_dung": br.la_dung,
        "tam_hinh_du": br.tam_hinh_du,
        "thap_than_cua": lambda c: br.thap_than(nc, c),
        # hàm ngữ cảnh
        "co_can": lambda c: c in can_list,
        "co_chi": lambda c: c in chi_list,
        "dem_trong": lambda ds: sum(1 for c in ds if c in chi_list),
        "co_thap_than": lambda t: dem[t] > 0,
        "dem_thap_than": lambda t: dem[t],
        "dem_the": lambda: sum(dem[t] for t in br.THE_THAP_THAN),
        "dem_dung": lambda: sum(dem[t] for t in br.DUNG_THAP_THAN),
        "o_chu_thap_than": lambda t: t in tt_chu,
        "o_khach_thap_than": lambda t: t in tt_khach,
        "thong_can": lambda: any(
            t in ("ty_kien", "kiep_tai") for t in tt_tang),
        "nhat_chu_hop_thap_than": lambda t: any(
            br.hop_can(nc, can[k]) and br.thap_than(nc, can[k]) == t
            for k in ("nam", "thang", "gio")),
        "co_cap_xung": lambda: co_cap(br.xung),
        "co_cap_hop": lambda: co_cap(br.hop_chi),
        "co_cap_hinh": lambda: co_cap(br.hinh),
        "co_cap_xuyen": lambda: co_cap(br.xuyen),
        "co_cap_hop_can": lambda: co_cap_can(br.hop_can),
        "co_cap_xung_can": lambda: co_cap_can(br.xung_can),
        "co_cap_hop_kho": lambda: any(
            br.hop_chi(chi_list[i], chi_list[j])
            and (br.la_kho(chi_list[i]) or br.la_kho(chi_list[j]))
            for i in range(4) for j in range(i + 1, 4)),
        "co_kho": lambda: any(br.la_kho(c) for c in chi_list),
        "co_kho_hanh": lambda h: any(br.kho_cua(c, h) for c in chi_list),
        "co_tam_hop": lambda: bool(br.tam_hop_hanh(chi_list)),
        "co_ban_hop": lambda: bool(br.ban_hop_hanh(chi_list)),
        "co_tam_hoi": lambda: bool(br.tam_hoi_hanh(chi_list)),
        "co_tu_hinh": lambda: any(
            chi_list.count(c) >= 2 for c in br.TU_HINH),
        "hop_hoa_co_lenh": hop_hoa_co_lenh,
        "co_thong_quan": co_thong_quan,
        "luu_nien_xung_kho": lambda: any(
            br.la_kho(c) and br.xung(chi_luu_nien, c) for c in chi_list),
        "luu_nien_dien_thuc_tam_hop": luu_nien_dien_thuc_tam_hop,
        "luu_nien_khai_mo_nhat_chu": lambda: (
            br.MO_CUA_HANH[hanh_nc] in chi_list
            and br.xung(chi_luu_nien, br.MO_CUA_HANH[hanh_nc])),
    }
    return ngu_canh


def hien_thi_tru(demo):
    phan = []
    for vt in ("nam", "thang", "ngay", "gio"):
        can, chi = demo["tru"][vt]
        phan.append(f"{vt}: {br.CAN_HIEN_THI[can]} {br.CHI_HIEN_THI[chi]}")
    dv, ln = demo["dai_van"], demo["luu_nien"]
    phan.append(f"đại vận giả định: {br.CAN_HIEN_THI[dv[0]]} {br.CHI_HIEN_THI[dv[1]]}")
    phan.append(f"lưu niên giả định: {br.CAN_HIEN_THI[ln[0]]} {br.CHI_HIEN_THI[ln[1]]}")
    return "; ".join(phan)


def main():
    goc = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(goc, "rules.json"), encoding="utf-8") as f:
        rules = json.load(f)
    luat_code = [r for r in rules if r["kiem_dinh_duoc_bang_code"]]
    dong = [
        "# DEMO_AP_DUNG — Áp luật lên tứ trụ minh họa tự tạo (J0169)",
        "",
        "Bốn tứ trụ dưới đây **tự tạo để minh họa**, không phải người thật;",
        "đại vận/lưu niên là giả định cho nhóm luật ứng kỳ. Chỉ các luật",
        f"`kiem_dinh_duoc_bang_code = true` ({len(luat_code)}/{len(rules)} luật) được chạy;",
        "luật còn lại cần phán đoán định tính nên không eval. Luật 'kích hoạt'",
        "nghĩa là điều kiện máy của luật đúng trên tứ trụ demo, không phải",
        "kết luận mệnh lý về bất kỳ ai.",
        "",
    ]
    tong_kich_hoat = 0
    for demo in DEMO:
        ngu_canh = dung_ngu_canh(demo)
        kich_hoat, loi = [], []
        for r in luat_code:
            try:
                if eval(r["ma_gia_code"], {"__builtins__": {}}, ngu_canh):
                    kich_hoat.append(r)
            except Exception as e:  # báo rõ thay vì nuốt lỗi
                loi.append(f"{r['id']}: {e}")
        tong_kich_hoat += len(kich_hoat)
        dong += [
            f"## {demo['ten']}",
            "",
            hien_thi_tru(demo) + ".",
            "",
            f"Kích hoạt **{len(kich_hoat)}/{len(luat_code)}** luật kiểm định được bằng code:",
            "",
        ]
        dong += [f"- `{r['id']}` ({r['nhom']}) — {r['ten']}" for r in kich_hoat]
        if loi:
            dong += ["", "Lỗi khi chạy giả mã:"] + [f"- {x}" for x in loi]
        dong.append("")
        print(f"{demo['ten']}: {len(kich_hoat)}/{len(luat_code)} luật kích hoạt, "
              f"{len(loi)} lỗi")
    dong += [
        f"Tổng lượt kích hoạt trên {len(DEMO)} tứ trụ demo: {tong_kich_hoat}.",
        "",
    ]
    with open(os.path.join(goc, "DEMO_AP_DUNG.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(dong))


if __name__ == "__main__":
    main()
