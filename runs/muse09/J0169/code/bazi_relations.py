# -*- coding: utf-8 -*-
"""
Bảng và hàm quan hệ can chi cho J0169.

Quy ước tên: dùng tiếng Việt không dấu trong khóa máy (vd "Giap", "Ty"),
kèm bảng hiển thị có dấu và chữ Hán. Mọi bảng ở đây là giáo lý cổ điển
thuộc phạm vi công cộng, tự viết lại; không chép nguyên văn sách hiện đại.

Lưu ý thuật ngữ:
- "luc_hai" (lục hại) và "luc_xuyen" (lục xuyên, cách gọi hay gặp ở
  Manh Phái) dùng cùng sáu cặp địa chi; module giữ cả hai tên để luật
  Manh Phái và luật Tử Bình đều gọi được.
- "xung_can": thiên can cách nhau sáu vị trong vòng mười can
  (Giáp-Canh, Ất-Tân, Bính-Nhâm, Đinh-Quý); Mậu/Kỷ ở giữa không có
  đối xung trực tiếp theo quy ước này.
"""
from __future__ import annotations

CAN = ["Giap", "At", "Binh", "Dinh", "Mau", "Ky", "Canh", "Tan", "Nham", "Quy"]
CHI = ["Ty", "Suu", "Dan", "Mao", "Thin", "Ty2", "Ngo", "Mui", "Than", "Dau", "Tuat", "Hoi"]
# "Ty" = Tý (子), "Ty2" = Tỵ (巳) để tránh trùng khóa máy.

CAN_HIEN_THI = {
    "Giap": "Giáp (甲)", "At": "Ất (乙)", "Binh": "Bính (丙)", "Dinh": "Đinh (丁)",
    "Mau": "Mậu (戊)", "Ky": "Kỷ (己)", "Canh": "Canh (庚)", "Tan": "Tân (辛)",
    "Nham": "Nhâm (壬)", "Quy": "Quý (癸)",
}
CHI_HIEN_THI = {
    "Ty": "Tý (子)", "Suu": "Sửu (丑)", "Dan": "Dần (寅)", "Mao": "Mão (卯)",
    "Thin": "Thìn (辰)", "Ty2": "Tỵ (巳)", "Ngo": "Ngọ (午)", "Mui": "Mùi (未)",
    "Than": "Thân (申)", "Dau": "Dậu (酉)", "Tuat": "Tuất (戌)", "Hoi": "Hợi (亥)",
}

HANH_CAN = {
    "Giap": "moc", "At": "moc", "Binh": "hoa", "Dinh": "hoa", "Mau": "tho",
    "Ky": "tho", "Canh": "kim", "Tan": "kim", "Nham": "thuy", "Quy": "thuy",
}
HANH_CHI = {  # bản khí của chi
    "Ty": "thuy", "Suu": "tho", "Dan": "moc", "Mao": "moc", "Thin": "tho",
    "Ty2": "hoa", "Ngo": "hoa", "Mui": "tho", "Than": "kim", "Dau": "kim",
    "Tuat": "tho", "Hoi": "thuy",
}
AM_DUONG_CAN = {c: ("duong" if i % 2 == 0 else "am") for i, c in enumerate(CAN)}
AM_DUONG_CHI = {c: ("duong" if i % 2 == 0 else "am") for i, c in enumerate(CHI)}

HANH = ["moc", "hoa", "tho", "kim", "thuy"]
# vòng tương sinh: mộc -> hỏa -> thổ -> kim -> thủy -> mộc
SINH = {"moc": "hoa", "hoa": "tho", "tho": "kim", "kim": "thuy", "thuy": "moc"}
# vòng tương khắc: mộc khắc thổ, thổ khắc thủy, thủy khắc hỏa, hỏa khắc kim, kim khắc mộc
KHAC = {"moc": "tho", "tho": "thuy", "thuy": "hoa", "hoa": "kim", "kim": "moc"}

