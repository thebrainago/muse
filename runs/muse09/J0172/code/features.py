"""Trích đặc trưng Manh Phái: thập thần, quan hệ can chi, khố, thông căn,
khách/chủ, lộc/nhận, mộ khố.

Vị trí trụ: 0 = năm, 1 = tháng (khách 客), 2 = ngày, 3 = giờ (chủ 主).
"""
from __future__ import annotations

from .bazi import (BRANCH_ELEMENT, ELEMENTS, HIDDEN_STEMS, STEM_ELEMENT,
                   FourPillars)

# Sinh: Mộc->Hỏa->Thổ->Kim->Thủy->Mộc (chỉ số hành +1 mod 5)
# Khắc: Mộc->Thổ, Thổ->Thủy, Thủy->Hỏa, Hỏa->Kim, Kim->Mộc (+2 mod 5)
def generates(e: int) -> int:
    return (e + 1) % 5


def controls(e: int) -> int:
    return (e + 2) % 5


def ten_god(day_stem: int, other_stem: int) -> str:
    """Thập thần (十神) của `other_stem` so với nhật chủ `day_stem`."""
    de, oe = STEM_ELEMENT[day_stem], STEM_ELEMENT[other_stem]
    same_polarity = (day_stem % 2) == (other_stem % 2)
    if oe == de:
        return "Tỷ Kiên" if same_polarity else "Kiếp Tài"
    if oe == generates(de):       # nhật chủ sinh ra
        return "Thực Thần" if same_polarity else "Thương Quan"
    if oe == controls(de):        # nhật chủ khắc (tài)
        return "Thiên Tài" if same_polarity else "Chính Tài"
    if de == controls(oe):        # khắc nhật chủ (quan sát)
        return "Thất Sát" if same_polarity else "Chính Quan"
    # oe sinh de (ấn)
    return "Thiên Ấn" if same_polarity else "Chính Ấn"


CATEGORIES = {
    "tài": {"Chính Tài", "Thiên Tài"},
    "quan": {"Chính Quan", "Thất Sát"},
    "thực_thương": {"Thực Thần", "Thương Quan"},
    "tỷ_kiếp": {"Tỷ Kiên", "Kiếp Tài"},
    "ấn": {"Chính Ấn", "Thiên Ấn"},
}


def god_category(god: str) -> str:
    for cat, gods in CATEGORIES.items():
        if god in gods:
            return cat
    raise ValueError(god)


# --- Quan hệ thiên can ---
# Ngũ hợp (五合): cặp can -> hành hóa
STEM_COMBINATIONS = {
    frozenset((0, 5)): 2,   # Giáp Kỷ hóa Thổ
    frozenset((1, 6)): 3,   # Ất Canh hóa Kim
    frozenset((2, 7)): 4,   # Bính Tân hóa Thủy
    frozenset((3, 8)): 0,   # Đinh Nhâm hóa Mộc
    frozenset((4, 9)): 1,   # Mậu Quý hóa Hỏa
}


def stem_combination(a: int, b: int) -> int | None:
    """Hành hóa nếu hai can hợp nhau, ngược lại None."""
    if a == b:
        return None
    return STEM_COMBINATIONS.get(frozenset((a, b)))


# --- Quan hệ địa chi ---
# Lục hợp (六合): cặp chi -> hành hóa (quy ước phổ biến; Ngọ Mùi lấy Thổ)
BRANCH_COMBINATIONS = {
    frozenset((0, 1)): 2,    # Tý Sửu hóa Thổ
    frozenset((2, 11)): 0,   # Dần Hợi hóa Mộc
    frozenset((3, 10)): 1,   # Mão Tuất hóa Hỏa
    frozenset((4, 9)): 3,    # Thìn Dậu hóa Kim
    frozenset((5, 8)): 4,    # Tỵ Thân hóa Thủy
    frozenset((6, 7)): 2,    # Ngọ Mùi hóa Thổ
}

# Xuyên (穿) theo đúng 6 cặp đề bài cho; lưu ý bộ cặp này trùng lục hại (六害)
# cổ điển — ghi rõ trong LUAT_15.md/NOTES.md, không tách hai khái niệm.
XUYEN_PAIRS = {frozenset(p) for p in
               [(0, 7), (1, 6), (2, 5), (8, 11), (3, 4), (9, 10)]}
# Tý-Mùi, Sửu-Ngọ, Dần-Tỵ, Thân-Hợi, Mão-Thìn, Dậu-Tuất

# Hình (刑): tam hình Dần-Tỵ-Thân, Sửu-Tuất-Mùi; Tý-Mão tương hình;
# Thìn/Ngọ/Dậu/Hợi tự hình (chỉ tính khi chi xuất hiện >= 2 lần).
HINH_GROUPS = [{2, 5, 8}, {1, 10, 7}]
HINH_PAIR = frozenset((0, 3))          # Tý-Mão
TU_HINH = {4, 6, 9, 11}                # Thìn Ngọ Dậu Hợi


def branch_clash(a: int, b: int) -> bool:
    """Lục xung (六沖)."""
    return (a - b) % 12 == 6


def branch_combination(a: int, b: int) -> int | None:
    if a == b:
        return None
    return BRANCH_COMBINATIONS.get(frozenset((a, b)))


def branch_xuyen(a: int, b: int) -> bool:
    return a != b and frozenset((a, b)) in XUYEN_PAIRS


