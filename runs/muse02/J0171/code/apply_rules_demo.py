# -*- coding: utf-8 -*-
"""apply_rules_demo.py — Lập lá số minh họa từ ngày giờ TỰ TẠO (không phải người thật),
áp các luật kiem_dinh_duoc_bang_code = true trong rules.json, xuất DEMO_AP_DUNG.md.

Chạy sau build_rules.py: python3 apply_rules_demo.py
"""
import json
from pathlib import Path

from tuvi_core import (
    CHI, CAN, CHINH_TINH_14, lap_la_so, sao_tai_cung, chi_cua_cung,
    tam_phuong_tu_chinh, cac_cung_hoi_chieu, trang_thai_sao,
    tu_hoa_theo_can, can_cung, tieu_han, LOC_TON,
)

BASE = Path(__file__).resolve().parent.parent

CAT_TINH = ["Tả Phù", "Hữu Bật", "Văn Xương", "Văn Khúc", "Thiên Khôi",
            "Thiên Việt", "Lộc Tồn", "Thiên Mã"]
SAT_TINH = ["Kình Dương", "Đà La", "Hỏa Tinh", "Linh Tinh", "Địa Không", "Địa Kiếp"]


def chi_sao(ls, sao):
    if sao in ls["chinh_tinh"]:
        return ls["chinh_tinh"][sao]
    return ls["phu_tinh"][sao]


def sao_hoi_chieu_tat_ca(ls, ten_cung):
    chi = chi_cua_cung(ls, ten_cung)
    return [s for c in cac_cung_hoi_chieu(chi) for s in ls["sao_theo_cung"][c]]


def sao_hoa(ls, hoa):
    for sao, h in ls["tu_hoa"].items():
        if h == hoa:
            return sao
    return None


def cung_ke(chi):
    return [(chi - 1) % 12, (chi + 1) % 12]