# Tàng can: bản khí đứng đầu, sau đó trung khí, dư khí (quy ước phổ biến).
TANG_CAN = {
    "Ty": ["Quy"],
    "Suu": ["Ky", "Quy", "Tan"],
    "Dan": ["Giap", "Binh", "Mau"],
    "Mao": ["At"],
    "Thin": ["Mau", "At", "Quy"],
    "Ty2": ["Binh", "Canh", "Mau"],
    "Ngo": ["Dinh", "Ky"],
    "Mui": ["Ky", "Dinh", "At"],
    "Than": ["Canh", "Nham", "Mau"],
    "Dau": ["Tan"],
    "Tuat": ["Mau", "Tan", "Dinh"],
    "Hoi": ["Nham", "Giap"],
}

# Lộc của từng can; Nhận (dương nhận) theo quy ước: can dương lấy chi
# kế sau lộc, can âm thường lấy chi trước lộc (một số phái chỉ luận
# dương nhận cho can dương; ghi cả hai để tra cứu, luật phải nói rõ).
LOC = {
    "Giap": "Dan", "At": "Mao", "Binh": "Ty2", "Dinh": "Ngo", "Mau": "Ty2",
    "Ky": "Ngo", "Canh": "Than", "Tan": "Dau", "Nham": "Hoi", "Quy": "Ty",
}
NHAN = {
    "Giap": "Mao", "At": "Dan", "Binh": "Ngo", "Dinh": "Ty2", "Mau": "Ngo",
    "Ky": "Ty2", "Canh": "Dau", "Tan": "Than", "Nham": "Ty", "Quy": "Hoi",
}

# Thiên can ngũ hợp -> hành hóa (chỉ là ứng viên hóa; thành hóa còn
# tùy điều kiện, xem luật nhóm che_hoa / hinh_xung_hop_xuyen).
HOP_CAN = {
    frozenset(("Giap", "Ky")): "tho",
    frozenset(("At", "Canh")): "kim",
    frozenset(("Binh", "Tan")): "thuy",
    frozenset(("Dinh", "Nham")): "moc",
    frozenset(("Mau", "Quy")): "hoa",
}
XUNG_CAN = {
    frozenset(("Giap", "Canh")), frozenset(("At", "Tan")),
    frozenset(("Binh", "Nham")), frozenset(("Dinh", "Quy")),
}

LUC_HOP = {
    frozenset(("Ty", "Suu")): "tho",
    frozenset(("Dan", "Hoi")): "moc",
    frozenset(("Mao", "Tuat")): "hoa",
    frozenset(("Thin", "Dau")): "kim",
    frozenset(("Ty2", "Than")): "thuy",
    frozenset(("Ngo", "Mui")): None,  # Ngọ-Mùi hợp, hành hóa còn tranh luận
}
LUC_XUNG = {
    frozenset(("Ty", "Ngo")), frozenset(("Suu", "Mui")),
    frozenset(("Dan", "Than")), frozenset(("Mao", "Dau")),
    frozenset(("Thin", "Tuat")), frozenset(("Ty2", "Hoi")),
}
# Lục hại = lục xuyên (cùng sáu cặp, hai tên gọi).
LUC_HAI = {
    frozenset(("Ty", "Mui")), frozenset(("Suu", "Ngo")),
    frozenset(("Dan", "Ty2")), frozenset(("Mao", "Than")),
    frozenset(("Thin", "Hoi")), frozenset(("Dau", "Tuat")),
}
LUC_XUYEN = set(LUC_HAI)

TAM_HOP = {  # hành -> (sinh địa, đế vượng, mộ địa)
    "thuy": ("Than", "Ty", "Thin"),
    "moc": ("Hoi", "Mao", "Mui"),
    "hoa": ("Dan", "Ngo", "Tuat"),
    "kim": ("Ty2", "Dau", "Suu"),
}
TAM_HOI = {  # phương cục
    "moc": ("Dan", "Mao", "Thin"),
    "hoa": ("Ty2", "Ngo", "Mui"),
    "kim": ("Than", "Dau", "Tuat"),
    "thuy": ("Hoi", "Ty", "Suu"),
}
# Tam hình: Dần-Tỵ-Thân (vô ân), Sửu-Tuất-Mùi (trì thế), Tý-Mão (vô lễ),
# tự hình Thìn/Ngọ/Dậu/Hợi. Tý-Mão là cặp hai chi nhưng xếp vào hình.
TAM_HINH = [frozenset(("Dan", "Ty2", "Than")), frozenset(("Suu", "Tuat", "Mui"))]
HINH_CAP = {frozenset(("Ty", "Mao"))}
TU_HINH = {"Thin", "Ngo", "Dau", "Hoi"}

