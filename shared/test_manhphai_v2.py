# -*- coding: utf-8 -*-
"""Unit test cho manhphai_v2 (J0151, muse05). Chạy: python3 -m unittest test_manhphai_v2
hoặc pytest. Chỉ dùng thư viện chuẩn.

Đáp án tứ trụ của 15 ca người thật: đối chiếu độc lập bằng lịch vạn niên sxtwl
(chạy trên Chân Thái Dương Thời) lúc làm J0151 — xem CA_KIEM_THU.csv trong
runs/muse05/J0151/. Dữ kiện sinh (ngày/giờ/nơi) từ runs/muse02/J0142/KHUNG_MAU.csv
(Astro-Databank AA). Kỳ vọng Tác Công là tính tay theo DANG_KY_TRUOC/DANG_KY_BO_SUNG.
"""
import os
import sys
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import manhphai_v2 as mp

STEMS = "甲乙丙丁戊己庚辛壬癸"
BR = "子丑寅卯辰巳午未申酉戌亥"


class TestEoT(unittest.TestCase):
    def test_benchmarks(self):
        # Mốc đã biết (NOAA): 11/2≈-14,2; 15/5≈+3,7; 26/7≈-6,5; 3/11≈+16,4 phút
        for (m, d, ref) in [(2, 11, -14.2), (5, 15, 3.7), (7, 26, -6.5), (11, 3, 16.4)]:
            v = mp.equation_of_time_minutes(datetime(2023, m, d))
            self.assertLessEqual(abs(v - ref), 0.5, f"EoT {m}/{d}: {v:.2f} vs {ref}")


class TestTrueSolar(unittest.TestCase):
    def test_longitude_east(self):
        # Bắc Kinh 116,4E, múi chuẩn +8 (kinh tuyến 120E): 4*(116.4-120) = -14,4 phút
        self.assertAlmostEqual(mp.longitude_correction_minutes(116.4, 8.0), -14.4, places=6)

    def test_longitude_west(self):
        # New York -74 độ, múi chuẩn -5 (kinh tuyến -75): 4*(-74+75) = +4,0 phút
        self.assertAlmostEqual(mp.longitude_correction_minutes(-74.0, -5.0), 4.0, places=6)

    def test_dst_uses_standard_offset(self):
        # Tháng 7 ở New York đang DST (-4) nhưng kinh độ chuẩn phải dùng -5
        dt = datetime(2024, 7, 1, 12, 0, tzinfo=ZoneInfo("America/New_York"))
        _, info = mp.true_solar_time(dt, -74.0)
        self.assertEqual(info["mui_gio_chuan_h"], -5.0)
        self.assertAlmostEqual(info["hieu_chinh_kinh_do_phut"], 4.0, places=6)