def kiem_tra(ls, dieu_kien):
    """Trả về True/False/None (None = loại điều kiện không tự động kiểm trong demo)."""
    loai = dieu_kien.get("loai")
    try:
        if loai == "sao_thu_cung":
            return dieu_kien["sao"] in sao_tai_cung(ls, dieu_kien["cung"])
        if loai == "sao_dong_cung":
            return set(dieu_kien["sao"]) <= set(sao_tai_cung(ls, dieu_kien["cung"]))
        if loai == "sao_hoi_chieu":
            return set(dieu_kien["sao"]) <= set(sao_hoi_chieu_tat_ca(ls, dieu_kien["cung"]))
        if loai == "sao_giap_cung":
            ke = cung_ke(chi_cua_cung(ls, dieu_kien["cung"]))
            return all(chi_sao(ls, s) in ke for s in dieu_kien["sao"])
        if loai == "sao_giap_hoac_thu":
            c = chi_cua_cung(ls, dieu_kien["cung"])
            vung = cung_ke(c) + [c]
            return all(chi_sao(ls, s) in vung for s in dieu_kien["sao"])
        if loai == "sao_thu_cung_bat_ky":
            return chi_sao(ls, dieu_kien["sao"]) in [chi_cua_cung(ls, c) for c in dieu_kien["cung"]]
        if loai == "sao_thu_cung_bat_ky_2":
            return any(chi_sao(ls, s) in [chi_cua_cung(ls, c) for c in dieu_kien["cung"]]
                       for s in dieu_kien["sao"])
        if loai == "sao_thu_cung_va_ham":
            return (chi_sao(ls, dieu_kien["sao"]) in [chi_cua_cung(ls, c) for c in dieu_kien["cung"]]
                    and CHI[chi_sao(ls, dieu_kien["sao"])] in dieu_kien["chi_ham"])
        if loai == "sao_tai_chi":
            return CHI[chi_sao(ls, dieu_kien["sao"])] in dieu_kien["chi"]
        if loai == "hoa_tai_cung":
            return chi_sao(ls, sao_hoa(ls, dieu_kien["hoa"])) in [chi_cua_cung(ls, c) for c in dieu_kien["cung"]]
        if loai == "hoa_xung_chieu":
            return chi_sao(ls, sao_hoa(ls, dieu_kien["hoa"])) == (chi_cua_cung(ls, dieu_kien["cung"]) + 6) % 12
        if loai == "hoa_tai_sao":
            return any(ls["tu_hoa"].get(s) == dieu_kien["hoa"] for s in dieu_kien["sao"])
        if loai == "nhat_nguyet_phan_boi":
            return (trang_thai_sao("Thái Dương", chi_sao(ls, "Thái Dương")) == "ham"
                    and trang_thai_sao("Thái Âm", chi_sao(ls, "Thái Âm")) == "ham")
        if loai == "nhat_nguyet_hoa_ky":
            return ((ls["tu_hoa"].get("Thái Dương") == "Hóa Kỵ"
                     and trang_thai_sao("Thái Dương", chi_sao(ls, "Thái Dương")) in ("mieu", "vuong"))
                    or (ls["tu_hoa"].get("Thái Âm") == "Hóa Kỵ"
                        and trang_thai_sao("Thái Âm", chi_sao(ls, "Thái Âm")) in ("mieu", "vuong")))
        if loai == "loc_ma":
            ma = chi_sao(ls, "Thiên Mã")
            loc = chi_sao(ls, "Lộc Tồn")
            hoa_loc_chi = chi_sao(ls, sao_hoa(ls, "Hóa Lộc"))
            return ma in cac_cung_hoi_chieu(loc) or hoa_loc_chi in cac_cung_hoi_chieu(ma)
        if loai == "loc_ton_giap":
            loc = chi_sao(ls, "Lộc Tồn")
            return (chi_sao(ls, "Kình Dương") == (loc + 1) % 12
                    and chi_sao(ls, "Đà La") == (loc - 1) % 12)
        if loai == "song_loc":
            menh = chi_cua_cung(ls, "Mệnh")
            return (chi_sao(ls, "Lộc Tồn") in cac_cung_hoi_chieu(menh)
                    and chi_sao(ls, sao_hoa(ls, "Hóa Lộc")) in cac_cung_hoi_chieu(menh))
        if loai == "loc_ky_dong_cung":
            return chi_sao(ls, sao_hoa(ls, "Hóa Lộc")) == chi_sao(ls, sao_hoa(ls, "Hóa Kỵ"))
        if loai == "khoa_quyen_loc":
            menh = chi_cua_cung(ls, "Mệnh")
            return all(chi_sao(ls, sao_hoa(ls, h)) in cac_cung_hoi_chieu(menh)
                       for h in ["Hóa Khoa", "Hóa Quyền", "Hóa Lộc"])
        if loai == "menh_vo_chinh_dieu":
            return not any(s in CHINH_TINH_14 for s in sao_tai_cung(ls, "Mệnh"))
        if loai == "tam_hop_cat":
            tp = tam_phuong_tu_chinh(chi_cua_cung(ls, dieu_kien["cung"]))
            sao = [s for c in tp["tam_hop"] for s in ls["sao_theo_cung"][c]]
            return any(s in sao for s in CAT_TINH)
        if loai == "tam_hop_sat":
            tp = tam_phuong_tu_chinh(chi_cua_cung(ls, dieu_kien["cung"]))
            sao = [s for c in tp["tam_hop"] for s in ls["sao_theo_cung"][c]]
            return any(s in sao for s in SAT_TINH)
        if loai in ("dinh_nghia", "doi_cung", "giap_cung", "tam_hop_cuc", "cung_y_nghia"):
            return True  # luật phương pháp/cung: luôn áp dụng được để tra cứu
        if loai == "cach_quan_than":
            return (chi_sao(ls, "Tử Vi") == chi_cua_cung(ls, "Mệnh")
                    and {"Tả Phù", "Hữu Bật"} <= set(sao_hoi_chieu_tat_ca(ls, "Mệnh")))
        if loai == "cach_tu_phu_trieu_vien":
            return {"Tử Vi", "Thiên Phủ"} <= set(sao_hoi_chieu_tat_ca(ls, "Mệnh"))
        if loai == "cach_cndl":
            return {"Thiên Cơ", "Thái Âm", "Thiên Đồng", "Thiên Lương"} <= set(sao_hoi_chieu_tat_ca(ls, "Mệnh"))
        if loai == "cach_spt":
            return {"Thất Sát", "Phá Quân", "Tham Lang"} <= set(sao_hoi_chieu_tat_ca(ls, "Mệnh"))
        if loai == "cach_hoa_tham":
            hc = set(sao_hoi_chieu_tat_ca(ls, "Mệnh"))
            return ("Tham Lang" in hc and "Hỏa Tinh" in hc
                    and trang_thai_sao("Tham Lang", chi_sao(ls, "Tham Lang")) in ("mieu", "vuong"))
        if loai == "cach_linh_tham":
            hc = set(sao_hoi_chieu_tat_ca(ls, "Mệnh"))
            return ("Tham Lang" in hc and "Linh Tinh" in hc
                    and trang_thai_sao("Tham Lang", chi_sao(ls, "Tham Lang")) in ("mieu", "vuong"))
        if loai == "cach_cu_co":
            return (chi_sao(ls, "Cự Môn") == chi_sao(ls, "Thiên Cơ") == chi_cua_cung(ls, "Mệnh")
                    and CHI[chi_sao(ls, "Cự Môn")] in ("Mão", "Dậu"))
        if loai == "cach_nhat_le":
            return (chi_sao(ls, "Thái Dương") == chi_cua_cung(ls, "Mệnh")
                    and CHI[chi_sao(ls, "Thái Dương")] == "Ngọ")
        if loai == "cach_nguyet_lang":
            return (chi_sao(ls, "Thái Âm") == chi_cua_cung(ls, "Mệnh")
                    and CHI[chi_sao(ls, "Thái Âm")] == "Hợi")
        if loai == "cach_thach_trung":
            return (chi_sao(ls, "Cự Môn") == chi_cua_cung(ls, "Mệnh")
                    and CHI[chi_sao(ls, "Cự Môn")] in ("Tý", "Ngọ"))
        if loai == "cach_phu_tuong":
            return {"Thiên Phủ", "Thiên Tướng"} <= set(sao_hoi_chieu_tat_ca(ls, "Mệnh"))
        if loai == "cach_that_sat_trieu_dau":
            return (chi_sao(ls, "Thất Sát") == chi_cua_cung(ls, "Mệnh")
                    and CHI[chi_sao(ls, "Thất Sát")] in ("Dần", "Thân", "Tý", "Ngọ")
                    and chi_sao(ls, "Tử Vi") == (chi_sao(ls, "Thất Sát") + 6) % 12)
        if loai == "cach_nhat_nguyet_tinh_minh":
            return (trang_thai_sao("Thái Dương", chi_sao(ls, "Thái Dương")) in ("mieu", "vuong")
                    and trang_thai_sao("Thái Âm", chi_sao(ls, "Thái Âm")) in ("mieu", "vuong"))
        if loai == "cach_minh_chau":
            return (CHI[chi_cua_cung(ls, "Mệnh")] == "Mùi"
                    and CHI[chi_sao(ls, "Thái Dương")] == "Mão"
                    and CHI[chi_sao(ls, "Thái Âm")] == "Hợi")
        if loai in ("dai_han_khoi", "tieu_han", "luu_nien", "thai_tue", "luu_sao",
                    "dai_han_hoa", "dai_han_sat", "han_khong_kiep"):
            return None  # luật hạn: demo minh họa riêng ở mục hạn, không chấm trúng/không theo lá số tĩnh
    except Exception:
        return None
    return None


