#!/usr/bin/env python3
"""J0143 — phân loại lại sự kiện J0117/J0132 theo danh mục chặt 2.1 (mục 6.3.7).

Đọc SU_KIEN.csv đã nộp của J0117 và J0132 (định dạng "YYYY (Nt)[*]: mô tả",
dấu * ở J0132 = biến cố biên giới theo đăng ký J0132), gán loại bằng từ khóa
và áp quy tắc cơ học của mục 2.1 đăng ký J0143:
- mat_than (cha/mẹ/vợ/chồng/con mất): chính chỉ khi tuổi < 50.
- benh: chính khi có bằng chứng mức nặng; J0132 dùng cờ biên giới (ii) của
  chính đề đó; J0117 dùng từ khóa mức nặng.
- mat_vi_tri: chính khi có quyết định chính thức; J0132 dùng cờ biên giới
  (iii); J0117 hai biến cố biên giới ghi trong NOTES (NV14 1939, NV15 1947)
  xuống phụ.
- tu_toi, tai_san: chính.
- tu_vong (chính người đó mất ở tuổi mất): phụ.
Đầu ra pooled_old.json cho thong_ke.py + bảng kiểm tay ra stdout.
"""
import csv, json, re, sys

EV = re.compile(r"(\d{4})\s*\((\d+)t\)(\*)?\s*:\s*")
DEATH_SELF = re.compile(r"^(mất|chết)\b|tử vong|tử thương|chết người|hy sinh|qua đời tại|mất tại|mất ngày|mất vì|mất do|mất đột ngột", re.I)
REL = re.compile(r"(cha|mẹ|bố|má|vợ|chồng|con trai|con gái|con)\b[^.;]{0,140}?\b(mất|chết|qua đời)\b|\b(mất|chết)\b[^.;]{0,40}?\b(cha|mẹ|vợ|chồng|con)\b|mồ côi|góa", re.I)
ILL = re.compile(r"bệnh|ốm|sốt rét|hiểm nghèo|ung thư|đau tim|nhồi máu|đột quỵ|tai nạn|chấn thương|gãy|phẫu thuật|mổ|nhập viện|điều trị|liệt|viêm|lao\b|suy tim|nhiễm trùng|mắc |chẩn đoán|thương nặng|bị thương|sức khỏe suy|alzheimer|sa sút trí tuệ|tiểu đường|xuất huyết|mất thai|sảy thai|trầm cảm", re.I)
SEVERE = re.compile(r"bệnh nặng|ốm nặng|đe dọa tính mạng|nhập viện|phẫu thuật|mổ|điều trị dài|điều trị tại|ung thư|đau tim|nhồi máu|đột quỵ|liệt|chấm dứt sự nghiệp|giải nghệ|mất khả năng|nặng", re.I)
POS = re.compile(r"mất chức|cách chức|sa thải|buộc từ chức|buộc rời|treo giò|giải thể|mất giấy phép|bị loại khỏi|mất vị trí|thất nghiệp|mất nguồn thu|hủy hoại sự nghiệp|tan rã|di tản|đình chỉ|thôi giảng dạy|thôi công tác|khởi kiện|từ chối trả phí|kết thúc vai trò|bách hại|áp lực", re.I)
POS_OFFICIAL = re.compile(r"cách chức|sa thải|buộc từ chức|treo giò|giải thể|mất giấy phép|quyết định|đình chỉ|bị loại khỏi|khởi kiện|thắng kiện|hủy hoại sự nghiệp|chấm dứt sự nghiệp", re.I)
PRISON = re.compile(r"bị tù|kết án tù|giam giữ|bắt giam|bị bắt|bắt đưa|trại tập trung|trại cải tạo|trại tù binh|lưu đày|nô lệ|tù binh", re.I)
ASSET = re.compile(r"phá sản|mất tài sản|sụp đổ tài chính|phá hủy nhà|bị phá hủy|phá hủy|mất nhà|tịch thu|trắng tay|cướp hết gia tài|dự án .*?sụp đổ", re.I)
J0117_BORDERLINE = {("NV14", 1939): ("mat_vi_tri", "phu"), ("NV15", 1947): ("mat_vi_tri", "phu")}
# Ghi đè thủ công có lý do (định nghĩa chặt 2.1 khác cờ biên giới J0132 ở prong mất nguồn thu ≥1 năm / quyết định chính thức):
OVERRIDES = {
    ("J0132", "NV12", 1931): ("mat_vi_tri", "chinh", "vụ kiện phí Chrysler hủy hoại sự nghiệp, không còn dự án lớn — mất nguồn thu chính ≥1 năm có nguồn ghi"),
    ("J0132", "NV18", 1929): ("mat_vi_tri", "chinh", "Đại Suy thoái gần như chấm dứt sự nghiệp, không còn tòa nhà lớn ở Chicago — mất nguồn thu chính ≥1 năm có nguồn ghi"),
    ("J0132", "NV22", 1958): ("mat_vi_tri", "chinh", "bị đình chỉ một năm sau khi buộc trở về DDR — quyết định chính thức"),
    ("J0132", "NV22", 1976): ("mat_vi_tri", "chinh", "bị đình chỉ công tác huấn luyện tại SC Leipzig — quyết định chính thức"),
    ("J0117", "NV19", 1958): ("mat_vi_tri", "phu", "thôi giảng dạy vì liên quan Nhân văn giai phẩm; văn bản không ghi quyết định chính thức hay mất nguồn thu ≥1 năm"),
}