# (mã, ngày giờ địa phương, tz, kinh độ, tứ trụ đáp án sxtwl-trên-TST, nguồn Astro-Databank)
CASES_15 = [
    ("UV001", "1886-10-04 03:00", "Europe/Amsterdam", 5.12, "丙戌 丁酉 丁酉 壬寅", "https://www.astro.com/astro-databank/Aalderen,_Herman_Jan_van"),
    ("UV002", "1870-09-19 21:00", "Europe/Amsterdam", 4.90, "庚午 乙酉 戊午 癸亥", "https://www.astro.com/astro-databank/Aalders,_Willem_Jan"),
    ("UV003", "1874-10-03 23:00", "Europe/Berlin", 8.27, "甲戌 癸酉 癸巳 癸亥", "https://www.astro.com/astro-databank/Adlon,_Louis"),
    ("UV004", "1909-11-27 07:00", "America/New_York", -83.92, "己酉 乙亥 辛卯 辛卯", "https://www.astro.com/astro-databank/Agee,_James"),
    ("UV005", "1892-01-02 22:00", "Europe/Rome", 10.99, "辛卯 庚子 癸巳 癸亥", "https://www.astro.com/astro-databank/Agnelli,_Edoardo"),
    ("UV006", "1866-08-13 20:00", "Europe/Rome", 7.25, "丙寅 丙申 庚申 丙戌", "https://www.astro.com/astro-databank/Agnelli,_Giovanni"),
    ("UV007", "1895-09-10 01:00", "Europe/Rome", 12.39, "乙未 乙酉 庚申 丙子", "https://www.astro.com/astro-databank/Agostini,_Augusto"),
    ("UV008", "1858-11-05 01:00", "Europe/Paris", 5.37, "戊午 壬戌 壬寅 辛丑", "https://www.astro.com/astro-databank/Alby,_Henri"),
    ("UV010", "1870-12-29 04:30", "Europe/Berlin", 8.68, "庚午 戊子 己亥 丙寅", "https://www.astro.com/astro-databank/Amrhein,_Albert"),
    ("UV011", "1922-12-21 20:30", "Europe/Oslo", 10.75, "壬戌 壬子 癸亥 壬戌", "https://www.astro.com/astro-databank/Andersen,_Hans_Konrad"),
    ("UV012", "1924-05-30 02:00", "Europe/Oslo", 10.75, "甲子 己巳 己酉 乙丑", "https://www.astro.com/astro-databank/Andersen,_K%C3%A5re_Lorang"),
    ("UV013", "1881-02-01 02:00", "Europe/Brussels", 4.33, "庚辰 己丑 丙寅 己丑", "https://www.astro.com/astro-databank/Andrieu,_Emile"),
    ("UV014", "1908-08-30 05:00", "Europe/Paris", 2.35, "戊申 庚申 丁巳 癸卯", "https://www.astro.com/astro-databank/Archambaud,_Maurice"),
    ("UV015", "1893-10-11 07:00", "Europe/Paris", 1.10, "癸巳 壬戌 辛巳 壬辰", "https://www.astro.com/astro-databank/Argentin,_Christian"),
    ("UV016", "1893-11-09 03:45", "Europe/Paris", 2.35, "癸巳 癸亥 庚戌 戊寅", "https://www.astro.com/astro-databank/Argus,_Alfred"),
]


class TestPillars15(unittest.TestCase):
    def test_15_cases(self):
        for code, ds, tzname, lon, expected, _url in CASES_15:
            with self.subTest(case=code):
                dt = datetime.strptime(ds, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo(tzname))
                r = mp.pillars_from_datetime(dt, lon)
                got = " ".join(t["ten"] for t in r["tru"])
                self.assertEqual(got, expected)
                self.assertFalse(r["near_jie"], f"{code} nằm sát giao tiết")


class TestEdges(unittest.TestCase):
    def test_lap_xuan_2024(self):
        # Lập Xuân 2024: 2024-02-04 16:27 giờ Bắc Kinh (08:27 UTC); TST tại 116,4E chậm ~28 phút
        tz = ZoneInfo("Asia/Shanghai")
        before = mp.pillars_from_datetime(datetime(2024, 2, 4, 15, 30, tzinfo=tz), 116.4)
        after = mp.pillars_from_datetime(datetime(2024, 2, 4, 17, 30, tzinfo=tz), 116.4)
        self.assertEqual(before["tru"][0]["ten"], "癸卯")   # năm Quý Mão
        self.assertEqual(after["tru"][0]["ten"], "甲辰")    # năm Giáp Thìn

    def test_late_ty_advances_day(self):
        # Thượng Hải 120E (đúng kinh tuyến chuẩn +8): 23:30 giờ đồng hồ -> TST ~23:27,
        # muộn Tý đổi ngày: trụ ngày phải bằng trụ ngày của 00:30 hôm sau.
        tz = ZoneInfo("Asia/Shanghai")
        late = mp.pillars_from_datetime(datetime(2024, 1, 1, 23, 30, tzinfo=tz), 120.0)
        early = mp.pillars_from_datetime(datetime(2024, 1, 2, 0, 30, tzinfo=tz), 120.0)
        self.assertTrue(late["muon_ty_doi_ngay"])
        self.assertEqual(late["tru"][2]["ten"], early["tru"][2]["ten"])
        self.assertEqual(late["tru"][3]["ten"], early["tru"][3]["ten"])
        self.assertEqual(late["tru"][3]["chi"], 0)  # chi Tý


