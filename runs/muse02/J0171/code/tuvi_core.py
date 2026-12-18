# -*- coding: utf-8 -*-
"""tuvi_core.py — Bảng nền Tử Vi Đẩu Số tính được bằng code.

Hệ thống hóa theo cổ thư công cộng: 《紫微斗數全書》(Tử Vi Đẩu Số Toàn Thư),
《太微賦》(Thái Vi Phú), 《骨髓賦》(Cốt Tủy Phú). Xem NGUON.md để biết câu nào
đã đối chiếu bản văn, câu nào là diễn giải kiến thức chung.

Quy ước chỉ số địa chi: Tý=0, Sửu=1, Dần=2, Mão=3, Thìn=4, Tỵ=5, Ngọ=6,
Mùi=7, Thân=8, Dậu=9, Tuất=10, Hợi=11.
Quy ước thiên can: Giáp=0, Ất=1, Bính=2, Đinh=3, Mậu=4, Kỷ=5, Canh=6,
Tân=7, Nhâm=8, Quý=9.
Giờ sinh dùng chỉ số địa chi của giờ (Tý=0 ... Hợi=11).
"""
from __future__ import annotations

CAN = ["Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ", "Canh", "Tân", "Nhâm", "Quý"]
CHI = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi", "Thân", "Dậu", "Tuất", "Hợi"]
CAN_HAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
CHI_HAN = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

CUNG_12 = ["Mệnh", "Huynh Đệ", "Phu Thê", "Tử Tức", "Tài Bạch", "Tật Ách",
           "Thiên Di", "Nô Bộc", "Quan Lộc", "Điền Trạch", "Phúc Đức", "Phụ Mẫu"]
CUNG_12_HAN = ["命宮", "兄弟", "夫妻", "子女", "財帛", "疾厄",
                "遷移", "奴僕", "官祿", "田宅", "福德", "父母"]

CHINH_TINH_14 = ["Tử Vi", "Thiên Cơ", "Thái Dương", "Vũ Khúc", "Thiên Đồng", "Liêm Trinh",
                 "Thiên Phủ", "Thái Âm", "Tham Lang", "Cự Môn", "Thiên Tướng", "Thiên Lương",
                 "Thất Sát", "Phá Quân"]

