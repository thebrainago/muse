import sys, unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from code.bazi import day_pillar, four_pillars, lichun_utc, sun_longitude

class TestBazi(unittest.TestCase):
    def test_day_anchors(self):
        self.assertEqual(day_pillar(date(2000,1,1)).name, "Mậu Ngọ")
        self.assertEqual(day_pillar(date(1949,10,1)).name, "Giáp Tý")
        self.assertEqual(day_pillar(date(2024,1,1)).name, "Giáp Tý")
    def test_lichun_2024(self):
        # Lập Xuân 2024 công bố ~2024-02-04 16:27 giờ Bắc Kinh (UTC+8);
        # thuật toán Meeus rút gọn, dung sai 1 giờ.
        t = lichun_utc(2024) + timedelta(hours=8)
        expected = datetime(2024,2,4,16,27)
        self.assertLess(abs((t.replace(tzinfo=None)-expected).total_seconds()), 3600)
        self.assertAlmostEqual(sun_longitude(lichun_utc(2024)), 315.0, delta=0.05)
    def test_year_changes_at_lichun(self):
        before = four_pillars(datetime(2024,2,3,12,0), 8)
        after = four_pillars(datetime(2024,2,5,12,0), 8)
        self.assertEqual(before.year.name, "Quý Mão")
        self.assertEqual(after.year.name, "Giáp Thìn")
        self.assertEqual(after.month.name, "Bính Dần")
    def test_known_chart_2024_tet_noon(self):
        fp = four_pillars(datetime(2024,2,10,12,0), 7)
        self.assertEqual(str(fp), "Giáp Thìn | Bính Dần | Giáp Thìn | Canh Ngọ")
    def test_day_rollover_23h(self):
        fp = four_pillars(datetime(2024,1,1,23,30), 7)
        self.assertEqual(fp.day.name, "Ất Sửu")   # ngày hôm sau
        self.assertEqual(fp.hour.branch, 0)        # giờ Tý
    def test_month_branch_midyear(self):
        fp = four_pillars(datetime(2024,6,15,12,0), 7)
        self.assertEqual(fp.month.branch, 6)       # Ngọ (Tiết Mang Chủng ~5/6)
if __name__ == "__main__":
    unittest.main()
