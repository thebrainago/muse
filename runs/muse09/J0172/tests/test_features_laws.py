import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from code.bazi import FourPillars
from code.features import (Features, branch_clash, branch_combination,
    branch_hinh, branch_xuyen, stem_combination, ten_god)
from code.laws import LAW_BY_CODE, evaluate_all

def fp(y,m,d,h): return FourPillars.from_names(y,m,d,h)

class TestFeatures(unittest.TestCase):
    def test_ten_gods(self):
        # Nhật chủ Giáp (Mộc dương)
        self.assertEqual(ten_god(0,0),"Tỷ Kiên"); self.assertEqual(ten_god(0,1),"Kiếp Tài")
        self.assertEqual(ten_god(0,2),"Thực Thần"); self.assertEqual(ten_god(0,3),"Thương Quan")
        self.assertEqual(ten_god(0,4),"Thiên Tài"); self.assertEqual(ten_god(0,5),"Chính Tài")
        self.assertEqual(ten_god(0,6),"Thất Sát"); self.assertEqual(ten_god(0,7),"Chính Quan")
        self.assertEqual(ten_god(0,8),"Thiên Ấn"); self.assertEqual(ten_god(0,9),"Chính Ấn")
    def test_relations(self):
        self.assertIsNotNone(stem_combination(0,5))   # Giáp-Kỷ
        self.assertIsNone(stem_combination(0,1))
        self.assertTrue(branch_clash(0,6))            # Tý-Ngọ
        self.assertIsNotNone(branch_combination(0,1)) # Tý-Sửu lục hợp
        self.assertTrue(branch_xuyen(0,7))            # Tý-Mùi xuyên
        self.assertTrue(branch_xuyen(3,4))            # Mão-Thìn xuyên
        self.assertTrue(branch_hinh(0,3))             # Tý-Mão hình
        self.assertTrue(branch_hinh(2,5))             # Dần-Tỵ hình
        self.assertFalse(branch_xuyen(0,6))

# Tứ trụ minh họa tự tạo cho từng luật (không phải ca thật, không nhất thiết
# tương ứng một ngày giờ lịch thật — chỉ kiểm logic luật).
FIRING = {
 "MP01": (fp("Kỷ Tỵ","Bính Dần","Giáp Tý","Đinh Mão"), {}),
 "MP02": (fp("Bính Dần","Canh Thân","Giáp Tý","Đinh Mão"), {}),
 "MP03": (fp("Mậu Dần","Ất Mão","Giáp Tý","Bính Dần"), {}),
 "MP04": (fp("Bính Dần","Tân Dậu","Ất Mão","Mậu Thìn"), {}),
 "MP05": (fp("Mậu Thìn","Canh Tuất","Giáp Tý","Bính Dần"), {}),
 "MP06": (fp("Giáp Thìn","Tân Dậu","Giáp Tý","Bính Dần"), {}),
 "MP07": (fp("Mậu Dần","Bính Dần","Giáp Tý","Bính Thìn"), {}),
 "MP08": (fp("Bính Dần","Mậu Thìn","Giáp Tý","Đinh Mão"), {}),
 "MP09": (fp("Canh Thân","Bính Dần","Giáp Tý","Nhâm Thân"), {}),
 "MP10": (fp("Giáp Dần","Canh Thân","Giáp Tý","Bính Dần"), {}),
 "MP11": (fp("Ất Mão","Canh Thân","Giáp Tý","Bính Dần"), {}),
 "MP12": (fp("Mậu Mùi","Bính Dần","Giáp Tý","Đinh Mão"), {}),
 "MP13": (fp("Mậu Thìn","Bính Dần","Giáp Tý","Đinh Mão"), {}),
 "MP14": (fp("Canh Tý","Tân Dậu","Giáp Thân","Kỷ Sửu"), {}),
 "MP15": (fp("Mậu Thìn","Bính Dần","Giáp Tý","Đinh Mão"), {"event_year":2030}),
}
class TestLaws(unittest.TestCase):
    def test_each_law_fires_on_illustrative_chart(self):
        for code,(chart,ctx) in FIRING.items():
            with self.subTest(code=code):
                res = LAW_BY_CODE[code].func(Features(chart), ctx)
                self.assertTrue(res.fired, f"{code} không bắn: {res.reason}")
                self.assertTrue(res.reason)
    def test_some_laws_do_not_fire(self):
        chart = fp("Bính Dần","Đinh Mão","Giáp Tý","Bính Dần")
        out = evaluate_all(chart, {"event_year": 2031})
        self.assertFalse(out["MP05"].fired)   # không khố tài bị xung
        self.assertFalse(out["MP14"].fired)   # có căn Dần/Mão
        self.assertFalse(out["MP12"].fired)   # không xuyên chạm ngày/giờ
    def test_mp15_needs_event_year(self):
        chart,_ = FIRING["MP15"]
        self.assertFalse(LAW_BY_CODE["MP15"].func(Features(chart), {}).fired)
    def test_root_and_kho_features(self):
        f = Features(FIRING["MP14"][0]); self.assertFalse(f.is_rooted())
        f5 = Features(FIRING["MP05"][0]); self.assertIn(0, f5.kho_with_wealth())
if __name__ == "__main__":
    unittest.main()
