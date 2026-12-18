# -*- coding: utf-8 -*-
"""
Bộ kiểm thử tuvi_v2.py (job J0155) — chạy bằng unittest:
    python3 -m unittest test_tuvi_v2 -v
Mọi giá trị kỳ vọng đều có nguồn công khai ghi trong docstring từng test.
"""
import unittest
from datetime import datetime

from tuvi_v2_fixed import compute_tuvi_chart, extract_tuvi_features, tam_phuong_tu_chinh

HANOI = dict(tz="Asia/Bangkok", lat=21.03, lon=105.85)


def chart(dt, gender="nam", **kw):
    kw.setdefault("hour_mode", "clock")
    return compute_tuvi_chart(dt, gender=gender, **kw)


def menh_palace(c):
    return [p for p in c["palaces"] if p["ten_cung"] == "Mệnh"][0]


def menh_stars(c):
    return [m["ten"] for m in menh_palace(c)["chinh_tinh"]]


class TestLunarCalendar(unittest.TestCase):
    def test_tet_2024(self):
        """Tết Giáp Thìn 2024 = 10/02/2024 dương lịch (lịch VN/TQ đều vậy)."""
        c = chart(datetime(2024, 2, 10, 12, 0), **HANOI)
        self.assertEqual((c["lunar"]["year"], c["lunar"]["month"], c["lunar"]["day"]), (2024, 1, 1))
        self.assertEqual(c["can_chi"]["nam"]["gan_chi"], "Giáp Thìn")

    def test_leap_month_2023(self):
        """Năm 2023 nhuận tháng 2: 20/02/2023 = mùng 1 tháng 2 thường;
        22/03/2023 = mùng 1 tháng 2 nhuận (lịch VN & TQ trùng năm này)."""
        c1 = chart(datetime(2023, 2, 20, 12, 0), **HANOI)
        self.assertEqual((c1["lunar"]["month"], c1["lunar"]["day"], c1["lunar"]["is_leap"]), (2, 1, False))
        c2 = chart(datetime(2023, 3, 22, 12, 0), **HANOI)
        self.assertEqual((c2["lunar"]["month"], c2["lunar"]["day"], c2["lunar"]["is_leap"]), (2, 1, True))

    def test_vietnam_1985_differs_from_china(self):
        """VN≠TQ 1985: Tết VN 21/01/1985 (TQ 20/02/1985), VN nhuận tháng 2
        (21/03–19/04/1985). Nguồn: 123tool.online, lichvansu.com (Hồ Ngọc Đức)."""
        c = chart(datetime(1985, 1, 21, 12, 0), **HANOI)
        self.assertEqual((c["lunar"]["year"], c["lunar"]["month"], c["lunar"]["day"]), (1985, 1, 1))
        c = chart(datetime(1985, 3, 21, 12, 0), **HANOI)
        self.assertEqual((c["lunar"]["month"], c["lunar"]["day"], c["lunar"]["is_leap"]), (2, 1, True))

    def test_leap_month_effective_month_rule(self):
        """Quy ước tháng nhuận: ngày 1–15 tính tháng nhuận, 16+ tính tháng sau.
        2023 nhuận tháng 2 (22/03–19/04): 25/03 = nhuận 2 ngày 4 -> hiệu lực 2;
        10/04 = nhuận 2 ngày 20 -> hiệu lực 3."""
        c1 = chart(datetime(2023, 3, 25, 12, 0), **HANOI)
        self.assertEqual(c1["lunar"]["effective_month"], 2)
        c2 = chart(datetime(2023, 4, 10, 12, 0), **HANOI)
        self.assertEqual((c2["lunar"]["day"], c2["lunar"]["effective_month"]), (20, 3))