# Khố/mộ: Thìn là thủy khố, Tuất hỏa khố, Sửu kim khố, Mùi mộc khố.
# Đây đồng thời là mộ địa của tam hợp tương ứng.
KHO = {"Thin": "thuy", "Tuat": "hoa", "Suu": "kim", "Mui": "moc"}
MO_CUA_HANH = {hanh: chi for chi, hanh in KHO.items()}
# Chi xung khai từng khố (đối xung trực tiếp).
KHAI_KHO_BANG_XUNG = {"Thin": "Tuat", "Tuat": "Thin", "Suu": "Mui", "Mui": "Suu"}

THAP_THAN = [
    "ty_kien", "kiep_tai", "thuc_than", "thuong_quan", "chinh_tai",
    "thien_tai", "chinh_quan", "that_sat", "chinh_an", "thien_an",
]
THAP_THAN_HIEN_THI = {
    "ty_kien": "tỷ kiên (比肩)", "kiep_tai": "kiếp tài (劫財)",
    "thuc_than": "thực thần (食神)", "thuong_quan": "thương quan (傷官)",
    "chinh_tai": "chính tài (正財)", "thien_tai": "thiên tài (偏財)",
    "chinh_quan": "chính quan (正官)", "that_sat": "thất sát (七殺)",
    "chinh_an": "chính ấn (正印)", "thien_an": "thiên ấn (偏印)",
}
# Phân loại Thể/Dụng theo Manh Phái (mặc định của bộ luật J0169).
THE_THAP_THAN = {"ty_kien", "kiep_tai", "chinh_an", "thien_an"}
DUNG_THAP_THAN = {"thuc_than", "thuong_quan", "chinh_tai", "thien_tai",
                  "chinh_quan", "that_sat"}


def _kiem_can(can: str) -> None:
    if can not in HANH_CAN:
        raise ValueError(f"can không hợp lệ: {can!r}")


def _kiem_chi(chi: str) -> None:
    if chi not in HANH_CHI:
        raise ValueError(f"chi không hợp lệ: {chi!r}")


def sinh(hanh_a: str, hanh_b: str) -> bool:
    """hanh_a sinh hanh_b."""
    return SINH.get(hanh_a) == hanh_b


def khac(hanh_a: str, hanh_b: str) -> bool:
    """hanh_a khắc hanh_b."""
    return KHAC.get(hanh_a) == hanh_b


def thap_than(nhat_chu: str, can: str) -> str:
    """Thập thần của `can` so với nhật chủ `nhat_chu`."""
    _kiem_can(nhat_chu)
    _kiem_can(can)
    h_nc, h_c = HANH_CAN[nhat_chu], HANH_CAN[can]
    cung_am_duong = AM_DUONG_CAN[nhat_chu] == AM_DUONG_CAN[can]
    if h_c == h_nc:
        return "ty_kien" if cung_am_duong else "kiep_tai"
    if sinh(h_nc, h_c):  # nhật chủ sinh ra: thực thương
        return "thuc_than" if cung_am_duong else "thuong_quan"
    if khac(h_nc, h_c):  # nhật chủ khắc: tài
        return "thien_tai" if cung_am_duong else "chinh_tai"
    if khac(h_c, h_nc):  # khắc nhật chủ: quan sát
        return "that_sat" if cung_am_duong else "chinh_quan"
    # còn lại: sinh nhật chủ: ấn
    return "thien_an" if cung_am_duong else "chinh_an"


def thap_than_tang_can(nhat_chu: str, chi: str) -> list[str]:
    """Thập thần của mọi tàng can trong một chi, theo thứ tự tàng can."""
    _kiem_chi(chi)
    return [thap_than(nhat_chu, c) for c in TANG_CAN[chi]]


def hop_can(a: str, b: str) -> bool:
    _kiem_can(a); _kiem_can(b)
    return a != b and frozenset((a, b)) in HOP_CAN