# Ngũ hành / âm dương / tính chất tóm lược của 14 chính tinh (diễn giải kiến thức chung,
# đối chiếu 《諸星問答論》 và 《形性賦》 trong Toàn Thư quyển một).
CHINH_TINH_INFO = {
    "Tử Vi":     {"han": "紫微", "ngu_hanh": "Thổ", "am_duong": "Dương", "he": "Bắc Đẩu",
                  "tinh_chat": "Đế tinh, chủ tôn quý, lãnh đạo, bao dung; cần phụ tá (Tả Hữu, Xương Khúc, Khôi Việt) mới phát huy.",
                  "thu_menh": "Thủ Mệnh: khí chất lãnh đạo, trọng danh dự, thích làm chủ; cô độc nếu thiếu cát tinh hội chiếu."},
    "Thiên Cơ":  {"han": "天機", "ngu_hanh": "Mộc", "am_duong": "Âm", "he": "Nam Đẩu",
                  "tinh_chat": "Mưu trí, biến động, cơ mưu; chủ trí tuệ, kế hoạch, dịch chuyển.",
                  "thu_menh": "Thủ Mệnh: thông minh, linh hoạt, hay thay đổi, giỏi tính toán; dễ bất an, lo xa."},
    "Thái Dương": {"han": "太陽", "ngu_hanh": "Hỏa", "am_duong": "Dương", "he": "Trung Thiên",
                   "tinh_chat": "Quang minh, bác ái, chủ quý (danh vị), cha, chồng; sáng ở ban ngày (Dần–Ngọ), tối ở ban đêm.",
                   "thu_menh": "Thủ Mệnh: nhiệt tình, thẳng thắn, trọng danh; đắc địa thì quý hiển, hãm địa thì lao tâm, hao sức vì người."},
    "Vũ Khúc":   {"han": "武曲", "ngu_hanh": "Kim", "am_duong": "Âm", "he": "Bắc Đẩu",
                  "tinh_chat": "Tài tinh, chủ tiền tài, quyết đoán, cương nghị; hành động thực tế.",
                  "thu_menh": "Thủ Mệnh: cương quyết, giỏi quản lý tài chính, trọng thực tế; cô khắc trong tình cảm nếu gặp sát tinh."},
    "Thiên Đồng": {"han": "天同", "ngu_hanh": "Thủy", "am_duong": "Dương", "he": "Nam Đẩu",
                   "tinh_chat": "Phúc tinh, chủ hưởng thụ, hòa nhã, lười tranh đấu; phúc hậu, ôn hòa.",
                   "thu_menh": "Thủ Mệnh: hiền hòa, dễ thỏa mãn, trọng hưởng thụ; thiếu chí tiến thủ nếu không có cát hóa kích phát."},
    "Liêm Trinh": {"han": "廉貞", "ngu_hanh": "Hỏa", "am_duong": "Âm", "he": "Bắc Đẩu",
                   "tinh_chat": "Đào hoa kiêm quan lộc, chủ tình cảm, quy tắc, tù ngục (hình pháp); đa diện: thanh liêm hoặc phóng túng tùy hội chiếu.",
                   "thu_menh": "Thủ Mệnh: đa tình, trọng nguyên tắc, có sức hút; đắc địa thì thanh quý, hãm địa gặp sát thì thị phi, quan tụng."},
    "Thiên Phủ": {"han": "天府", "ngu_hanh": "Thổ", "am_duong": "Dương", "he": "Nam Đẩu",
                  "tinh_chat": "Kho tàng, chủ tài khố, ổn định, bao dung; quản lý, tích lũy.",
                  "thu_menh": "Thủ Mệnh: ổn trọng, giỏi quản lý, có tài tích lũy, đời sống sung túc; hơi bảo thủ."},
    "Thái Âm":   {"han": "太陰", "ngu_hanh": "Thủy", "am_duong": "Âm", "he": "Trung Thiên",
                  "tinh_chat": "Chủ phú (tài sản), mẹ, vợ; dịu dàng, tinh tế; sáng ban đêm (Dậu–Sửu), tối ban ngày.",
                  "thu_menh": "Thủ Mệnh: ôn nhu, tinh tế, giỏi tích lũy tài sản; đắc địa thì phú quý, hãm địa thì đa sầu, bất an."},
    "Tham Lang": {"han": "貪狼", "ngu_hanh": "Thủy (đới Mộc)", "am_duong": "Dương", "he": "Bắc Đẩu",
                  "tinh_chat": "Đào hoa, dục vọng, đa tài đa nghệ; chủ giao tế, hưởng lạc, học thuật đa dạng; gặp Hỏa/Linh thì phát bạo.",
                  "thu_menh": "Thủ Mệnh: đa tài, khéo giao tế, ham học hỏi lẫn hưởng thụ; dễ sa đà nếu hãm địa gặp sát."},
    "Cự Môn":    {"han": "巨門", "ngu_hanh": "Thủy", "am_duong": "Âm", "he": "Bắc Đẩu",
                  "tinh_chat": "Ám tinh, chủ khẩu thiệt, thị phi; cũng chủ tài ăn nói, nghiên cứu, giảng dạy khi đắc địa hóa cát.",
                  "thu_menh": "Thủ Mệnh: giỏi ăn nói, hay nghi ngờ, dễ thị phi; đắc địa hóa Lộc/Khoa thì thành tài biện luận, giáo dục."},
    "Thiên Tướng": {"han": "天相", "ngu_hanh": "Thủy", "am_duong": "Dương", "he": "Nam Đẩu",
                    "tinh_chat": "Ấn tinh, chủ phụ tá, trung thành, trọng tín nghĩa, ngoại hình đoan chính.",
                    "thu_menh": "Thủ Mệnh: trung hậu, trọng nghĩa khí, giỏi phò tá; cần sao mạnh hội chiếu mới tự lập lớn."},
    "Thiên Lương": {"han": "天梁", "ngu_hanh": "Thổ (đới Mộc)", "am_duong": "Dương", "he": "Nam Đẩu",
                    "tinh_chat": "Ấm tinh, chủ che chở, giải nạn, thọ; thanh cao, thích giúp người, hợp nghề y, giáo dục, giám sát.",
                    "thu_menh": "Thủ Mệnh: nhân hậu, thanh cao, gặp nạn có người cứu; đôi khi cô cao, khó gần."},
    "Thất Sát":  {"han": "七殺", "ngu_hanh": "Kim (đới Hỏa)", "am_duong": "Dương", "he": "Nam Đẩu",
                  "tinh_chat": "Tướng tinh, chủ uy quyền, quyết liệt, khai sáng; thành bại nhanh, hợp quân sự, quản trị, cạnh tranh.",
                  "thu_menh": "Thủ Mệnh: quyết đoán, dám làm, uy nghiêm; đắc địa hội cát thì quyền quý, hãm địa gặp sát thì hình thương, cô độc."},
    "Phá Quân":  {"han": "破軍", "ngu_hanh": "Thủy", "am_duong": "Âm", "he": "Bắc Đẩu",
                  "tinh_chat": "Hao tinh, chủ phá cũ lập mới, biến động lớn; tiên phong, không an phận.",
                  "thu_menh": "Thủ Mệnh: mạnh mẽ, thích đổi mới, đời nhiều biến động; đắc địa hóa Quyền/Lộc thì khai sáng thành công, hãm địa thì hao tán."},
}