class TestReferenceChartsThientue1988(unittest.TestCase):
    """Nguồn: thientue.vn lịch lá số 27/9/1988 dương (âm 17/8 Mậu Thìn), nam.
    URL: https://thientue.vn/lich-la-so-tu-vi.html?ngay=27&thang=9&nam=1988&gioitinh=nam
    Dùng hour_mode='clock' vì trang phân theo canh giờ đồng hồ."""

    def _check(self, hour, menh, cuc, stars, tuvi):
        c = chart(datetime(1988, 9, 27, hour, 30), **HANOI)
        self.assertEqual(c["menh_can_chi"], menh)
        self.assertEqual(c["cuc"]["ten"], cuc)
        self.assertEqual(menh_stars(c), stars)
        self.assertEqual(c["tu_vi_chi"], tuvi)

    def test_1988_ty_hour(self):
        """Giờ Tý: Mệnh Tân Dậu, Vô chính diệu, Mộc Tam Cục, Tử Vi Ngọ."""
        self._check(0, "Tân Dậu", "Mộc Tam Cục", [], "Ngọ")

    def test_1988_suu_hour(self):
        """Giờ Sửu: Mệnh Canh Thân, Phá Quân, Mộc Tam Cục, Tử Vi Ngọ."""
        self._check(2, "Canh Thân", "Mộc Tam Cục", ["Phá Quân"], "Ngọ")

    def test_1988_dan_hour(self):
        """Giờ Dần: Mệnh Kỷ Mùi, Liêm Trinh+Thất Sát, Hỏa Lục Cục, Tử Vi Mão."""
        self._check(4, "Kỷ Mùi", "Hỏa Lục Cục", ["Liêm Trinh", "Thất Sát"], "Mão")

    def test_1988_thin_hour(self):
        """Giờ Thìn: Mệnh Đinh Tỵ, Cự Môn, Thổ Ngũ Cục, Tử Vi Dần (Thiên Phủ Dần)."""
        self._check(8, "Đinh Tỵ", "Thổ Ngũ Cục", ["Cự Môn"], "Dần")
        c = chart(datetime(1988, 9, 27, 8, 30), **HANOI)
        self.assertEqual(c["thien_phu_chi"], "Dần")

    def test_1988_ngo_hour(self):
        """Giờ Ngọ: Mệnh Ất Mão, Vô chính diệu, Thủy Nhị Cục, Tử Vi Dậu."""
        self._check(12, "Ất Mão", "Thủy Nhị Cục", [], "Dậu")

    def test_1988_than_hour(self):
        """Giờ Thân: Mệnh Ất Sửu, Thiên Phủ, Kim Tứ Cục, Tử Vi Mão."""
        self._check(16, "Ất Sửu", "Kim Tứ Cục", ["Thiên Phủ"], "Mão")

    def test_1988_ty_minor_stars(self):
        """Giờ Tý 1988 phụ tinh tại các cung (thientue): Lộc Tồn Tỵ, Kình Dương Ngọ,
        Đà La Thìn, Thiên Mã Dần, Tả Phù Hợi, Hữu Bật Mão, Văn Xương Tuất,
        Văn Khúc Thìn, Thiên Khôi Sửu, Thiên Việt Mùi."""
        c = chart(datetime(1988, 9, 27, 0, 30), **HANOI)
        by_branch = {p["chi"]: [m["ten"] for m in p["phu_tinh"]] for p in c["palaces"]}
        self.assertIn("Lộc Tồn", by_branch["Tỵ"])
        self.assertIn("Kình Dương", by_branch["Ngọ"])
        self.assertIn("Đà La", by_branch["Thìn"])
        self.assertIn("Thiên Mã", by_branch["Dần"])
        self.assertIn("Tả Phù", by_branch["Hợi"])
        self.assertIn("Hữu Bật", by_branch["Mão"])
        self.assertIn("Văn Xương", by_branch["Tuất"])
        self.assertIn("Văn Khúc", by_branch["Thìn"])
        self.assertIn("Thiên Khôi", by_branch["Sửu"])
        self.assertIn("Thiên Việt", by_branch["Mùi"])