def parse_events(text):
    if not text or text.strip().startswith("không ghi nhận"):
        return []
    parts = EV.split(text)
    out = []
    # parts: [prefix, year, age, star, desc, year, age, star, desc, ...]
    for i in range(1, len(parts) - 3, 4):
        year, age, star, desc = int(parts[i]), int(parts[i + 1]), parts[i + 2], parts[i + 3].strip(" ;")
        out.append({"nam": year, "tuoi": age, "bien_gioi_goc": bool(star), "mo_ta": desc})
    return out


def classify(e, tuoi_mat, job, ma):
    d = e["mo_ta"]
    age = e["tuoi"]
    if (job, ma, e["nam"]) in OVERRIDES:
        loai, co, _ = OVERRIDES[(job, ma, e["nam"])]
        return loai, co
    if job == "J0117" and (ma, e["nam"]) in J0117_BORDERLINE:
        return J0117_BORDERLINE[(ma, e["nam"])]
    if age == tuoi_mat and DEATH_SELF.search(d):
        return "tu_vong", "phu"
    if REL.search(d):
        return "mat_than", ("chinh" if age < 50 else "phu")
    if PRISON.search(d):
        return "tu_toi", "chinh"
    if ASSET.search(d):
        return "tai_san", "chinh"
    if ILL.search(d):
        if job == "J0132":
            return "benh", ("phu" if e["bien_gioi_goc"] else "chinh")
        return "benh", ("chinh" if SEVERE.search(d) else "phu")
    if POS.search(d):
        if job == "J0132":
            return "mat_vi_tri", ("phu" if e["bien_gioi_goc"] else "chinh")
        if (ma, e["nam"]) in J0117_BORDERLINE:
            return "mat_vi_tri", "phu"
        return "mat_vi_tri", ("chinh" if POS_OFFICIAL.search(d) else "phu")
    return "khac", "phu"


def load(job, su_kien, nhan_dinh):
    windows = {}
    for r in csv.DictReader(open(nhan_dinh, encoding="utf-8-sig")):
        if r["loai"] == "U2" and len(r["ma_ca"]) == 4:
            a, b = map(int, r["cua_so_tuoi"].split("-"))
            windows[f"{job}-{r['ma_ca']}"] = [a, b]
    ev_chinh, ev_phu, review = {}, {}, []
    for r in csv.DictReader(open(su_kien, encoding="utf-8-sig")):
        ma = r["ma_ca"]
        key = f"{job}-{ma}"
        tuoi_mat = int(r["tuoi_mat"])
        chinh, phu = [], []
        for e in parse_events(r["bien_co"]):
            loai, co = classify(e, tuoi_mat, job, ma)
            review.append((key, e["nam"], e["tuoi"], "*" if e["bien_gioi_goc"] else "", loai, co, e["mo_ta"][:110]))
            (chinh if co == "chinh" else phu).append(e["tuoi"])
        ev_chinh[key], ev_phu[key] = chinh, phu
    return windows, ev_chinh, ev_phu, review


def main(repo, out_path):
    w17, c17, p17, r17 = load("J0117", f"{repo}/runs/muse02/J0117/SU_KIEN.csv", f"{repo}/runs/muse02/J0117/NHAN_DINH_TRUOC.csv")
    w32, c32, p32, r32 = load("J0132", f"{repo}/runs/muse02/J0132/SU_KIEN.csv", f"{repo}/runs/muse02/J0132/NHAN_DINH_TRUOC.csv")
    for row in r17 + r32:
        print(" | ".join(map(str, row)))
    windows = {**w17, **w32}
    ev_chinh = {**c17, **c32}
    ev_phu = {**p17, **p32}
    json.dump({"windows": windows, "events_chinh": ev_chinh, "events_phu": ev_phu},
              open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    def rate(w, e):
        return sum(1 for m in w if any(w[m][0] <= x <= w[m][1] for x in e[m])), len(w)
    print("J0117 chặt:", rate(w17, c17), "| J0132 chặt:", rate(w32, c32), "| gộp cũ:", rate(windows, ev_chinh))
    print("events chinh/phu:", sum(len(v) for v in ev_chinh.values()), sum(len(v) for v in ev_phu.values()))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