# Miếu / vượng / đắc địa / bình hòa / hãm địa rút gọn theo truyền thống Toàn Thư
# (bảng 十二宮廟旺落陷圖). Đây là bản rút gọn 3 mức dùng cho code: "mieu_vuong",
# "dac_dia", "binh_hoa", "ham_dia". Chi tiết từng cung xem RULEBOOK.md.
# Quy ước: dict sao -> {"mieu": [chi...], "vuong": [...], "ham": [...]}
MIEU_HAM = {
    "Tử Vi":     {"mieu": ["Ngọ"], "vuong": ["Dần", "Thân"], "ham": ["Mão", "Dậu", "Tý", "Hợi", "Sửu", "Mùi", "Thìn", "Tuất", "Tỵ"]},
    "Thiên Cơ":  {"mieu": ["Mão", "Thìn", "Ngọ", "Thân"], "vuong": ["Tý", "Dần", "Tuất"], "ham": ["Sửu", "Mùi", "Hợi", "Dậu", "Tỵ"]},
    "Thái Dương": {"mieu": ["Ngọ"], "vuong": ["Dần", "Mão", "Thìn", "Tỵ"], "ham": ["Tuất", "Hợi", "Tý", "Sửu", "Mùi", "Thân", "Dậu"]},
    "Vũ Khúc":   {"mieu": ["Thìn", "Tuất", "Sửu", "Mùi"], "vuong": ["Tý", "Ngọ", "Dần", "Thân"], "ham": ["Mão", "Dậu", "Tỵ", "Hợi"]},
    "Thiên Đồng": {"mieu": ["Tý", "Dần", "Mão", "Thân"], "vuong": ["Ngọ", "Hợi", "Sửu"], "ham": ["Thìn", "Tuất", "Mùi", "Dậu", "Tỵ"]},
    "Liêm Trinh": {"mieu": ["Dần", "Ngọ", "Thân"], "vuong": ["Tý", "Thìn", "Tuất"], "ham": ["Tỵ", "Hợi", "Sửu", "Mùi", "Mão", "Dậu"]},
    "Thiên Phủ": {"mieu": ["Tý", "Ngọ", "Dần", "Thân"], "vuong": ["Thìn", "Tuất", "Sửu", "Mùi", "Tỵ", "Hợi"], "ham": ["Mão", "Dậu"]},
    "Thái Âm":   {"mieu": ["Tý", "Hợi"], "vuong": ["Tuất", "Dậu", "Thân", "Sửu"], "ham": ["Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi"]},
    "Tham Lang": {"mieu": ["Thìn", "Tuất", "Sửu", "Mùi"], "vuong": ["Tý", "Ngọ", "Dần", "Thân"], "ham": ["Mão", "Dậu", "Tỵ", "Hợi"]},
    "Cự Môn":    {"mieu": ["Dần", "Thân", "Tý", "Ngọ"], "vuong": ["Mão", "Dậu", "Hợi"], "ham": ["Thìn", "Tuất", "Sửu", "Mùi", "Tỵ"]},
    "Thiên Tướng": {"mieu": ["Dần", "Ngọ", "Thân"], "vuong": ["Tý", "Thìn", "Tuất", "Mão", "Dậu", "Tỵ"], "ham": ["Sửu", "Mùi", "Hợi"]},
    "Thiên Lương": {"mieu": ["Ngọ", "Thìn", "Tuất", "Sửu", "Mùi"], "vuong": ["Dần", "Thân", "Tý"], "ham": ["Mão", "Dậu", "Tỵ", "Hợi"]},
    "Thất Sát":  {"mieu": ["Dần", "Thân", "Ngọ", "Tý"], "vuong": ["Thìn", "Tuất"], "ham": ["Mão", "Dậu", "Sửu", "Mùi", "Tỵ", "Hợi"]},
    "Phá Quân":  {"mieu": ["Tý", "Ngọ"], "vuong": ["Thìn", "Tuất", "Sửu", "Mùi", "Dần", "Thân"], "ham": ["Mão", "Dậu", "Tỵ", "Hợi"]},
}


def trang_thai_sao(sao: str, chi_idx: int) -> str:
    """Trả về 'mieu' | 'vuong' | 'ham' | 'binh_hoa' cho chính tinh tại cung địa chi."""
    chi = CHI[chi_idx % 12]
    bang = MIEU_HAM.get(sao, {})
    if chi in bang.get("mieu", []):
        return "mieu"
    if chi in bang.get("vuong", []):
        return "vuong"
    if chi in bang.get("ham", []):
        return "ham"
    return "binh_hoa"


def an_menh_than(thang_am: int, gio_chi: int) -> tuple[int, int]:
    """An cung Mệnh và cung Thân.

    Quy tắc cổ điển: cung Dần là tháng giêng; đếm thuận tới tháng sinh,
    rồi đếm nghịch tới giờ sinh được cung Mệnh, đếm thuận tới giờ sinh
    được cung Thân. (Toàn Thư quyển hai, 安身命例.)
    thang_am: 1..12 (tháng âm lịch), gio_chi: 0..11 (Tý=0).
    Trả về (menh_chi, than_chi).
    """
    if not 1 <= thang_am <= 12:
        raise ValueError("thang_am phải trong 1..12")
    if not 0 <= gio_chi <= 11:
        raise ValueError("gio_chi phải trong 0..11")
    vi_tri_thang = (2 + (thang_am - 1)) % 12  # Dần=2 là tháng 1
    menh = (vi_tri_thang - gio_chi) % 12
    than = (vi_tri_thang + gio_chi) % 12
    return menh, than


# Ngũ hổ độn: can năm -> can của cung Dần
NGU_HO_DON = {0: 2, 5: 2,   # Giáp, Kỷ -> Bính Dần
              1: 4, 6: 4,   # Ất, Canh -> Mậu Dần
              2: 6, 7: 6,   # Bính, Tân -> Canh Dần
              3: 8, 8: 8,   # Đinh, Nhâm -> Nhâm Dần
              4: 0, 9: 0}   # Mậu, Quý -> Giáp Dần