class TestReferenceChartsThientue1991(unittest.TestCase):
    """Nguồn: thientue.vn 07/5/1991 dương (âm 23/3 Tân Mùi), nam.
    URL: https://thientue.vn/lich-la-so-tu-vi.html?ngay=7&thang=5&nam=1991&gioitinh=nam"""

    def test_1991_ty_hour(self):
        """Giờ Tý: Mệnh Nhâm Thìn, Liêm Trinh+Thiên Phủ, Thủy Nhị Cục, Tử Vi Tý."""
        c = chart(datetime(1991, 5, 7, 0, 30), **HANOI)
        self.assertEqual(c["menh_can_chi"], "Nhâm Thìn")
        self.assertEqual(c["cuc"]["ten"], "Thủy Nhị Cục")
        self.assertEqual(menh_stars(c), ["Liêm Trinh", "Thiên Phủ"])
        self.assertEqual(c["tu_vi_chi"], "Tý")

    def test_1991_mao_hour_tuvi_thien(self):
        """Giờ Mão: Mệnh Tân Sửu, Thiên Lương, Thổ Ngũ Cục, Tử Vi Thân.
        (Ca này phân biệt công thức Tử Vi: số dư chẵn đi thuận.)"""
        c = chart(datetime(1991, 5, 7, 6, 30), **HANOI)
        self.assertEqual(c["menh_can_chi"], "Tân Sửu")
        self.assertEqual(menh_stars(c), ["Thiên Lương"])
        self.assertEqual(c["tu_vi_chi"], "Thân")

    def test_1991_tuat_hour(self):
        """Giờ Tuất: Mệnh Giáp Ngọ, Tử Vi, Kim Tứ Cục."""
        c = chart(datetime(1991, 5, 7, 20, 30), **HANOI)
        self.assertEqual(c["menh_can_chi"], "Giáp Ngọ")
        self.assertEqual(menh_stars(c), ["Tử Vi"])
        self.assertEqual(c["cuc"]["ten"], "Kim Tứ Cục")

    def test_1991_tan_sihua(self):
        """Tân Mùi Tứ Hóa năm sinh (thientue & x-iztro): Lộc Cự Môn, Quyền Thái Dương,
        Khoa Văn Khúc, Kỵ Văn Xương."""
        c = chart(datetime(1991, 5, 7, 12, 0), **HANOI)
        th = c["tu_hoa_nam_sinh"]
        self.assertEqual((th["Hóa Lộc"], th["Hóa Quyền"], th["Hóa Khoa"], th["Hóa Kỵ"]),
                         ("Cự Môn", "Thái Dương", "Văn Khúc", "Văn Xương"))