LA_SO_DEMO = [
    {"ten": "Lá số minh họa A", "ngay": 18, "thang": 1, "can": 0, "chi_nam": 0,
     "gio": 6, "gioi_tinh": "nam",
     "ghi_chu": "Ngày giờ tự tạo: 18 tháng 1 âm lịch, năm Giáp Tý, giờ Ngọ, nam."},
    {"ten": "Lá số minh họa B", "ngay": 8, "thang": 1, "can": 0, "chi_nam": 0,
     "gio": 0, "gioi_tinh": "nu",
     "ghi_chu": "Ngày giờ tự tạo: 8 tháng 1 âm lịch, năm Giáp Tý, giờ Tý, nữ."},
    {"ten": "Lá số minh họa C", "ngay": 4, "thang": 1, "can": 0, "chi_nam": 0,
     "gio": 0, "gioi_tinh": "nam",
     "ghi_chu": "Ngày giờ tự tạo: 4 tháng 1 âm lịch, năm Giáp Tý, giờ Tý, nam."},
]


def mo_ta_la_so(ls):
    dong = []
    dong.append(f"- Cung Mệnh: {CHI[ls['menh_chi']]}; cung Thân: {CHI[ls['than_chi']]}; "
                f"cục: {ls['ten_cuc']} (nạp âm cung Mệnh: {ls['nap_am_menh']}); "
                f"Tử Vi tại {CHI[ls['tu_vi_chi']]}.")
    hoa = ", ".join(f"{sao} {h}" for sao, h in ls["tu_hoa"].items())
    dong.append(f"- Tứ Hóa sinh năm ({ls['can_nam']}): {hoa}.")
    dong.append("")
    dong.append("| Địa chi | Cung | Sao (chính tinh ghi kèm trạng thái miếu hãm) |")
    dong.append("|---|---|---|")
    for chi in range(12):
        sao_ds = []
        for s in ls["sao_theo_cung"][chi]:
            if s in CHINH_TINH_14:
                tt = {"mieu": "miếu", "vuong": "vượng", "ham": "hãm", "binh_hoa": "bình hòa"}[
                    trang_thai_sao(s, chi)]
                sao_ds.append(f"{s} ({tt})")
            else:
                sao_ds.append(s)
        dong.append(f"| {CHI[chi]} | {ls['cung_theo_chi'][chi]} | {', '.join(sao_ds) if sao_ds else '—'} |")
    return dong