def branch_hai(a: int, b: int) -> bool:
    """Lục hại — trùng bộ cặp xuyên của đề; giữ hàm riêng để ghi nhận."""
    return branch_xuyen(a, b)


def branch_hinh(a: int, b: int) -> bool:
    """Hình giữa hai chi phân biệt (tự hình xử lý riêng theo số lần xuất hiện)."""
    if a == b:
        return False
    if frozenset((a, b)) == HINH_PAIR:
        return True
    return any(a in g and b in g for g in HINH_GROUPS)


# --- Khố / mộ ---
KHO_BRANCHES = {4, 10, 1, 7}           # Thìn Tuất Sửu Mùi
# Mộ khố theo hành (墓庫): Mộc->Mùi, Hỏa->Tuất, Thổ->Thìn, Kim->Sửu, Thủy->Thìn
TOMB_OF_ELEMENT = {0: 7, 1: 10, 2: 4, 3: 1, 4: 4}

# Lộc (祿) theo can ngày; Nhận (刃, dương nhận) chỉ cho can dương.
LOC_OF_STEM = {0: 2, 1: 3, 2: 5, 3: 6, 4: 5, 5: 6, 6: 8, 7: 9, 8: 11, 9: 0}
NHAN_OF_STEM = {0: 3, 2: 6, 4: 6, 6: 9, 8: 0}   # Giáp-Mão, Bính/Mậu-Ngọ, Canh-Dậu, Nhâm-Tý


class Features:
    """Đặc trưng trích từ một tứ trụ."""

    def __init__(self, fp: FourPillars):
        self.fp = fp
        self.day_stem = fp.day_stem
        self.day_element = STEM_ELEMENT[self.day_stem]
        # Thập thần can lộ theo vị trí (can ngày = nhật chủ, ghi "Nhật Chủ")
        self.stem_gods = [
            "Nhật Chủ" if i == 2 else ten_god(self.day_stem, s)
            for i, s in enumerate(fp.stems)
        ]
        # Thập thần tàng can theo vị trí chi: list[(can, thần)]
        self.hidden_gods = [
            [(h, ten_god(self.day_stem, h)) for h in HIDDEN_STEMS[b]]
            for b in fp.branches
        ]

    # --- truy vấn thần ---
    def stem_positions(self, gods: set[str]) -> list[int]:
        return [i for i, g in enumerate(self.stem_gods) if g in gods]

    def hidden_positions(self, gods: set[str]) -> list[int]:
        return [i for i, hs in enumerate(self.hidden_gods)
                if any(g in gods for _, g in hs)]

    def positions(self, gods: set[str], include_hidden: bool = True) -> list[int]:
        pos = set(self.stem_positions(gods))
        if include_hidden:
            pos |= set(self.hidden_positions(gods))
        return sorted(pos)

    def has(self, gods: set[str], positions: list[int] | None = None,
            include_hidden: bool = True) -> bool:
        found = self.positions(gods, include_hidden)
        if positions is None:
            return bool(found)
        return any(p in positions for p in found)

    def category_positions(self, cat: str, include_hidden: bool = True) -> list[int]:
        return self.positions(CATEGORIES[cat], include_hidden)

    # --- thông căn / vượng suy proxy ---
    def root_branches(self) -> list[int]:
        """Chi có tàng can cùng hành với nhật chủ (thông căn 通根)."""
        return [i for i, b in enumerate(self.fp.branches)
                if any(STEM_ELEMENT[h] == self.day_element for h in HIDDEN_STEMS[b])]

    def is_rooted(self) -> bool:
        return bool(self.root_branches())

    def is_strong_proxy(self) -> bool:
        """Proxy 'nhật chủ vượng' vận hành hóa: thông căn ở >= 2 chi,
        hoặc lộc hiện diện kèm ít nhất 1 căn. Không phải phán đoán vượng suy
        đầy đủ của trường phái; ghi rõ là proxy trong LUAT_15.md."""
        roots = self.root_branches()
        if len(roots) >= 2:
            return True
        loc = LOC_OF_STEM[self.day_stem]
        return len(roots) >= 1 and loc in self.fp.branches

    # --- khố chứa tài ---
    def kho_with_wealth(self) -> list[int]:
        """Vị trí chi là khố (Thìn/Tuất/Sửu/Mùi) và tàng can chứa thần tài."""
        out = []
        for i, b in enumerate(self.fp.branches):
            if b in KHO_BRANCHES and any(
                    g in CATEGORIES["tài"] for _, g in self.hidden_gods[i]):
                out.append(i)
        return out

    # --- quan hệ giữa các trụ ---
    def branch_pairs(self):
        bs = self.fp.branches
        for i in range(4):
            for j in range(i + 1, 4):
                yield i, j, bs[i], bs[j]

    def stem_pairs(self):
        ss = self.fp.stems
        for i in range(4):
            for j in range(i + 1, 4):
                yield i, j, ss[i], ss[j]

    def summary(self) -> dict:
        return {
            "tu_tru": str(self.fp),
            "can_lo_than": self.stem_gods,
            "thong_can": self.is_rooted(),
            "so_can": len(self.root_branches()),
            "vuong_proxy": self.is_strong_proxy(),
            "kho_chua_tai_vi_tri": self.kho_with_wealth(),
        }