class TestReferenceChartsIztroEzfateWicklune(unittest.TestCase):
    def test_iztro_2000(self):
        """iztro/x-iztro docs ví dụ: 2000-08-16 giờ Dần nữ.
        Âm 2000-7-17; trụ Canh Thìn-Giáp Thân-Bính Ngọ-Canh Dần; Mộc Tam Cục;
        Mệnh Ngọ (Tử Vi), Thân Tuất; Canh Hóa Lộc Thái Dương.
        Nguồn: https://pypi.org/project/x-iztro/0.7.1/ và x-iztro.x-haose.com"""
        c = compute_tuvi_chart(datetime(2000, 8, 16, 4, 0), "Asia/Bangkok",
                               21.03, 105.85, "nu", hour_mode="clock")
        self.assertEqual((c["lunar"]["year"], c["lunar"]["month"], c["lunar"]["day"]), (2000, 7, 17))
        self.assertEqual(c["can_chi"]["nam"]["gan_chi"], "Canh Thìn")
        self.assertEqual(c["can_chi"]["thang"]["gan_chi"], "Giáp Thân")
        self.assertEqual(c["can_chi"]["ngay"]["gan_chi"], "Bính Ngọ")
        self.assertEqual(c["can_chi"]["gio"]["gan_chi"], "Canh Dần")
        self.assertEqual(c["cuc"]["ten"], "Mộc Tam Cục")
        self.assertEqual(c["menh_chi"], "Ngọ")
        self.assertEqual(c["than_chi"], "Tuất")
        self.assertEqual(c["tu_vi_chi"], "Ngọ")
        self.assertEqual(c["tu_hoa_nam_sinh"]["Hóa Lộc"], "Thái Dương")

    def test_ezfate_1983(self):
        """ezfate.com ví dụ dùng chung: 1983-04-16 08:00 (giờ Thìn), âm tháng 3 ngày 4;
        Mệnh Tý trụ Giáp Tử; Thân Thân (Tài Bạch); Tử Vi Dần; Quý Hóa Lộc Phá Quân,
        Quyền Cự Môn, Khoa Thái Âm, Kỵ Tham Lang.
        Nguồn: https://ezfate.com/en/zi-wei-dou-shu-calculator?d=1983-04-16&t=08%3A00&g=f&s=0&b=23"""
        c = compute_tuvi_chart(datetime(1983, 4, 16, 8, 0), "Asia/Bangkok",
                               21.03, 105.85, "nu", hour_mode="clock")
        self.assertEqual((c["lunar"]["month"], c["lunar"]["day"]), (3, 4))
        self.assertEqual(c["menh_chi"], "Tý")
        self.assertEqual(c["menh_can_chi"], "Giáp Tý")
        self.assertEqual(c["than_chi"], "Thân")
        self.assertEqual(c["tu_vi_chi"], "Dần")
        th = c["tu_hoa_nam_sinh"]
        self.assertEqual((th["Hóa Lộc"], th["Hóa Quyền"], th["Hóa Khoa"], th["Hóa Kỵ"]),
                         ("Phá Quân", "Cự Môn", "Thái Âm", "Tham Lang"))

    def test_wicklune_1995_leap8(self):
        """wicklune.app ví dụ: 03/10/1995 19:30 New York (giờ Tuất), âm tháng 8 nhuận
        ngày 9, năm Ất Hợi; Mệnh Hợi (Đinh) Thái Dương; Thổ Ngũ Cục; Thân Mùi;
        Tử Vi Dần (Điền Trạch, đồng cung Thiên Phủ).
        Nguồn: https://wicklune.app/calculators/zi-wei-dou-shu-calculator"""
        c = compute_tuvi_chart(datetime(1995, 10, 3, 19, 30), "America/New_York",
                               40.71, -73.99, "nu", hour_mode="clock")
        self.assertEqual((c["lunar"]["month"], c["lunar"]["day"], c["lunar"]["is_leap"]), (8, 9, True))
        self.assertEqual(c["can_chi"]["nam"]["gan_chi"], "Ất Hợi")
        self.assertEqual(c["menh_chi"], "Hợi")
        self.assertEqual(menh_stars(c), ["Thái Dương"])
        self.assertEqual(c["cuc"]["ten"], "Thổ Ngũ Cục")
        self.assertEqual(c["than_chi"], "Mùi")
        self.assertEqual(c["tu_vi_chi"], "Dần")
        self.assertEqual(c["thien_phu_chi"], "Dần")


class TestTrueSolarTimeAndLateZi(unittest.TestCase):
    def test_lon_correction_far_east(self):
        """Chân Thái Dương Thời lệch kinh độ: sinh 07:50 giờ đồng hồ tại lon 139.7,
        tz UTC+9 (kinh tuyến chuẩn 135): hiệu chỉnh +4×4.7=+18.8 phút + EoT (~+10
        phút đầu tháng 4) -> giờ Thìn (7–9h). Tại lon chuẩn 135 cùng giờ đồng hồ
        + EoT vẫn Thìn? Chọn mốc sát ranh giới: 07:40 tại lon 139.7 (TST ~08:09 Thìn)
        so với 07:40 tại lon 120 (TST ~06:30 Mão)."""
        east = compute_tuvi_chart(datetime(2024, 4, 5, 7, 40), 9, 35.68, 139.7, "nam")
        west = compute_tuvi_chart(datetime(2024, 4, 5, 7, 40), 9, 35.68, 120.0, "nam")
        self.assertEqual(east["can_chi"]["gio"]["chi"], "Thìn")
        self.assertEqual(west["can_chi"]["gio"]["chi"], "Mão")

    def test_clock_mode_ignores_correction(self):
        """hour_mode='clock' dùng giờ đồng hồ: 07:40 luôn là giờ Thìn bất kể kinh độ."""
        c = compute_tuvi_chart(datetime(2024, 4, 5, 7, 40), 9, 35.68, 120.0, "nam",
                               hour_mode="clock")
        self.assertEqual(c["can_chi"]["gio"]["chi"], "Thìn")

    def test_eot_range_and_lon_formula(self):
        """EoT xấp xỉ NOAA luôn trong [−20, +20] phút trong năm;
        hiệu chỉnh kinh độ = 4 phút × (lon − kinh tuyến chuẩn)."""
        c = compute_tuvi_chart(datetime(2024, 6, 1, 12, 0), "Asia/Bangkok",
                               21.03, 120.0, "nam")
        self.assertAlmostEqual(c["lon_correction_minutes"], 4.0 * (120.0 - 105.0), places=6)
        self.assertTrue(-20 <= c["equation_of_time_minutes"] <= 20)

    def test_late_zi_same_day_vs_next_day(self):
        """Ranh giới giờ Tý muộn 23:30: same_day giữ ngày âm hiện tại (can ngày
        không đổi), next_day sang ngày âm kế (can ngày đổi, ngày âm +1)."""
        dt = datetime(2024, 3, 15, 23, 30)
        a = chart(dt, late_zi="same_day", **HANOI)
        b = chart(dt, late_zi="next_day", **HANOI)
        self.assertEqual(a["can_chi"]["gio"]["chi"], "Tý")
        self.assertEqual(b["can_chi"]["gio"]["chi"], "Tý")
        self.assertEqual(b["lunar"]["day"], a["lunar"]["day"] + 1)
        self.assertNotEqual(a["can_chi"]["ngay"]["gan_chi"], b["can_chi"]["ngay"]["gan_chi"])


