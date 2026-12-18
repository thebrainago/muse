"""Tiện ích chung cho ba adapter tối thiểu của J0173.

Quy ước ngữ nghĩa (quan trọng):
- Mỗi adapter tự tính một ``valence`` nội bộ trong [-1, 1]: dương = tín hiệu
  thuận cho chủ đề sự kiện, âm = tín hiệu nghịch cho chủ đề đó.
- ``du_doan`` trong SystemSignal là quan hệ với *chiều hướng đã ghi* của
  LifeEvent: ``ung_ho`` = hệ ủng hộ sự kiện xảy ra đúng chiều hướng đó,
  ``phan_doi`` = hệ nghiêng ngược lại. Nhờ vậy điểm hội tụ dương luôn đọc là
  "các hệ cùng ủng hộ giả thuyết sự kiện", bất kể sự kiện tốt hay xấu.
- Adapter không đọc ``nguon``/``ghi_chu`` và không biết kết quả thật ngoài
  chiều hướng giả thuyết, để tránh rò rỉ nhãn khi hiệu chuẩn sau này.

Mọi luật ở đây là quy tắc tối thiểu tự viết từ giáo lý cổ điển thuộc phạm vi
công cộng / quy ước chu kỳ cơ bản nêu trong đề. Không trích nguyên văn cổ thư,
không dùng tài liệu thương mại hiện đại. Giới hạn từng adapter ghi trong
docstring của nó và trong KHOANG_TRONG.md.
"""

from __future__ import annotations

from datetime import date

CAN = ["Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ", "Canh", "Tân", "Nhâm", "Quý"]
CHI = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi", "Thân", "Dậu", "Tuất", "Hợi"]
# Ngũ hành của can theo thứ tự CAN: Mộc, Mộc, Hỏa, Hỏa, Thổ, Thổ, Kim, Kim, Thủy, Thủy.
CAN_HANH = ["Mộc", "Mộc", "Hỏa", "Hỏa", "Thổ", "Thổ", "Kim", "Kim", "Thủy", "Thủy"]
SINH = {"Mộc": "Hỏa", "Hỏa": "Thổ", "Thổ": "Kim", "Kim": "Thủy", "Thủy": "Mộc"}
KHAC = {"Mộc": "Thổ", "Thổ": "Thủy", "Thủy": "Hỏa", "Hỏa": "Kim", "Kim": "Mộc"}
# Lục hợp (六合) giữa các chi, theo chỉ số trong CHI.
LUC_HOP = {0: 1, 1: 0, 2: 11, 11: 2, 3: 10, 10: 3, 4: 9, 9: 4, 5: 8, 8: 5, 6: 7, 7: 6}

NGUONG_TRUNG_LAP = 0.12


def parse_date(value: str) -> date:
    """Đọc 'YYYY', 'YYYY-MM' hoặc 'YYYY-MM-DD...' thành date (thiếu thì lấy đầu kỳ)."""
    text = str(value).strip().replace("T", " ").split(" ")[0]
    parts = text.split("-")
    year = int(parts[0])
    month = int(parts[1]) if len(parts) > 1 else 1
    day = int(parts[2]) if len(parts) > 2 else 1
    return date(year, month, day)


def tuoi_tai(person: dict, event: dict) -> float:
    """Tuổi (năm thập phân) tại thời điểm bắt đầu sự kiện."""
    born = parse_date(person["ngay_sinh"])
    start = parse_date(event["thoi_gian_bat_dau"])
    return (start - born).days / 365.2425


def can_chi_nam(year: int) -> tuple[int, int]:
    """Chỉ số can/chi của năm dương lịch.

    Mốc: năm 4 sau Công nguyên là Giáp Tý (甲子) theo chu kỳ 60 năm thông dụng.
    Đây là xấp xỉ theo năm dương lịch; ranh giới Lập Xuân/Tết âm lịch không
    được xử lý trong adapter tối thiểu (ghi rõ là giới hạn, chưa chắc ở
    tháng 1-2).
    """
    return (year - 4) % 10, (year - 4) % 12


def chi_gio(gio_sinh: str) -> int:
    """Chỉ số chi của giờ sinh: Tý 23-1h, Sửu 1-3h, ..., Hợi 21-23h."""
    hour = int(str(gio_sinh).split(":")[0])
    return ((hour + 1) // 2) % 12


def quan_he_chi(a: int, b: int) -> str:
    """Quan hệ hai chi: 'xung' (沖, đối nhau), 'hop' (lục hợp), 'trung' (cùng chi), 'thuong'."""
    if a == b:
        return "trung"
    if (a - b) % 12 == 6:
        return "xung"
    if LUC_HOP.get(a) == b:
        return "hop"
    return "thuong"


def cua_so_su_kien(event: dict) -> dict:
    return {
        "bat_dau": event["thoi_gian_bat_dau"],
        "ket_thuc": event.get("thoi_gian_ket_thuc") or event["thoi_gian_bat_dau"],
    }


def signal_tu_valence(
    he: str,
    event: dict,
    valence: float,
    luat: list[str],
    giai_thich: str,
    cua_so: dict | None = None,
    mau_thuan_noi_bo: list[str] | None = None,
    he_so_do_manh: float = 1.0,
) -> dict:
    """Đổi valence nội bộ thành SystemSignal theo chiều hướng sự kiện."""
    valence = max(-1.0, min(1.0, valence))
    chieu = event["chieu_huong"]
    if abs(valence) < NGUONG_TRUNG_LAP:
        du_doan = "trung_lap"
    elif chieu == "trung_tinh":
        du_doan = "trung_lap"
    elif (valence > 0) == (chieu == "tich_cuc"):
        du_doan = "ung_ho"
    else:
        du_doan = "phan_doi"
    do_manh = round(max(0.0, min(1.0, abs(valence) * he_so_do_manh)), 4)
    chi_tiet: dict = {"valence_noi_bo": round(valence, 4)}
    if mau_thuan_noi_bo:
        chi_tiet["mau_thuan_noi_bo"] = mau_thuan_noi_bo
    return {
        "he": he,
        "event_id": event["event_id"],
        "du_doan": du_doan,
        "do_manh": do_manh,
        "cua_so_thoi_gian": cua_so or cua_so_su_kien(event),
        "luat_kich_hoat": sorted(set(luat)),
        "giai_thich": giai_thich,
        "chi_tiet": chi_tiet,
    }


def signal_thieu_du_kien(he: str, event: dict, ly_do: str) -> dict:
    return {
        "he": he,
        "event_id": event["event_id"],
        "du_doan": "khong_du_du_kien",
        "do_manh": 0.0,
        "cua_so_thoi_gian": cua_so_su_kien(event),
        "luat_kich_hoat": [],
        "giai_thich": ly_do,
        "chi_tiet": {"valence_noi_bo": 0.0},
    }


def aggregate_valence(thanh_phan: list[tuple[str, float]]) -> float:
    """Gộp valence các luật: luật mạnh nhất giữ nguyên, các luật còn lại cộng 30%.

    Cách gộp tự viết này tránh việc một luật chính (ví dụ xung khai khố) bị
    nhiều luật phụ ngược dấu làm loãng thành trung lập, đồng thời vẫn ghi
    nhận mâu thuẫn nội bộ qua mau_thuan_noi_bo ở từng adapter.
    """
    if not thanh_phan:
        return 0.0
    sap_xep = sorted(thanh_phan, key=lambda kv: abs(kv[1]), reverse=True)
    tong = sap_xep[0][1] + 0.3 * sum(v for _, v in sap_xep[1:])
    return max(-1.0, min(1.0, tong))
