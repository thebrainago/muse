"""Unit test cho humandesign_v2 (J0157). Chạy: python3 -m unittest test_humandesign_v2 -v

Giá trị kỳ vọng của 7 lá số tham chiếu lấy từ lá số HD công khai
(live-your-humandesign.com + theHumanDesignSystem.com/Jovian cho Ra),
ghi nguồn trong reference_charts.csv. Giờ sinh UTC: Astro-Databank/Wikipedia.
"""
import unittest
from datetime import datetime, timezone

from humandesign_v2 import compute_hd_chart, extract_hd_features, gate_line

UTC = timezone.utc

# (tên, dt_utc, Type, Authority, Profile, P.Sun gate.line, P.Earth gate, D.Sun gate.line, D.Earth gate)
REFERENCE = [
    ("Einstein", datetime(1879, 3, 14, 10, 50, tzinfo=UTC),
     "Generator", "Emotional", "1/4", (36, 1), 6, (11, 4), 12),
    ("MarieCurie", datetime(1867, 11, 7, 10, 35, tzinfo=UTC),
     "Manifesting Generator", "Emotional", "2/4", (1, 2), 2, (7, 4), 13),
    ("MarilynMonroe", datetime(1926, 6, 1, 17, 30, tzinfo=UTC),
     "Projector", "Emotional", "6/2", (16, 6), 9, (63, 2), 64),
    ("SalvadorDali", datetime(1904, 5, 11, 8, 45, tzinfo=UTC),
     "Projector", "Emotional", "2/4", (23, 2), 43, (49, 4), 4),
    ("ErnestHemingway", datetime(1899, 7, 21, 14, 0, tzinfo=UTC),
     "Manifesting Generator", "Emotional", "3/5", (56, 3), 60, (3, 5), 50),
    ("FridaKahlo", datetime(1907, 7, 6, 15, 7, tzinfo=UTC),
     "Manifestor", "Emotional", "5/1", (39, 5), 38, (51, 1), 57),
    ("RaUruHu", datetime(1948, 4, 9, 5, 5, tzinfo=UTC),
     "Manifestor", "Splenic", "5/1", (51, 5), 57, (61, 1), 62),
]


class TestReferenceCharts(unittest.TestCase):
    def _check(self, row):
        name, dt, typ, auth, prof, ps, pe, ds, de = row
        c = compute_hd_chart(dt)
        self.assertEqual(c["type"], typ, name)
        self.assertEqual(c["authority"], auth, name)
        self.assertEqual(c["profile"], prof, name)
        self.assertEqual((c["personality"]["Sun"]["gate"], c["personality"]["Sun"]["line"]), ps, name)
        self.assertEqual(c["personality"]["Earth"]["gate"], pe, name)
        self.assertEqual((c["design"]["Sun"]["gate"], c["design"]["Sun"]["line"]), ds, name)
        self.assertEqual(c["design"]["Earth"]["gate"], de, name)
        return c

    def test_einstein(self):
        self._check(REFERENCE[0])

    def test_marie_curie(self):
        self._check(REFERENCE[1])

    def test_marilyn_monroe(self):
        self._check(REFERENCE[2])

    def test_salvador_dali(self):
        self._check(REFERENCE[3])

    def test_hemingway(self):
        self._check(REFERENCE[4])

    def test_frida_kahlo(self):
        self._check(REFERENCE[5])

    def test_ra_uru_hu(self):
        self._check(REFERENCE[6])


class TestDesignSolver(unittest.TestCase):
    def test_design_error_under_1_arcsec(self):
        for row in REFERENCE:
            c = compute_hd_chart(row[1])
            self.assertLess(abs(c["design_error_arcsec"]), 1.0, row[0])

    def test_design_days_approx_86_to_93_not_fixed_88(self):
        for row in REFERENCE:
            c = compute_hd_chart(row[1])
            days = c["jd_birth"] - c["jd_design"]
            self.assertTrue(85.0 <= days <= 93.0, f"{row[0]}: {days:.2f} ngày")
        einstein = compute_hd_chart(REFERENCE[0][1])
        self.assertNotEqual(round(einstein["jd_birth"] - einstein["jd_design"], 1), 88.0)

    def test_design_arc_parameter_ablation(self):
        # design_arc_deg khác 88 phải cho JD Design khác (phục vụ ablation J0158)
        dt = REFERENCE[0][1]
        c88 = compute_hd_chart(dt, design_arc_deg=88.0)
        c80 = compute_hd_chart(dt, design_arc_deg=80.0)
        self.assertNotAlmostEqual(c88["jd_design"], c80["jd_design"], places=3)
        self.assertLess(abs(c80["design_error_arcsec"]), 1.0)