class TestStructure(unittest.TestCase):
    def test_tu_vi_thien_phu_symmetry_all_positions(self):
        """Đối xứng Tử Vi–Thiên Phủ qua trục Dần–Thân: với mọi vị trí Tử Vi,
        Thiên Phủ ở chi đối xứng (bảng tuvikeuoanhtran.com)."""
        expected_phu = {"Tý": "Thìn", "Sửu": "Mão", "Dần": "Dần", "Mão": "Sửu",
                        "Thìn": "Tý", "Tỵ": "Hợi", "Ngọ": "Tuất", "Mùi": "Dậu",
                        "Thân": "Thân", "Dậu": "Mùi", "Tuất": "Ngọ", "Hợi": "Tỵ"}
        seen = {}
        base = datetime(1990, 1, 1, 12, 0)
        for i in range(730):
            dt = base + __import__("datetime").timedelta(days=i)
            c = chart(dt, **HANOI)
            seen[c["tu_vi_chi"]] = c["thien_phu_chi"]
        for tv, phu in expected_phu.items():
            self.assertEqual(seen.get(tv), phu, f"Tử Vi {tv}")

    def test_twelve_palaces_order(self):
        """Thứ tự 12 cung đi nghịch từ Mệnh: Huynh Đệ liền trước Mệnh (chi−1),
        Phụ Mẫu liền sau Mệnh (chi+1); đủ 12 tên, mỗi chi đúng một cung."""
        c = chart(datetime(1988, 9, 27, 0, 30), **HANOI)  # Mệnh Dậu
        names = {p["chi"]: p["ten_cung"] for p in c["palaces"]}
        self.assertEqual(names["Dậu"], "Mệnh")
        self.assertEqual(names["Thân"], "Huynh Đệ")
        self.assertEqual(names["Tuất"], "Phụ Mẫu")
        self.assertEqual(len(set(names.values())), 12)

    def test_tam_phuong_tu_chinh_menh(self):
        """Tam phương tứ chính Mệnh Dậu (1988 giờ Tý): tam hợp Tỵ (Tài Bạch),
        Sửu (Quan Lộc); xung chiếu Mão (Thiên Di)."""
        c = chart(datetime(1988, 9, 27, 0, 30), **HANOI)
        tp = tam_phuong_tu_chinh(c, "Mệnh")
        chis = sorted(x["chi"] for x in tp["cac_cung"])
        self.assertEqual(chis, sorted(["Dậu", "Tỵ", "Sửu", "Mão"]))
        self.assertIn("Thái Dương", tp["chinh_tinh"])  # ở Thiên Di Mão

    def test_school_vn_vs_co_sihua(self):
        """Khác phái đã biết: Nhâm Hóa Khoa Tả Phù (VN) / Thiên Phủ (CO);
        Tân Hóa Quyền Thái Dương (VN) / Thiên Lương (CO)."""
        nham_vn = chart(datetime(1992, 6, 1, 12, 0), school="VN", **HANOI)
        nham_co = chart(datetime(1992, 6, 1, 12, 0), school="CO", **HANOI)
        self.assertEqual(nham_vn["tu_hoa_nam_sinh"]["Hóa Khoa"], "Tả Phù")
        self.assertEqual(nham_co["tu_hoa_nam_sinh"]["Hóa Khoa"], "Thiên Phủ")
        tan_vn = chart(datetime(1991, 6, 1, 12, 0), school="VN", **HANOI)
        tan_co = chart(datetime(1991, 6, 1, 12, 0), school="CO", **HANOI)
        self.assertEqual(tan_vn["tu_hoa_nam_sinh"]["Hóa Quyền"], "Thái Dương")
        self.assertEqual(tan_co["tu_hoa_nam_sinh"]["Hóa Quyền"], "Thiên Lương")

    def test_extract_features_flat(self):
        """extract_tuvi_features trả dict phẳng khớp lá số: cờ Mệnh vô chính diệu,
        chính tinh tại Mệnh, Tứ Hóa theo cung, phụ tinh tại Mệnh."""
        c = chart(datetime(1988, 9, 27, 0, 30), **HANOI)
        f = extract_tuvi_features(c)
        self.assertEqual(f["menh_chi"], "Dậu")
        self.assertEqual(f["menh_vo_chinh_dieu"], 1)
        self.assertEqual(f["cuc_ten"], "Mộc Tam Cục")
        self.assertEqual(f["tu_hoa_hoa_loc_sao"], "Tham Lang")
        self.assertEqual(f["tu_hoa_hoa_loc_cung"], "Điền Trạch")
        self.assertEqual(f["menh_co_tu_vi"], 0)

    def test_menh_vo_chinh_dieu_borrows_doicung(self):
        """Mệnh vô chính diệu (Dậu) mượn chính tinh cung Thiên Di (Mão):
        Thái Dương + Thiên Lương (thientue 1988 giờ Tý)."""
        c = chart(datetime(1988, 9, 27, 0, 30), **HANOI)
        self.assertTrue(c["cach_cuc"]["Menh_Vo_Chinh_Dieu"])
        self.assertEqual(set(c["cach_cuc"]["Menh_Vo_Chinh_Dieu_muon_cung_xung_chieu"]),
                         {"Thái Dương", "Thiên Lương"})

    def test_day_pillar_anchor(self):
        """Mốc can ngày: 16/08/2000 = Bính Ngọ (khớp trụ ngày của iztro ví dụ)."""
        c = chart(datetime(2000, 8, 16, 12, 0), **HANOI)
        self.assertEqual(c["can_chi"]["ngay"]["gan_chi"], "Bính Ngọ")

    def test_brightness_present_for_major_at_menh(self):
        """Độ sáng: Tử Vi tại Ngọ (1988... ca iztro) = Miếu theo bảng
        tuvivan.../lasochuan (Tử Vi: Tý B Sửu Đ Dần M Mão B Thìn V Tỵ M Ngọ M...)."""
        c = compute_tuvi_chart(datetime(2000, 8, 16, 4, 0), "Asia/Bangkok",
                               21.03, 105.85, "nu", hour_mode="clock")
        m = [x for x in menh_palace(c)["chinh_tinh"] if x["ten"] == "Tử Vi"][0]
        self.assertEqual(m["do_sang"], "Miếu")


if __name__ == "__main__":
    unittest.main(verbosity=2)

# --- J0168 bổ sung: Tứ Hóa gắn đúng cung chứa sao, đối cung Mệnh là Thiên Di ---
import unittest as _u
from tuvi_v2_fixed import compute_tuvi_chart as _chart
from datetime import datetime as _dt
class TestJ0168(_u.TestCase):
    def test_tu_hoa_attached_to_star_palace(self):
        c=_chart(_dt(1990,5,15,10,0),'Asia/Ho_Chi_Minh',10.8,106.6,'nam')
        for p in c['palaces']:
            for h in p.get('tu_hoa',[]):
                self.assertTrue(p['chinh_tinh'] or p['phu_tinh'])
    def test_thien_di_opposite_menh(self):
        c=_chart(_dt(1990,5,15,10,0),'Asia/Ho_Chi_Minh',10.8,106.6,'nam')
        idx={p['ten_cung']:i for i,p in enumerate(c['palaces'])}
        self.assertEqual((idx['Thiên Di']-idx['Mệnh'])%12,6)