class TestLabelsTheDung(unittest.TestCase):
    def test_chu_tan(self):
        lab = mp.label_pillars([0, 1, 2, 3], [0, 1, 2, 3])
        self.assertEqual([c["ben"] for c in lab["can"]], ["tan", "tan", "chu", "chu"])
        self.assertEqual([c["ben"] for c in lab["chi"]], ["tan", "tan", "chu", "chu"])
        self.assertEqual(lab["tang_can"][2]["ben"], "chu")

    def test_the_dung(self):
        # Nhật Giáp (vị trí 2): 甲 ở Niên và Nhật là Tỷ (Thể); 丙 Thực, 庚 Thất Sát là Dụng
        td = mp.the_dung([0, 2, 0, 6], [0, 0, 0, 0])
        self.assertEqual(td["the_can"], [0, 2])
        self.assertEqual(td["dung_can"], [1, 3])
        self.assertEqual(td["the_chi"], [0, 1, 2, 3])  # chi Tý = thủy = Ấn của Giáp


class TestTacCong(unittest.TestCase):
    def test_che_cong_chu(self):
        # Thời Canh khắc Nhật Giáp, bên chế ở Chủ
        a = mp.analyze([0, 0, 0, 6], [0, 0, 0, 8])
        hit = [c for c in a["che_cong"] if c["loai"] == "che_can_khac_can"
               and c["chu_the"] == 3 and c["doi_tuong"] == 2]
        self.assertTrue(hit and hit[0]["tinh_la_cong_chu"])

    def test_hop_cong(self):
        # Nhật Giáp hợp Thời Kỷ; chi Dần (Nhật) lục hợp Hợi (Thời)
        a = mp.analyze([0, 0, 0, 5], [0, 0, 2, 11])
        kinds = {(h["loai"], h["chu_the"], h["doi_tuong"]) for h in a["hop_cong"]}
        self.assertIn(("hop_can", 2, 3), kinds)
        self.assertIn(("hop_chi_luc", 2, 3), kinds)

    def test_hoa_cong_chain(self):
        # Nhật Giáp: Thực (Hỏa, Thời 丙) sinh Thổ (chi Dần ở Nguyệt) sinh Quan (Kim, Niên 庚)
        a = mp.analyze([6, 1, 0, 2], [0, 2, 0, 0])
        hit = [h for h in a["hoa_cong"] if h["loai"] == "hoa_thuc_sinh_tai_sinh_quan"]
        self.assertTrue(hit and hit[0]["tinh_la_cong_chu"])

    def test_khai_kho(self):
        # Thìn (Niên) bị Tuất (Nguyệt) xung mở khố; nhật Giáp -> khố chính Mậu là Thiên Tài = Tài Khố
        a = mp.analyze([0, 0, 0, 0], [2, 10, 0, 0])
        kho = [k for k in a["khai_kho"] if k["chi_kho"] == 2]
        self.assertTrue(kho and kho[0]["da_mo"] and kho[0]["loai_kho"] == "Tai Kho")
        self.assertEqual(kho[0]["ben_kho"], "tan")

    def test_phan_cuc_pha_hop(self):
        # Dần-Hợi lục hợp (Nguyệt-Nhật) bị Thân (Niên) xung phá Dần
        a = mp.analyze([0, 0, 0, 0], [8, 2, 11, 0])
        hit = [p for p in a["phan_cuc"] if p["loai"] == "pha_hop"]
        self.assertTrue(hit)

    def test_tan_che_chu(self):
        # Niên Canh (Tân) khắc Nhật Giáp (Chủ, thuộc Thể)
        a = mp.analyze([6, 0, 0, 0], [0, 0, 0, 0])
        hit = [p for p in a["phan_cuc"] if p["loai"] == "tan_che_chu" and p["chu_the"] == 0 and p["doi_tuong"] == 2]
        self.assertTrue(hit)


class TestFeatures(unittest.TestCase):
    def test_fixed_keys(self):
        a = mp.analyze([6, 1, 0, 2], [0, 2, 0, 0])
        f = mp.to_features(a)
        self.assertEqual(list(f.keys()), mp.FEATURE_NAMES)
        self.assertGreaterEqual(f["n_hoa_thuc_sinh_tai_sinh_quan"], 1)
        self.assertEqual(f["n_the_can"] + f["n_dung_can"], 4)


if __name__ == "__main__":
    unittest.main(verbosity=2)
