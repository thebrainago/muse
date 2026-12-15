#!/usr/bin/env python3
"""J0132 — lập lá số Manh Phái (Bát Tự) và dãy đại vận.

Quy ước (chốt trong DANG_KY_TRUOC.md): lunar_python, sect=1 (ngày đổi 23:00),
năm/tháng theo tiết khí; đại vận theo can năm âm/dương và giới; tuổi = năm − năm sinh.
Giờ sinh None = lá số ba trụ. Xuất bản tóm tắt ẩn danh cho nhóm luận đoán mù:
giới, trụ (can/chi), dãy đại vận kèm khoảng tuổi.
"""
from lunar_python import Solar

CAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
CHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
CAN_VI = {"甲": "Giáp", "乙": "Ất", "丙": "Bính", "丁": "Đinh", "戊": "Mậu", "己": "Kỷ", "庚": "Canh", "辛": "Tân", "壬": "Nhâm", "癸": "Quý"}
CHI_VI = {"子": "Tý", "丑": "Sửu", "寅": "Dần", "卯": "Mão", "辰": "Thìn", "巳": "Tỵ", "午": "Ngọ", "未": "Mùi", "申": "Thân", "酉": "Dậu", "戌": "Tuất", "亥": "Hợi"}


def chart(ngay_sinh, gio_sinh, gioi):
    """Trả dict lá số: trụ năm/tháng/ngày(/giờ), đại vận [(can, chi, tuổi đầu, tuổi cuối)]."""
    y, m, d = map(int, ngay_sinh.split("-"))
    hh, mm = (12, 0)
    if gio_sinh and gio_sinh != "khong_ro":
        hh, mm = map(int, gio_sinh.split(":"))
    lunar = Solar.fromYmdHms(y, m, d, hh, mm, 0).getLunar()
    ec = lunar.getEightChar()
    ec.setSect(1)
    pillars = {
        "nam": (ec.getYear()[0], ec.getYear()[1]),
        "thang": (ec.getMonth()[0], ec.getMonth()[1]),
        "ngay": (ec.getDay()[0], ec.getDay()[1]),
    }
    if gio_sinh and gio_sinh != "khong_ro":
        pillars["gio"] = (ec.getTime()[0], ec.getTime()[1])
    yun = ec.getYun(1 if gioi == "nam" else 0)
    dai_van = []
    for dv in yun.getDaYun():
        gz = dv.getGanZhi()
        if not gz:
            continue
        start_age = dv.getStartYear() - y
        end_age = dv.getEndYear() - y
        dai_van.append((gz[0], gz[1], start_age, end_age))
    return {"pillars": pillars, "dai_van": dai_van, "start_age": yun.getStartYear() - y}


def pillar_str(pillars):
    parts = []
    for k in ("nam", "thang", "ngay", "gio"):
        if k in pillars:
            c, z = pillars[k]
            parts.append(f"{CAN_VI[c]} {CHI_VI[z]}")
    if "gio" not in pillars:
        parts.append("-")
    return " / ".join(parts)


def brief_text(ma_ca, gioi, ch):
    """Bản tóm tắt ẩn danh cho nhóm luận: không tên, không năm sinh."""
    lines = [f"### {ma_ca}", f"- Giới: {'nam' if gioi == 'nam' else 'nữ'}", f"- Trụ: {pillar_str(ch['pillars'])}"]
    lines.append(f"- Nhật chủ: {CAN_VI[ch['pillars']['ngay'][0]]}")
    lines.append("- Đại vận (tuổi đầu–cuối theo hiệu số năm):")
    for c, z, a, b in ch["dai_van"]:
        lines.append(f"  - {CAN_VI[c]} {CHI_VI[z]}: {a}–{b}")
    return "\n".join(lines)


if __name__ == "__main__":
    ch = chart("1900-01-01", "khong_ro", "nam")
    print(brief_text("NV00", "nam", ch))
