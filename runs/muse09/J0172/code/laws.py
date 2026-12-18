"""15 luật cốt lõi Manh Phái (盲派) — định nghĩa tính được bằng code.

Mỗi luật: một hàm bắn/không bắn kèm lý do ngắn, một bài toán nhị phân
(cột nhãn), một hướng dự đoán (luôn vận hành hóa sao cho kiểm định một phía
là 'greater': luật bắn -> xác suất nhãn = 1 cao hơn nền). Định nghĩa đầy đủ
trong LUAT_15.md; file này là bản thực thi của đặc tả đó. Mọi thay đổi ở đây
sau đăng ký trước sẽ bị pipeline từ chối (kiểm sha256, xem validator).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from .bazi import ELEMENTS, STEM_ELEMENT, FourPillars, year_pillar_of
from .features import (CATEGORIES, LOC_OF_STEM, NHAN_OF_STEM, TOMB_OF_ELEMENT,
                       Features, branch_clash, branch_combination,
                       branch_xuyen, controls, generates, stem_combination,
                       ten_god)

GUEST = [0, 1]   # khách 客: năm, tháng
HOST = [2, 3]    # chủ 主: ngày, giờ
TAI = CATEGORIES["tài"]
QUAN = CATEGORIES["quan"]
THUC_THUONG = CATEGORIES["thực_thương"]
TY_KIEP = CATEGORIES["tỷ_kiếp"]
AN = CATEGORIES["ấn"]


@dataclass
class LawResult:
    fired: bool
    reason: str


@dataclass
class Law:
    code: str
    name: str
    outcome: str          # cột nhãn nhị phân
    direction: str        # hướng dự đoán (văn bản)
    func: Callable[[Features, dict], LawResult]


def _r(fired: bool, reason: str) -> LawResult:
    return LawResult(fired, reason)


def mp01(f: Features, ctx: dict) -> LawResult:
    """Tài/Quan can lộ ở khách bị can chủ (ngày/giờ) hợp lấy."""
    for i in GUEST:
        if f.stem_gods[i] in TAI | QUAN:
            for j in HOST:
                if stem_combination(f.fp.stems[i], f.fp.stems[j]) is not None:
                    return _r(True, f"can khách vị trí {i} ({f.stem_gods[i]}) "
                                    f"hợp can chủ vị trí {j}")
    return _r(False, "không có tài/quan khách bị can chủ hợp")


def mp02(f: Features, ctx: dict) -> LawResult:
    """Thực Thương (can lộ) chế Quan Sát hiện diện (lộ hoặc tàng)."""
    if f.has(THUC_THUONG, include_hidden=False) and f.has(QUAN):
        return _r(True, "thực thương lộ can và quan sát hiện diện "
                        "(hành thực thương khắc hành quan sát theo cấu trúc thập thần)")
    return _r(False, "thiếu thực thương lộ can hoặc quan sát")


def mp03(f: Features, ctx: dict) -> LawResult:
    """Nhật chủ vượng (proxy) + tỷ kiếp hiện diện + tài hiện diện."""
    if f.is_strong_proxy() and f.has(TY_KIEP) and f.has(TAI):
        return _r(True, "vượng proxy, tỷ kiếp và tài cùng hiện diện")
    return _r(False, "không đủ vượng proxy + tỷ kiếp + tài")


def mp04(f: Features, ctx: dict) -> LawResult:
    """Thương quan can lộ hợp thất sát can lộ."""
    for i, j, a, b in f.stem_pairs():
        gods = {f.stem_gods[i], f.stem_gods[j]}
        if gods == {"Thương Quan", "Thất Sát"} and stem_combination(a, b) is not None:
            return _r(True, f"thương quan (vị trí {i}) hợp thất sát (vị trí {j})")
    return _r(False, "không có cặp thương quan–thất sát hợp can")


def mp05(f: Features, ctx: dict) -> LawResult:
    """Khố chứa tài bị chi khác xung khai."""
    for i in f.kho_with_wealth():
        for j, b in enumerate(f.fp.branches):
            if j != i and branch_clash(f.fp.branches[i], b):
                return _r(True, f"khố chứa tài vị trí {i} bị xung bởi vị trí {j}")
    return _r(False, "không có khố tài bị xung khai")


def mp06(f: Features, ctx: dict) -> LawResult:
    """Khố chứa tài bị lục hợp khóa và không bị xung khai (hướng ngược MP05)."""
    xung_khai = mp05(f, ctx).fired
    for i in f.kho_with_wealth():
        for j, b in enumerate(f.fp.branches):
            if j != i and branch_combination(f.fp.branches[i], b) is not None:
                if xung_khai:
                    return _r(False, "khố tài có hợp nhưng cũng bị xung khai, không tính khóa")
                return _r(True, f"khố chứa tài vị trí {i} bị lục hợp khóa bởi vị trí {j}")
    return _r(False, "không có khố tài bị hợp khóa")


def mp07(f: Features, ctx: dict) -> LawResult:
    """Quan/Tài nhập mộ ở trụ giờ: chi giờ là mộ của hành quan hoặc hành tài
    và thần tương ứng hiện diện trong cục."""
    hour_branch = f.fp.branches[3]
    # hành quan = hành khắc nhật chủ; hành tài = hành nhật chủ khắc
    quan_element = next(e for e in range(5) if controls(e) == f.day_element)
    tai_element = controls(f.day_element)
    if hour_branch == TOMB_OF_ELEMENT[quan_element] and f.has(QUAN):
        return _r(True, "chi giờ là mộ khố của hành quan và quan hiện diện")
    if hour_branch == TOMB_OF_ELEMENT[tai_element] and f.has(TAI):
        return _r(True, "chi giờ là mộ khố của hành tài và tài hiện diện")
    return _r(False, "chi giờ không phải mộ của quan/tài hiện diện")


def mp08(f: Features, ctx: dict) -> LawResult:
    """Thực thần sinh tài: cả hai hiện diện, ít nhất một lộ can."""
    thuc = {"Thực Thần"}
    if f.has(thuc) and f.has(TAI) and (f.has(thuc, include_hidden=False)
                                       or f.has(TAI, include_hidden=False)):
        return _r(True, "thực thần và tài cùng hiện diện, có lộ can")
    return _r(False, "thiếu thực thần hoặc tài (hoặc cả hai chỉ tàng)")


def mp09(f: Features, ctx: dict) -> LawResult:
    """Quan ở khách, có chế ở chủ (thực thương hoặc ấn ở ngày/giờ)."""
    if f.has(QUAN, positions=GUEST) and f.has(THUC_THUONG | AN, positions=HOST):
        return _r(True, "quan ở khách, thực thương/ấn chế ở chủ")
    return _r(False, "không đủ quan khách + chế chủ")


def mp10(f: Features, ctx: dict) -> LawResult:
    """Lộc/Nhận của nhật chủ bị xung hoặc xuyên."""
    targets = {LOC_OF_STEM[f.day_stem]}
    if f.day_stem in NHAN_OF_STEM:
        targets.add(NHAN_OF_STEM[f.day_stem])
    for i, b in enumerate(f.fp.branches):
        if b in targets:
            for j, b2 in enumerate(f.fp.branches):
                if j != i and (branch_clash(b, b2) or branch_xuyen(b, b2)):
                    return _r(True, f"lộc/nhận vị trí {i} bị xung/xuyên bởi vị trí {j}")
    return _r(False, "lộc/nhận không hiện diện hoặc không bị xung/xuyên")


def mp11(f: Features, ctx: dict) -> LawResult:
    """Hợp can hóa thành hành khác hành nhật chủ và thuộc tài/quan/thực thương
    (đổi Thể/Dụng theo vận hành hóa)."""
    for i, j, a, b in f.stem_pairs():
        hoa = stem_combination(a, b)
        if hoa is not None and hoa != f.day_element:
            # thần của hành hóa: lấy can dương đại diện của hành đó
            rep_stem = hoa * 2
            god = ten_god(f.day_stem, rep_stem)
            from .features import god_category
            if god_category(god) in {"tài", "quan", "thực_thương"}:
                return _r(True, f"cặp can vị trí {i}-{j} hợp hóa {ELEMENTS[hoa]} "
                                f"({god}), khác hành nhật chủ")
    return _r(False, "không có hợp hóa đổi dụng theo định nghĩa")


def mp12(f: Features, ctx: dict) -> LawResult:
    """Xuyên vào cung ngày/giờ."""
    for i, j, a, b in f.branch_pairs():
        if branch_xuyen(a, b) and (i in HOST or j in HOST):
            return _r(True, f"xuyên giữa vị trí {i} và {j}, chạm cung ngày/giờ")
    return _r(False, "không có xuyên chạm cung ngày/giờ")


def mp13(f: Features, ctx: dict) -> LawResult:
    """Tài/Quan thấu can và có gốc (tàng can cùng hành với can thấu)."""
    from .bazi import HIDDEN_STEMS
    for i in range(4):
        if f.stem_gods[i] in TAI | QUAN:
            el = STEM_ELEMENT[f.fp.stems[i]]
            if any(STEM_ELEMENT[h] == el
                   for b in f.fp.branches for h in HIDDEN_STEMS[b]):
                return _r(True, f"{f.stem_gods[i]} thấu can vị trí {i} và có gốc")
    return _r(False, "tài/quan không thấu can có gốc")


def mp14(f: Features, ctx: dict) -> LawResult:
    """Nhật chủ vô căn (không thông căn ở chi nào)."""
    if not f.is_rooted():
        return _r(True, "nhật chủ không thông căn")
    return _r(False, "nhật chủ có thông căn")


def mp15(f: Features, ctx: dict) -> LawResult:
    """Lưu niên (năm sự kiện trong ctx['event_year']) xung khai khố chứa tài,
    hoặc hợp động chữ làm công: can lưu niên hợp can tài/quan/thực thương
    trong cục, hoặc chi lưu niên lục hợp/xung chi khố chứa tài.

    Đây là vận hành hóa ứng kỳ trên dữ liệu mô phỏng; đại vận chưa mô hình
    hóa (xem KHOANG_TRONG.md)."""
    event_year = ctx.get("event_year")
    if event_year is None:
        return _r(False, "thiếu event_year trong ngữ cảnh")
    ln = year_pillar_of(int(event_year))
    for i in f.kho_with_wealth():
        if branch_clash(ln.branch, f.fp.branches[i]):
            return _r(True, f"lưu niên {event_year} xung khai khố tài vị trí {i}")
        if branch_combination(ln.branch, f.fp.branches[i]) is not None:
            return _r(True, f"lưu niên {event_year} lục hợp động khố tài vị trí {i}")
    for i in range(4):
        if f.stem_gods[i] in TAI | QUAN | THUC_THUONG and \
                stem_combination(ln.stem, f.fp.stems[i]) is not None:
            return _r(True, f"can lưu niên {event_year} hợp động {f.stem_gods[i]} vị trí {i}")
    return _r(False, f"lưu niên {event_year} không xung/hợp động theo định nghĩa")


LAWS: list[Law] = [
    Law("MP01", "Tài/Quan khách bị chủ hợp lấy", "y_giau_dia_vi",
        "bắn -> giàu/địa vị cao hơn nền", mp01),
    Law("MP02", "Thực Thương chế Quan Sát", "y_quyen_lanh_dao",
        "bắn -> quyền lực/lãnh đạo cao hơn nền", mp02),
    Law("MP03", "Tỷ Kiếp chế Tài (nhật chủ vượng)", "y_giau_dia_vi",
        "bắn -> giàu/địa vị cao hơn nền", mp03),
    Law("MP04", "Thương quan hợp Sát", "y_quyen_lanh_dao",
        "bắn -> quyền lực/lãnh đạo cao hơn nền", mp04),
    Law("MP05", "Khố tài bị xung khai", "y_giau_dia_vi",
        "bắn -> giàu/địa vị cao hơn nền", mp05),
    Law("MP06", "Khố tài bị hợp khóa", "y_tai_kho_phat",
        "bắn -> tài khó phát cao hơn nền (hướng ngược MP05, nhãn đã đảo)",
        mp06),
    Law("MP07", "Quan/Tài nhập mộ ở trụ giờ", "y_ung_ky_muon",
        "bắn -> ứng kỳ muộn cao hơn nền", mp07),
    Law("MP08", "Thực thần sinh Tài", "y_giau_on_dinh",
        "bắn -> giàu ổn định cao hơn nền", mp08),
    Law("MP09", "Quan khách có chế ở chủ", "y_quyen_lanh_dao",
        "bắn -> quyền lực/lãnh đạo cao hơn nền", mp09),
    Law("MP10", "Lộc/Nhận bị xung/xuyên", "y_bien_dong",
        "bắn -> biến động lớn cao hơn nền", mp10),
    Law("MP11", "Hợp hóa đổi Thể/Dụng", "y_doi_huong",
        "bắn -> đổi hướng cục cao hơn nền", mp11),
    Law("MP12", "Xuyên vào cung ngày/giờ", "y_trac_tro",
        "bắn -> trắc trở cao hơn nền", mp12),
    Law("MP13", "Tài/Quan thấu can có gốc", "y_giau_dia_vi",
        "bắn -> giàu/địa vị cao hơn nền (lực mạnh, kết luận rõ hơn)", mp13),
    Law("MP14", "Nhật chủ vô căn", "y_the_yeu_kho_thanh",
        "bắn -> thể yếu/khó thành cao hơn nền (nhãn đã đảo)", mp14),
    Law("MP15", "Lưu niên xung khai khố/hợp động chữ làm công", "y_su_kien",
        "bắn -> sự kiện trong cửa sổ ứng kỳ cao hơn nền", mp15),
]

LAW_BY_CODE = {law.code: law for law in LAWS}


def evaluate_all(fp: FourPillars, ctx: dict | None = None) -> dict[str, LawResult]:
    f = Features(fp)
    ctx = ctx or {}
    return {law.code: law.func(f, ctx) for law in LAWS}