class TestMandala(unittest.TestCase):
    def test_gate41_boundary(self):
        self.assertEqual(gate_line(302.0), (41, 1))

    def test_gate41_last_line(self):
        self.assertEqual(gate_line(302.0 + 5.6249), (41, 6))

    def test_gate19_after_41(self):
        self.assertEqual(gate_line(302.0 + 5.625), (19, 1))

    def test_line_boundary(self):
        self.assertEqual(gate_line(302.0 + 0.9375), (41, 2))

    def test_gate60_wraps_to_302(self):
        self.assertEqual(gate_line(302.0 - 0.001), (60, 6))

    def test_gate_order_length_and_uniqueness(self):
        from humandesign_v2 import GATE_ORDER
        self.assertEqual(len(GATE_ORDER), 64)
        self.assertEqual(sorted(GATE_ORDER), list(range(1, 65)))
        self.assertEqual(GATE_ORDER[:4], [41, 19, 13, 49])


class TestInvariants(unittest.TestCase):
    def test_earth_opposite_sun(self):
        for row in REFERENCE:
            c = compute_hd_chart(row[1])
            for side in ("personality", "design"):
                s = c[side]["Sun"]["lon_deg"]
                e = c[side]["Earth"]["lon_deg"]
                self.assertAlmostEqual((s + 180.0) % 360.0, e, places=9)

    def test_south_node_opposite_north(self):
        c = compute_hd_chart(REFERENCE[0][1])
        for side in ("personality", "design"):
            n = c[side]["NorthNode"]["lon_deg"]
            s = c[side]["SouthNode"]["lon_deg"]
            self.assertAlmostEqual((n + 180.0) % 360.0, s, places=9)

    def test_reflector_lunar_none(self):
        c = compute_hd_chart(datetime(1990, 1, 3, 12, 0, tzinfo=UTC))
        self.assertEqual(c["type"], "Reflector")
        self.assertEqual(c["authority"], "Lunar")
        self.assertEqual(c["definition"], "None")
        self.assertEqual(c["defined_centers"], [])

    def test_mean_node_option(self):
        dt = REFERENCE[0][1]
        c_true = compute_hd_chart(dt, node="true")
        c_mean = compute_hd_chart(dt, node="mean")
        self.assertNotAlmostEqual(
            c_true["personality"]["NorthNode"]["lon_deg"],
            c_mean["personality"]["NorthNode"]["lon_deg"], places=6)


class TestFeatures(unittest.TestCase):
    def test_feature_shape(self):
        c = compute_hd_chart(REFERENCE[0][1])
        f = extract_hd_features(c)
        self.assertEqual(f["type"], "Generator")
        self.assertEqual(f["personality_sun_gate"], 36)
        self.assertEqual(f["design_sun_gate"], 11)
        centers = [k for k in f if k.startswith("center_")]
        channels = [k for k in f if k.startswith("channel_")]
        gates = [k for k in f if k.startswith("gate_") and k[5:].isdigit()]
        self.assertEqual(len(centers), 9)
        self.assertEqual(len(channels), 36)
        self.assertEqual(len(gates), 64)
        # 13 thiên thể P + 13 D = 26 lần kích hoạt; cổng trùng nhau (vd Trái Đất
        # trùng cổng của một hành tinh khác) đếm 1 lần trong cờ 0/1.
        self.assertEqual(sum(f[k] for k in gates), len(c["activated_gates"]))
        self.assertLessEqual(sum(f[k] for k in gates), 26)
        for k in centers + channels:
            self.assertIn(f[k], (0, 1))


if __name__ == "__main__":
    unittest.main()
