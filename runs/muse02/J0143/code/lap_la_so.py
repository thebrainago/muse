#!/usr/bin/env python3
"""J0143 — lập lá số Manh Phái (Bát Tự), gán mã NV và sinh bản tóm tắt ẩn danh.

Quy ước (DANG_KY_TRUOC.md mục 3.4): lunar_python, sect=1 (ngày đổi 23:00),
năm/tháng theo tiết khí; đại vận theo can năm âm/dương và giới; tuổi vận
theo hiệu số năm. Giờ sinh khong_ro = lá số ba trụ. Mã NV01–NV120 gán theo
thứ tự xáo trộn seed 20261220 trên danh sách mẫu đã chốt (thứ tự đầu vào:
F1, F2, F3, F4, trong khung theo thứ tự duyệt). Ca MAU_THUAN ngày sinh có
lá số biến thể mang mã NVxxb (biến thể thứ hai NVxxc).

Đầu vào: sample.json — danh sách dict {ten, khung, gioi, ngay_sinh,
gio_sinh, noi_sinh, variants: [ngay_sinh_bien_the,...]}.
Đầu ra: charts.json (mã ↔ tên + lá số, chỉ dùng nội bộ điều phối) và
briefs.md (bản tóm tắt ẩn danh cho ba nhóm luận: giới, trụ, nhật chủ,
dãy đại vận; không tên, không năm sinh).
"""
import json, random, sys
from lunar_python import Solar

CAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
CHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
CAN_VI = {"甲": "Giáp", "乙": "Ất", "丙": "Bính", "丁": "Đinh", "戊": "Mậu", "己": "Kỷ", "庚": "Canh", "辛": "Tân", "壬": "Nhâm", "癸": "Quý"}
CHI_VI = {"子": "Tý", "丑": "Sửu", "寅": "Dần", "卯": "Mão", "辰": "Thìn", "巳": "Tỵ", "午": "Ngọ", "未": "Mùi", "申": "Thân", "酉": "Dậu", "戌": "Tuất", "亥": "Hợi"}
SEED = 20261220


def chart(ngay_sinh, gio_sinh, gioi):
    y, m, d = map(int, ngay_sinh.split("-"))
    hh, mm = (12, 0)
    if gio_sinh and gio_sinh != "khong_ro":
        hh, mm = map(int, gio_sinh.split(":"))
    ec = Solar.fromYmdHms(y, m, d, hh, mm, 0).getLunar().getEightChar()
    ec.setSect(1)
    pillars = [("nam", ec.getYear()), ("thang", ec.getMonth()), ("ngay", ec.getDay())]
    if gio_sinh and gio_sinh != "khong_ro":
        pillars.append(("gio", ec.getTime()))
    pil = [(CAN_VI[gz[0]], CHI_VI[gz[1]]) for _, gz in pillars]
    dai_van = []
    for dv in ec.getYun(1 if gioi == "nam" else 0).getDaYun():
        gz = dv.getGanZhi()
        if gz:
            dai_van.append([CAN_VI[gz[0]], CHI_VI[gz[1]], dv.getStartYear() - y, dv.getEndYear() - y])
    return {"pillars": pil, "dai_van": dai_van, "nhat_chu": pil[2][0]}


def pillar_str(pil):
    parts = [f"{c} {z}" for c, z in pil]
    if len(pil) == 3:
        parts.append("-")
    return " / ".join(parts)


def brief_text(ma_ca, gioi, ch):
    lines = [f"### {ma_ca}", f"- Giới: {'nam' if gioi == 'nam' else 'nữ'}",
             f"- Trụ: {pillar_str(ch['pillars'])}", f"- Nhật chủ: {ch['nhat_chu']}",
             "- Đại vận (tuổi đầu–cuối theo hiệu số năm):"]
    for c, z, a, b in ch["dai_van"]:
        lines.append(f"  - {c} {z}: {a}–{b}")
    return "\n".join(lines)


def main(sample_path, charts_path, briefs_path):
    sample = json.load(open(sample_path, encoding="utf-8"))
    order = list(range(len(sample)))
    random.Random(SEED).shuffle(order)
    codes = {}
    for rank, idx in enumerate(order, 1):
        codes[idx] = f"NV{rank:02d}" if rank < 100 else f"NV{rank}"
    out = []
    briefs = []
    for idx, p in enumerate(sample):
        ma = codes[idx]
        ch = chart(p["ngay_sinh"], p.get("gio_sinh", "khong_ro"), p["gioi"])
        rec = {**p, "ma_ca": ma, "chart": ch, "variant_charts": []}
        briefs.append(brief_text(ma, p["gioi"], ch))
        for vi, vdate in enumerate(p.get("variants", [])):
            vma = ma + "bcdef"[vi]
            vch = chart(vdate, p.get("gio_sinh", "khong_ro"), p["gioi"])
            rec["variant_charts"].append({"ma_ca": vma, "ngay_sinh": vdate, "chart": vch})
            briefs.append(brief_text(vma, p["gioi"], vch))
        out.append(rec)
    out.sort(key=lambda r: (len(r["ma_ca"]), r["ma_ca"]))
    json.dump(out, open(charts_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # briefs in code order (variants right after their main chart in `out` order is lost; rebuild)
    brief_map = {}
    for rec in out:
        brief_map[rec["ma_ca"]] = brief_text(rec["ma_ca"], rec["gioi"], rec["chart"])
        for v in rec["variant_charts"]:
            brief_map[v["ma_ca"]] = brief_text(v["ma_ca"], rec["gioi"], v["chart"])
    keys = sorted(brief_map, key=lambda k: (int(k[2:5].rstrip("bcdef")) if False else (len(k.rstrip("bcdef")), k)))
    keys = sorted(brief_map, key=lambda k: (int("".join(ch for ch in k if ch.isdigit())), k))
    with open(briefs_path, "w", encoding="utf-8") as f:
        f.write("# J0143 — bản tóm tắt ẩn danh cho luận đoán mù\n\n")
        f.write("\n\n".join(brief_map[k] for k in keys) + "\n")
    print(f"sample={len(sample)} charts={len(out)} briefs={len(brief_map)} variants={sum(len(r['variant_charts']) for r in out)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