def hanh_hoa_hop_can(a: str, b: str) -> str | None:
    """Hành ứng viên hóa của cặp can hợp, None nếu không hợp."""
    return HOP_CAN.get(frozenset((a, b)))


def xung_can(a: str, b: str) -> bool:
    _kiem_can(a); _kiem_can(b)
    return frozenset((a, b)) in XUNG_CAN


def hop_chi(a: str, b: str) -> bool:
    """Lục hợp địa chi."""
    _kiem_chi(a); _kiem_chi(b)
    return a != b and frozenset((a, b)) in LUC_HOP


def xung(a: str, b: str) -> bool:
    """Lục xung địa chi."""
    _kiem_chi(a); _kiem_chi(b)
    return frozenset((a, b)) in LUC_XUNG


def hai(a: str, b: str) -> bool:
    _kiem_chi(a); _kiem_chi(b)
    return frozenset((a, b)) in LUC_HAI


def xuyen(a: str, b: str) -> bool:
    """Lục xuyên (tên Manh Phái cho lục hại)."""
    _kiem_chi(a); _kiem_chi(b)
    return frozenset((a, b)) in LUC_XUYEN


def hinh(a: str, b: str) -> bool:
    """Hai chi có quan hệ hình (gồm Tý-Mão và tự hình khi a == b)."""
    _kiem_chi(a); _kiem_chi(b)
    if a == b:
        return a in TU_HINH
    cap = frozenset((a, b))
    if cap in HINH_CAP:
        return True
    return any(cap <= bo for bo in TAM_HINH)


def tam_hinh_du(chi_list) -> bool:
    """Có đủ một bộ tam hình ba chi trong danh sách."""
    tap = set(chi_list)
    return any(bo <= tap for bo in TAM_HINH)


def tam_hop_hanh(chi_list) -> list[str]:
    """Các hành có đủ tam hợp trong danh sách chi."""
    tap = set(chi_list)
    return [h for h, bo in TAM_HOP.items() if set(bo) <= tap]


def ban_hop_hanh(chi_list) -> list[str]:
    """Bán hợp: đế vượng đi cùng sinh địa hoặc mộ địa của cùng hành."""
    tap = set(chi_list)
    ket_qua = []
    for h, (sinh_dia, de_vuong, mo_dia) in TAM_HOP.items():
        if de_vuong in tap and (sinh_dia in tap or mo_dia in tap):
            if not set((sinh_dia, de_vuong, mo_dia)) <= tap:
                ket_qua.append(h)
    return ket_qua


def tam_hoi_hanh(chi_list) -> list[str]:
    tap = set(chi_list)
    return [h for h, bo in TAM_HOI.items() if set(bo) <= tap]


def la_kho(chi: str) -> bool:
    _kiem_chi(chi)
    return chi in KHO


def kho_cua(chi: str, hanh: str) -> bool:
    """chi là khố/mộ của hành cho trước."""
    _kiem_chi(chi)
    return KHO.get(chi) == hanh


def khai_kho(chi_kho: str, chi_tac_dong: str) -> bool:
    """chi_tac_dong xung khai khố chi_kho (chỉ xét xung trực tiếp)."""
    _kiem_chi(chi_kho); _kiem_chi(chi_tac_dong)
    return KHAI_KHO_BANG_XUNG.get(chi_kho) == chi_tac_dong


def la_the(thap_than_ten: str) -> bool:
    return thap_than_ten in THE_THAP_THAN


def la_dung(thap_than_ten: str) -> bool:
    return thap_than_ten in DUNG_THAP_THAN


def quan_he_chi(a: str, b: str) -> list[str]:
    """Mọi quan hệ hai chi theo các bảng trên (kể cả tự hình)."""
    _kiem_chi(a); _kiem_chi(b)
    ket_qua = []
    if hop_chi(a, b):
        ket_qua.append("luc_hop")
    if xung(a, b):
        ket_qua.append("luc_xung")
    if hai(a, b):
        ket_qua.append("luc_hai_xuyen")
    if hinh(a, b):
        ket_qua.append("tu_hinh" if a == b else "hinh")
    return ket_qua