def can_cung(can_nam: int, chi_cung: int) -> int:
    """Can của một cung theo ngũ hổ độn (can năm + địa chi cung)."""
    can_dan = NGU_HO_DON[can_nam % 10]
    so_buoc = (chi_cung - 2) % 12  # số bước thuận từ cung Dần tới cung đích
    return (can_dan + so_buoc) % 10


# Nạp âm 60 hoa giáp: (can, chi) -> (tên nạp âm, ngũ hành)
_NAP_AM_TEN = [
    ("Hải Trung Kim", "Kim"), ("Lư Trung Hỏa", "Hỏa"), ("Đại Lâm Mộc", "Mộc"),
    ("Lộ Bàng Thổ", "Thổ"), ("Kiếm Phong Kim", "Kim"), ("Sơn Đầu Hỏa", "Hỏa"),
    ("Giản Hạ Thủy", "Thủy"), ("Thành Đầu Thổ", "Thổ"), ("Bạch Lạp Kim", "Kim"),
    ("Dương Liễu Mộc", "Mộc"), ("Tuyền Trung Thủy", "Thủy"), ("Ốc Thượng Thổ", "Thổ"),
    ("Tích Lịch Hỏa", "Hỏa"), ("Tùng Bách Mộc", "Mộc"), ("Trường Lưu Thủy", "Thủy"),
    ("Sa Trung Kim", "Kim"), ("Sơn Hạ Hỏa", "Hỏa"), ("Bình Địa Mộc", "Mộc"),
    ("Bích Thượng Thổ", "Thổ"), ("Kim Bạch Kim", "Kim"), ("Phú Đăng Hỏa", "Hỏa"),
    ("Thiên Hà Thủy", "Thủy"), ("Đại Trạch Thổ", "Thổ"), ("Thoa Xuyến Kim", "Kim"),
    ("Tang Đố Mộc", "Mộc"), ("Đại Khê Thủy", "Thủy"), ("Sa Trung Thổ", "Thổ"),
    ("Thiên Thượng Hỏa", "Hỏa"), ("Thạch Lựu Mộc", "Mộc"), ("Đại Hải Thủy", "Thủy"),
]
CUC_SO = {"Thủy": 2, "Mộc": 3, "Kim": 4, "Thổ": 5, "Hỏa": 6}
CUC_TEN = {2: "Thủy nhị cục", 3: "Mộc tam cục", 4: "Kim tứ cục", 5: "Thổ ngũ cục", 6: "Hỏa lục cục"}