def mo_ta_han(ls, tuoi_mu=35, can_luu=2, chi_luu=2):
    dong = ["", f"### Minh họa hạn (tuổi mụ {tuoi_mu}, năm lưu niên tự tạo {CAN[can_luu]} {CHI[chi_luu]})", ""]
    dh_hien_tai = None
    for dh in ls["dai_han"]:
        if dh["tuoi_dau"] <= tuoi_mu <= dh["tuoi_cuoi"]:
            dh_hien_tai = dh
            break
    if dh_hien_tai:
        can_dh = can_cung(CAN.index(ls["can_nam"]), dh_hien_tai["cung_chi"])
        hoa_dh = ", ".join(f"{s} {h}" for s, h in tu_hoa_theo_can(can_dh).items())
        dong.append(f"- Đại hạn hiện tại: hạn {dh_hien_tai['thu_tu']}, cung {dh_hien_tai['cung_chi_ten']} "
                    f"(tuổi {dh_hien_tai['tuoi_dau']}–{dh_hien_tai['tuoi_cuoi']}), "
                    f"can cung {dh_hien_tai['can_cung']}; Tứ Hóa đại hạn: {hoa_dh}.")
        dong.append(f"- Sao bản mệnh tại cung đại hạn: "
                    f"{', '.join(ls['sao_theo_cung'][dh_hien_tai['cung_chi']]) or '—'}.")
    th = tieu_han(CHI.index(ls["chi_nam"]), ls["gioi_tinh"], tuoi_mu)
    dong.append(f"- Tiểu hạn tuổi {tuoi_mu}: cung {CHI[th]} "
                f"({ls['cung_theo_chi'][th]}), sao: {', '.join(ls['sao_theo_cung'][th]) or '—'}.")
    hoa_luu = ", ".join(f"{s} {h}" for s, h in tu_hoa_theo_can(can_luu).items())
    loc_luu = LOC_TON[CAN[can_luu]]
    dong.append(f"- Lưu niên {CAN[can_luu]} {CHI[chi_luu]}: Thái Tuế nhập cung {CHI[chi_luu]} "
                f"({ls['cung_theo_chi'][chi_luu]}); Tứ Hóa lưu niên: {hoa_luu}; "
                f"Lưu Lộc Tồn tại {CHI[loc_luu]}, Lưu Kình Dương tại {CHI[(loc_luu + 1) % 12]}, "
                f"Lưu Đà La tại {CHI[(loc_luu - 1) % 12]}.")
    dong.append("- Luận năm phải hợp đại hạn + tiểu hạn + lưu niên (luật nhóm han), "
                "không kết luận từ một lớp hạn riêng lẻ.")
    return dong


def main():
    du_lieu = json.loads((BASE / "rules.json").read_text(encoding="utf-8"))
    rules = du_lieu["rules"]
    luat_code = [r for r in rules if r["kiem_dinh_duoc_bang_code"]]

    ra = ["# DEMO ÁP DỤNG LUẬT — J0171", "",
          "Ba lá số dưới đây lập từ **ngày giờ tự tạo**, không phải người thật. "
          "Mỗi lá số được áp toàn bộ luật có `kiem_dinh_duoc_bang_code = true` trong `rules.json`; "
          "bảng kết quả chỉ liệt kê luật **trúng điều kiện**, kèm kết luận và điều kiện phá cách "
          "để người đọc tự kiểm tra phá cách trên lá số. Luật nhóm `han` được minh họa riêng ở mục hạn "
          "của từng lá số vì chúng phụ thuộc tuổi và năm lưu niên, không chấm trúng/không trên lá số tĩnh.", ""]

    tong_trung = {}
    for mau in LA_SO_DEMO:
        ls = lap_la_so(mau["ngay"], mau["thang"], mau["can"], mau["chi_nam"],
                       mau["gio"], mau["gioi_tinh"])
        ra.append(f"## {mau['ten']}")
        ra.append("")
        ra.append(mau["ghi_chu"])
        ra.extend(mo_ta_la_so(ls))

        trung, khong_cham = [], 0
        for r in luat_code:
            kq = kiem_tra(ls, r["dieu_kien"])
            if kq is None:
                khong_cham += 1
            elif kq:
                trung.append(r)
        tong_trung[mau["ten"]] = len(trung)
        ra.append("")
        ra.append(f"### Luật trúng điều kiện ({len(trung)} luật; {khong_cham} luật hạn/phương pháp không chấm trên lá số tĩnh)")
        ra.append("")
        ra.append("| ID | Luật | Kết luận áp dụng | Điều kiện phá cần kiểm tra |")
        ra.append("|---|---|---|---|")
        for r in trung:
            ra.append(f"| {r['id']} | {r['ten']} | {r['ket_luan']} | {r['dieu_kien_pha']} |")
        ra.extend(mo_ta_han(ls))
        ra.append("")

    ra.append("## Tổng kết demo")
    ra.append("")
    for ten, so in tong_trung.items():
        ra.append(f"- {ten}: {so} luật trúng điều kiện.")
    ra.append(f"- Tổng luật kiểm định được bằng code đã áp: {len(luat_code)}/{len(rules)} luật trong rules.json.")
    ra.append("- Demo chỉ chứng minh luật chạy được trên lá số và cho kết quả nhất quán với điều kiện đã mã hóa; "
              "nó không kiểm chứng tính đúng sai của luận đoán Tử Vi trên người thật.")
    (BASE / "DEMO_AP_DUNG.md").write_text("\n".join(ra) + "\n", encoding="utf-8")
    print("Đã ghi DEMO_AP_DUNG.md")
    for ten, so in tong_trung.items():
        print(f"- {ten}: {so} luật trúng")


if __name__ == "__main__":
    main()