def nap_am(can: int, chi: int) -> tuple[str, str]:
    """Tên nạp âm và ngũ hành của cặp can-chi (can-chi phải cùng tính chẵn lẻ)."""
    # Tìm chỉ số hoa giáp 0..59 sao cho can = i%10, chi = i%12
    for i in range(60):
        if i % 10 == can % 10 and i % 12 == chi % 12:
            return _NAP_AM_TEN[i // 2]
    raise ValueError(f"Cặp can-chi không hợp lệ: {CAN[can]} {CHI[chi]}")


def dinh_cuc(can_nam: int, menh_chi: int) -> tuple[int, str, str]:
    """Định cục theo can năm và cung Mệnh.

    Lấy can của cung Mệnh (ngũ hổ độn), ghép với chi cung Mệnh thành
    hoa giáp, nạp âm của nó cho ngũ hành cục. Trả về (cuc_so, ten_cuc, nap_am_ten).
    """
    can_menh = can_cung(can_nam, menh_chi)
    ten_na, hanh = nap_am(can_menh, menh_chi)
    cuc = CUC_SO[hanh]
    return cuc, CUC_TEN[cuc], f"{CAN[can_menh]} {CHI[menh_chi]} — {ten_na}"


def an_tu_vi(cuc: int, ngay_am: int) -> int:
    """An sao Tử Vi theo cục và ngày sinh âm lịch.

    Thuật toán cổ điển: tìm số bổ sung nhỏ nhất s >= 0 sao cho
    (ngay + s) chia hết cho cuc; thương q = (ngay + s) / cuc.
    Từ cung Dần đếm thuận q cung (Dần là cung thứ nhất) được vị trí thương;
    s chẵn thì tiến s cung, s lẻ thì lùi s cung. (Toàn Thư quyển hai,
    安紫微天府圖 / 定金木水火土局.)
    """
    if cuc not in (2, 3, 4, 5, 6):
        raise ValueError("cuc phải là 2..6")
    if not 1 <= ngay_am <= 30:
        raise ValueError("ngay_am phải trong 1..30")
    s = 0
    while (ngay_am + s) % cuc != 0:
        s += 1
    q = (ngay_am + s) // cuc
    vi_tri_thuong = (2 + (q - 1)) % 12  # Dần=2
    if s % 2 == 0:
        return (vi_tri_thuong + s) % 12
    return (vi_tri_thuong - s) % 12


# Vòng Tử Vi (nghịch): offset so với Tử Vi
VONG_TU_VI = {"Tử Vi": 0, "Thiên Cơ": -1, "Thái Dương": -3, "Vũ Khúc": -4,
              "Thiên Đồng": -5, "Liêm Trinh": -8}
# Vòng Thiên Phủ (thuận): offset so với Thiên Phủ
VONG_THIEN_PHU = {"Thiên Phủ": 0, "Thái Âm": 1, "Tham Lang": 2, "Cự Môn": 3,
                  "Thiên Tướng": 4, "Thiên Lương": 5, "Thất Sát": 6, "Phá Quân": 10}


def an_14_chinh_tinh(tu_vi_chi: int) -> dict[str, int]:
    """Vị trí 14 chính tinh từ vị trí Tử Vi.

    Thiên Phủ đối xứng với Tử Vi qua trục Dần–Thân:
    phu = (4 - tu_vi) mod 12.
    """
    ket_qua: dict[str, int] = {}
    for sao, off in VONG_TU_VI.items():
        ket_qua[sao] = (tu_vi_chi + off) % 12
    phu = (4 - tu_vi_chi) % 12
    for sao, off in VONG_THIEN_PHU.items():
        ket_qua[sao] = (phu + off) % 12
    return ket_qua


# Bảng Tứ Hóa theo Toàn Thư quyển hai 〈安祿權科忌四星變化訣〉:
# khẩu quyết: 甲廉破武陽，乙機梁紫陰，丙同機昌廉，丁陰同機巨，戊貪陰弼機，
# 己武貪梁曲，庚陽武陰同，辛巨陽曲昌，壬梁紫府武，癸破巨陰貪.
# Thứ tự mỗi dòng: Hóa Lộc, Hóa Quyền, Hóa Khoa, Hóa Kỵ.
TU_HOA = {
    "Giáp": ("Liêm Trinh", "Phá Quân", "Vũ Khúc", "Thái Dương"),
    "Ất":   ("Thiên Cơ", "Thiên Lương", "Tử Vi", "Thái Âm"),
    "Bính": ("Thiên Đồng", "Thiên Cơ", "Văn Xương", "Liêm Trinh"),
    "Đinh": ("Thái Âm", "Thiên Đồng", "Thiên Cơ", "Cự Môn"),
    "Mậu":  ("Tham Lang", "Thái Âm", "Hữu Bật", "Thiên Cơ"),
    "Kỷ":   ("Vũ Khúc", "Tham Lang", "Thiên Lương", "Văn Khúc"),
    "Canh": ("Thái Dương", "Vũ Khúc", "Thái Âm", "Thiên Đồng"),
    "Tân":  ("Cự Môn", "Thái Dương", "Văn Khúc", "Văn Xương"),
    "Nhâm": ("Thiên Lương", "Tử Vi", "Thiên Phủ", "Vũ Khúc"),
    "Quý":  ("Phá Quân", "Cự Môn", "Thái Âm", "Tham Lang"),
}
HOA_TEN = ["Hóa Lộc", "Hóa Quyền", "Hóa Khoa", "Hóa Kỵ"]
HOA_HAN = ["化祿", "化權", "化科", "化忌"]

# Khác biệt trường phái thường gặp (ghi chú, không dùng làm mặc định)
TU_HOA_BIEN_THE = [
    {"can": "Mậu", "hoa": "Hóa Khoa", "toan_thu": "Hữu Bật",
     "bien_the": "Một số phái dùng Thái Dương hóa Khoa cho can Mậu.",
     "ghi_chu": "Khẩu quyết Toàn Thư: 戊貪陰弼機 — 'bật' là Hữu Bật (右弼)."},
    {"can": "Canh", "hoa": "Hóa Khoa/Hóa Kỵ", "toan_thu": "Thái Âm Khoa, Thiên Đồng Kỵ",
     "bien_the": "Phái khác: Thiên Đồng Khoa, Thái Âm Kỵ; hoặc Thiên Phủ Khoa.",
     "ghi_chu": "Khẩu quyết Toàn Thư: 庚陽武陰同 — Âm Khoa, Đồng Kỵ. Đây là can tranh cãi nhiều nhất."},
    {"can": "Nhâm", "hoa": "Hóa Khoa", "toan_thu": "Thiên Phủ",
     "bien_the": "Một số phái dùng Tả Phù hóa Khoa cho can Nhâm.",
     "ghi_chu": "Khẩu quyết Toàn Thư: 壬梁紫府武 — 'phủ' là Thiên Phủ (天府)."},
]


def tu_hoa_theo_can(can_nam: int) -> dict[str, str]:
    """Tứ Hóa của một can năm: {sao: tên hóa}."""
    dong = TU_HOA[CAN[can_nam % 10]]
    return {sao: HOA_TEN[i] for i, sao in enumerate(dong)}


def tam_phuong_tu_chinh(chi_cung: int) -> dict[str, list[int]]:
    """Tam phương tứ chính của một cung địa chi.

    Tam hợp: hai cung cách 4 (chi+4, chi+8). Cung đối (xung chiếu): chi+6.
    """
    c = chi_cung % 12
    return {"ban_cung": [c], "tam_hop": [(c + 4) % 12, (c + 8) % 12], "doi_cung": [(c + 6) % 12]}


def cac_cung_hoi_chieu(chi_cung: int) -> list[int]:
    """Bốn cung thuộc tam phương tứ chính (bản cung + 2 tam hợp + đối cung)."""
    tp = tam_phuong_tu_chinh(chi_cung)
    return tp["ban_cung"] + tp["tam_hop"] + tp["doi_cung"]


# ---- Phụ tinh ----
PHU_TINH_INFO = {
    "Tả Phù":   {"han": "左輔", "ngu_hanh": "Thổ", "cat_hung": "cát",
                 "y_nghia": "Trợ lực, quý nhân, phò tá; tăng sức cho chính tinh đi cùng, nhất là Tử Vi, Thiên Phủ."},
    "Hữu Bật":  {"han": "右弼", "ngu_hanh": "Thủy", "cat_hung": "cát",
                 "y_nghia": "Trợ lực mềm, nhân duyên, phò tá; cùng Tả Phù tạo thế 'phụ bật giáp/拱'."},
    "Văn Xương": {"han": "文昌", "ngu_hanh": "Kim", "cat_hung": "cát",
                  "y_nghia": "Văn học, khoa cử, văn thư, danh tiếng học thuật; hóa Kỵ thì trắc trở giấy tờ, thi cử."},
    "Văn Khúc": {"han": "文曲", "ngu_hanh": "Thủy", "cat_hung": "cát",
                 "y_nghia": "Tài nghệ, nghệ thuật, khẩu tài, đào hoa văn nhã; hóa Kỵ thì thị phi văn thư."},
    "Thiên Khôi": {"han": "天魁", "ngu_hanh": "Hỏa", "cat_hung": "cát",
                   "y_nghia": "Quý nhân dương, cơ hội, đề bạt; 'khôi việt giáp mệnh' chủ quý hiển."},
    "Thiên Việt": {"han": "天鉞", "ngu_hanh": "Hỏa", "cat_hung": "cát",
                   "y_nghia": "Quý nhân âm, trợ giúp kín đáo; cùng Thiên Khôi tạo thế 'tọa quý hướng quý'."},
    "Lộc Tồn":  {"han": "祿存", "ngu_hanh": "Thổ", "cat_hung": "cát",
                 "y_nghia": "Tài lộc bền, tích lũy, phúc thọ; bị Kình Đà giáp hai bên nên 'lộc tồn giáp kình đà' vừa có lộc vừa có áp lực."},
    "Thiên Mã": {"han": "天馬", "ngu_hanh": "Hỏa", "cat_hung": "trung tính thiên cát",
                 "y_nghia": "Dịch chuyển, đi xa, biến động; gặp Lộc (Lộc Tồn/Hóa Lộc) thành 'Lộc Mã giao trì' chủ phát tài nhờ di chuyển."},
    "Kình Dương": {"han": "擎羊", "ngu_hanh": "Kim", "cat_hung": "hung (sát)",
                   "y_nghia": "Hình thương, cạnh tranh, quyết liệt; đắc địa (Thìn Tuất Sửu Mùi) gặp cát tinh thì thành uy quyền ('mã đầu đới kiếm')."},
    "Đà La":    {"han": "陀羅", "ngu_hanh": "Kim", "cat_hung": "hung (sát)",
                 "y_nghia": "Trì trệ, dây dưa, ám tật, thị phi kéo dài; đắc địa thì giảm hung, hóa thành bền bỉ."},
    "Hỏa Tinh": {"han": "火星", "ngu_hanh": "Hỏa", "cat_hung": "hung (sát)",
                 "y_nghia": "Bộc phát, nóng nảy, hỏa tai, đột biến; gặp Tham Lang đắc địa thành cách Hỏa Tham phát bạo."},
    "Linh Tinh": {"han": "鈴星", "ngu_hanh": "Hỏa", "cat_hung": "hung (sát)",
                  "y_nghia": "Âm ỉ, đột ngột, tai họa bất ngờ; gặp Tham Lang đắc địa thành cách Linh Tham."},
    "Địa Không": {"han": "地空", "ngu_hanh": "Hỏa", "cat_hung": "hung (hao)",
                  "y_nghia": "Hư hao, trống rỗng, phá tài, tư tưởng siêu thoát; gặp cát tinh thì giảm, hợp tu hành, nghiên cứu huyền học."},
    "Địa Kiếp": {"han": "地劫", "ngu_hanh": "Hỏa", "cat_hung": "hung (hao)",
                 "y_nghia": "Kiếp đoạt, hao tán, trắc trở bất ngờ; 'không kiếp giáp mệnh' chủ nghèo khó nếu không có cát tinh chế hóa."},
}

# Thiên Khôi / Thiên Việt theo can năm: (Khôi chi, Việt chi)
KHOI_VIET = {"Giáp": (1, 7), "Mậu": (1, 7), "Canh": (1, 7),
             "Ất": (0, 8), "Kỷ": (0, 8),
             "Bính": (11, 9), "Đinh": (11, 9),
             "Nhâm": (3, 5), "Quý": (3, 5),
             "Tân": (6, 2)}
# Lộc Tồn theo can năm
LOC_TON = {"Giáp": 2, "Ất": 3, "Bính": 5, "Mậu": 5, "Đinh": 6, "Kỷ": 6,
           "Canh": 8, "Tân": 9, "Nhâm": 11, "Quý": 0}
# Thiên Mã theo tam hợp chi năm
THIEN_MA = {2: 8, 6: 8, 10: 8,      # Dần Ngọ Tuất -> Thân
            8: 2, 0: 2, 4: 2,       # Thân Tý Thìn -> Dần
            5: 11, 9: 11, 1: 11,    # Tỵ Dậu Sửu -> Hợi
            11: 5, 3: 5, 7: 5}      # Hợi Mão Mùi -> Tỵ
# Hỏa Tinh / Linh Tinh: cung khởi theo tam hợp chi năm
HOA_KHOI = {2: 1, 6: 1, 10: 1,      # Dần Ngọ Tuất: Hỏa khởi Sửu
            8: 2, 0: 2, 4: 2,       # Thân Tý Thìn: Hỏa khởi Dần
            5: 3, 9: 3, 1: 3,       # Tỵ Dậu Sửu: Hỏa khởi Mão
            11: 9, 3: 9, 7: 9}      # Hợi Mão Mùi: Hỏa khởi Dậu
LINH_KHOI = {2: 3, 6: 3, 10: 3,     # Dần Ngọ Tuất: Linh khởi Mão
             8: 10, 0: 10, 4: 10,   # Thân Tý Thìn: Linh khởi Tuất
             5: 10, 9: 10, 1: 10,   # Tỵ Dậu Sửu: Linh khởi Tuất
             11: 10, 3: 10, 7: 10}  # Hợi Mão Mùi: Linh khởi Tuất


def an_phu_tinh(can_nam: int, chi_nam: int, thang_am: int, gio_chi: int) -> dict[str, int]:
    """An 14 phụ tinh quan trọng theo quy tắc cổ điển.

    - Tả Phù: Thìn khởi tháng 1, đếm thuận. Hữu Bật: Tuất khởi tháng 1, đếm nghịch.
    - Văn Xương: Tuất khởi giờ Tý, đếm nghịch. Văn Khúc: Thìn khởi giờ Tý, đếm thuận.
    - Thiên Khôi/Việt, Lộc Tồn: theo can năm. Kình Dương = Lộc Tồn+1, Đà La = Lộc Tồn-1.
    - Thiên Mã: theo tam hợp chi năm.
    - Địa Không: Hợi khởi giờ Tý, đếm nghịch. Địa Kiếp: Hợi khởi giờ Tý, đếm thuận.
    - Hỏa Tinh: khởi theo tam hợp chi năm, đếm thuận tới giờ sinh.
      Linh Tinh: khởi theo tam hợp chi năm, đếm nghịch tới giờ sinh
      (trường phái khác đếm thuận cho Linh; xem KHOANG_TRONG.md).
    """
    can_ten = CAN[can_nam % 10]
    ket_qua: dict[str, int] = {}
    ket_qua["Tả Phù"] = (4 + (thang_am - 1)) % 12
    ket_qua["Hữu Bật"] = (10 - (thang_am - 1)) % 12
    ket_qua["Văn Xương"] = (10 - gio_chi) % 12
    ket_qua["Văn Khúc"] = (4 + gio_chi) % 12
    khoi, viet = KHOI_VIET[can_ten]
    ket_qua["Thiên Khôi"] = khoi
    ket_qua["Thiên Việt"] = viet
    loc = LOC_TON[can_ten]
    ket_qua["Lộc Tồn"] = loc
    ket_qua["Kình Dương"] = (loc + 1) % 12
    ket_qua["Đà La"] = (loc - 1) % 12
    ket_qua["Thiên Mã"] = THIEN_MA[chi_nam % 12]
    ket_qua["Địa Không"] = (11 - gio_chi) % 12
    ket_qua["Địa Kiếp"] = (11 + gio_chi) % 12
    ket_qua["Hỏa Tinh"] = (HOA_KHOI[chi_nam % 12] + gio_chi) % 12
    ket_qua["Linh Tinh"] = (LINH_KHOI[chi_nam % 12] - gio_chi) % 12
    return ket_qua


# ---- Hạn ----
def huong_dai_han(can_nam: int, gioi_tinh: str) -> int:
    """Hướng đại hạn: Dương Nam / Âm Nữ thuận (+1); Âm Nam / Dương Nữ nghịch (-1).

    can_nam chẵn (Giáp Bính Mậu Canh Nhâm) là can dương.
    gioi_tinh: 'nam' | 'nu'.
    """
    can_duong = (can_nam % 2 == 0)
    if (can_duong and gioi_tinh == "nam") or (not can_duong and gioi_tinh == "nu"):
        return 1
    return -1


def dai_han(menh_chi: int, cuc: int, can_nam: int, gioi_tinh: str, so_han: int = 12) -> list[dict]:
    """Danh sách đại hạn: mỗi hạn 10 năm, khởi tại cung Mệnh từ tuổi = cục số.

    Trả về list dict: {thu_tu, cung_chi, tuoi_dau, tuoi_cuoi, can_cung}.
    Tuổi tính theo tuổi mụ (tuổi âm lịch truyền thống).
    """
    huong = huong_dai_han(can_nam, gioi_tinh)
    ket_qua = []
    for i in range(so_han):
        cung = (menh_chi + huong * i) % 12
        tuoi_dau = cuc + 10 * i
        ket_qua.append({
            "thu_tu": i + 1,
            "cung_chi": cung,
            "cung_chi_ten": CHI[cung],
            "tuoi_dau": tuoi_dau,
            "tuoi_cuoi": tuoi_dau + 9,
            "can_cung": CAN[can_cung(can_nam, cung)],
        })
    return ket_qua


# Tiểu hạn: cung khởi theo tam hợp chi năm sinh
TIEU_HAN_KHOI = {2: 4, 6: 4, 10: 4,     # Dần Ngọ Tuất -> Thìn
                 8: 10, 0: 10, 4: 10,   # Thân Tý Thìn -> Tuất
                 5: 7, 9: 7, 1: 7,      # Tỵ Dậu Sửu -> Mùi
                 11: 1, 3: 1, 7: 1}     # Hợi Mão Mùi -> Sửu


def tieu_han(chi_nam: int, gioi_tinh: str, tuoi_mu: int) -> int:
    """Cung tiểu hạn theo tuổi mụ: nam thuận, nữ nghịch từ cung khởi."""
    if tuoi_mu < 1:
        raise ValueError("tuoi_mu phải >= 1")
    khoi = TIEU_HAN_KHOI[chi_nam % 12]
    huong = 1 if gioi_tinh == "nam" else -1
    return (khoi + huong * (tuoi_mu - 1)) % 12


def luu_nien_cung(chi_nam_luu: int) -> int:
    """Cung lưu niên (Thái Tuế): cung trùng địa chi của năm lưu niên."""
    return chi_nam_luu % 12


def lap_la_so(ngay_am: int, thang_am: int, can_nam: int, chi_nam: int,
              gio_chi: int, gioi_tinh: str) -> dict:
    """Lập lá số cơ bản từ ngày giờ âm lịch tự tạo.

    Trả về dict gồm: menh_chi, than_chi, cuc, tu_vi_chi, chinh_tinh {sao: chi},
    phu_tinh {sao: chi}, tu_hoa {sao: hoa}, cung_theo_chi {chi: ten_cung},
    sao_theo_cung {chi: [sao...]}, dai_han (list).
    """
    menh_chi, than_chi = an_menh_than(thang_am, gio_chi)
    cuc, ten_cuc, nap_am_ten = dinh_cuc(can_nam, menh_chi)
    tu_vi_chi = an_tu_vi(cuc, ngay_am)
    chinh = an_14_chinh_tinh(tu_vi_chi)
    phu = an_phu_tinh(can_nam, chi_nam, thang_am, gio_chi)
    hoa = tu_hoa_theo_can(can_nam)

    cung_theo_chi: dict[int, str] = {}
    for i, ten_cung in enumerate(CUNG_12):
        cung_theo_chi[(menh_chi - i) % 12] = ten_cung

    sao_theo_cung: dict[int, list[str]] = {c: [] for c in range(12)}
    for sao, chi in chinh.items():
        sao_theo_cung[chi].append(sao)
    for sao, chi in phu.items():
        sao_theo_cung[chi].append(sao)

    return {
        "ngay_am": ngay_am, "thang_am": thang_am,
        "can_nam": CAN[can_nam % 10], "chi_nam": CHI[chi_nam % 12],
        "gio_chi": CHI[gio_chi % 12], "gioi_tinh": gioi_tinh,
        "menh_chi": menh_chi, "than_chi": than_chi,
        "cuc": cuc, "ten_cuc": ten_cuc, "nap_am_menh": nap_am_ten,
        "tu_vi_chi": tu_vi_chi,
        "chinh_tinh": chinh, "phu_tinh": phu, "tu_hoa": hoa,
        "cung_theo_chi": cung_theo_chi, "sao_theo_cung": sao_theo_cung,
        "dai_han": dai_han(menh_chi, cuc, can_nam, gioi_tinh),
    }


def sao_tai_cung(la_so: dict, ten_cung: str) -> list[str]:
    """Danh sách sao (chính + phụ) tại cung chức năng cho trước, ví dụ 'Mệnh'."""
    for chi, ten in la_so["cung_theo_chi"].items():
        if ten == ten_cung:
            return list(la_so["sao_theo_cung"][chi])
    raise ValueError(f"Không có cung {ten_cung}")


def chi_cua_cung(la_so: dict, ten_cung: str) -> int:
    for chi, ten in la_so["cung_theo_chi"].items():
        if ten == ten_cung:
            return chi
    raise ValueError(f"Không có cung {ten_cung}")


def sao_hoi_chieu(la_so: dict, ten_cung: str) -> dict[str, list[str]]:
    """Sao hội chiếu về một cung theo tam phương tứ chính.

    Trả về {'ban_cung': [...], 'tam_hop': [...], 'doi_cung': [...]}.
    """
    chi = chi_cua_cung(la_so, ten_cung)
    tp = tam_phuong_tu_chinh(chi)
    return {
        "ban_cung": [s for c in tp["ban_cung"] for s in la_so["sao_theo_cung"][c]],
        "tam_hop": [s for c in tp["tam_hop"] for s in la_so["sao_theo_cung"][c]],
        "doi_cung": [s for c in tp["doi_cung"] for s in la_so["sao_theo_cung"][c]],
    }


if __name__ == "__main__":
    demo = lap_la_so(ngay_am=15, thang_am=3, can_nam=0, chi_nam=0, gio_chi=6, gioi_tinh="nam")
    print("Mệnh:", CHI[demo["menh_chi"]], "| Thân:", CHI[demo["than_chi"]],
          "| Cục:", demo["ten_cuc"], "| Tử Vi:", CHI[demo["tu_vi_chi"]])
    for chi in range(12):
        print(f"{CHI[chi]:>5} [{demo['cung_theo_chi'][chi]}]: {', '.join(demo['sao_theo_cung'][chi])}")
