"""Kiểm thử hd_v2_fixed (J0170).

Chạy: python3 -m unittest test_hd_v2_fixed -v  (cần pyswisseph)
- 7 lá số tham chiếu thật lấy nguyên từ J0157/reference_charts.csv.
- Các ca Authority Sacral/Self-Projected/Mental/Ego là CA TỔNG HỢP kiểm
  logic classify_centers() trên tập trung tâm tự dựng — KHÔNG phải lá số
  tham chiếu thật, không dùng để khẳng định khớp lá số công bố.
"""
import unittest
from datetime import datetime, timedelta, timezone

from hd_v2_fixed import (CENTERS, CHANNELS, GATE_ORDER, classify_centers,
                         compute_hd_chart, extract_hd_features, gate_line,
                         profile_angle)

# (tên, UTC, Type, Authority, Profile, P.Sun gate/line, P.Earth, D.Sun gate/line, D.Earth)
# Nguyên văn kỳ vọng J0157/reference_charts.csv.
REFERENCES = [
    ("Albert Einstein", "1879-03-14 10:50", "Generator", "Emotional", "1/4", 36, 1, 6, 11, 4, 12),
    ("Marie Curie", "1867-11-07 10:35", "Manifesting Generator", "Emotional", "2/4", 1, 2, 2, 7, 4, 13),
    ("Marilyn Monroe", "1926-06-01 17:30", "Projector", "Emotional", "6/2", 16, 6, 9, 63, 2, 64),
    ("Salvador Dali", "1904-05-11 08:45", "Projector", "Emotional", "2/4", 23, 2, 43, 49, 4, 4),
    ("Ernest Hemingway", "1899-07-21 14:00", "Manifesting Generator", "Emotional", "3/5", 56, 3, 60, 3, 5, 50),
    ("Frida Kahlo", "1907-07-06 15:07", "Manifestor", "Emotional", "5/1", 39, 5, 38, 51, 1, 57),
    ("Ra Uru Hu", "1948-04-09 05:05", "Manifestor", "Splenic", "5/1", 51, 5, 57, 61, 1, 62),
]

# Bảng cổng -> trung tâm chuẩn, viết độc lập để đối chiếu CHANNELS.
GATE_CENTER = {}
for _c, _gs in {
    "Head": [61, 63, 64], "Ajna": [47, 24, 4, 17, 43, 11],
    "Throat": [62, 23, 56, 35, 12, 45, 33, 8, 31, 20, 16],
    "G": [1, 2, 7, 10, 13, 15, 25, 46], "Heart": [21, 26, 40, 51],
    "Spleen": [48, 57, 44, 50, 32, 28, 18],
    "Sacral": [5, 14, 29, 59, 9, 3, 42, 27, 34],
    "SolarPlexus": [36, 22, 37, 6, 49, 55, 30],
    "Root": [53, 60, 52, 19, 39, 41, 58, 54, 38],
}.items():
    for _g in _gs:
        GATE_CENTER[_g] = _c


class TestReferenceCharts(unittest.TestCase):
    def test_seven_reference_charts(self):
        for (name, utc, typ, auth, prof, psg, psl, peg, dsg, dsl, deg) in REFERENCES:
            with self.subTest(name=name):
                dt = datetime.strptime(utc, "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
                ch = compute_hd_chart(dt)
                self.assertEqual(ch["type"], typ)
                self.assertEqual(ch["authority"], auth)
                self.assertEqual(ch["profile"], prof)
                self.assertEqual((ch["personality"]["Sun"]["gate"],
                                  ch["personality"]["Sun"]["line"]), (psg, psl))
                self.assertEqual(ch["personality"]["Earth"]["gate"], peg)
                self.assertEqual((ch["design"]["Sun"]["gate"],
                                  ch["design"]["Sun"]["line"]), (dsg, dsl))
                self.assertEqual(ch["design"]["Earth"]["gate"], deg)
                self.assertLess(abs(ch["design_error_arcsec"]), 1.0)


class TestProfileAngle(unittest.TestCase):
    def test_all_twelve_profiles(self):
        expected = {
            "1/3": "Right Angle", "1/4": "Right Angle", "2/4": "Right Angle",
            "2/5": "Right Angle", "3/5": "Right Angle", "3/6": "Right Angle",
            "4/1": "Juxtaposition",
            "4/6": "Left Angle", "5/1": "Left Angle", "5/2": "Left Angle",
            "6/2": "Left Angle", "6/3": "Left Angle",
        }
        for prof, angle in expected.items():
            with self.subTest(profile=prof):
                self.assertEqual(profile_angle(prof), angle)


class TestSyntheticAuthority(unittest.TestCase):
    """CA TỔNG HỢP kiểm logic — tập trung tâm tự dựng, không phải lá số thật."""

    def check(self, defined, components, typ, auth):
        self.assertEqual(classify_centers(set(defined), components), (typ, auth))

    def test_emotional_beats_all(self):
        self.check(["SolarPlexus", "Sacral", "Throat"],
                   [["Sacral", "SolarPlexus", "Throat"]],
                   "Manifesting Generator", "Emotional")

    def test_sacral_authority_generator(self):
        # Sacral + G, không nối Throat -> Generator, Sacral authority.
        self.check(["Sacral", "G"], [["G", "Sacral"]], "Generator", "Sacral")

    def test_sacral_authority_mg(self):
        self.check(["Sacral", "G", "Throat"], [["G", "Sacral", "Throat"]],
                   "Manifesting Generator", "Sacral")

    def test_splenic(self):
        self.check(["Spleen", "Root"], [["Root", "Spleen"]],
                   "Projector", "Splenic")

    def test_ego_manifested(self):
        self.check(["Heart", "Throat"], [["Heart", "Throat"]],
                   "Manifestor", "Ego (Manifested)")

    def test_ego_projected(self):
        self.check(["Heart", "G"], [["G", "Heart"]],
                   "Projector", "Ego (Projected)")

    def test_self_projected(self):
        self.check(["G", "Throat"], [["G", "Throat"]],
                   "Projector", "Self-Projected")

    def test_mental_environmental(self):
        self.check(["Head", "Ajna", "Throat"], [["Ajna", "Head", "Throat"]],
                   "Projector", "Mental/Environmental")

    def test_lunar_reflector(self):
        self.check([], [], "Reflector", "Lunar")

    def test_manifestor_root_to_throat_via_spleen(self):
        # Motor Root nối Throat qua Spleen (thành phần liên thông) -> Manifestor,
        # Authority Splenic (Spleen trên Ego/Self-Projected).
        self.check(["Root", "Spleen", "Throat"], [["Root", "Spleen", "Throat"]],
                   "Manifestor", "Splenic")


class TestMandalaAndChannels(unittest.TestCase):
    def test_gate_order_is_permutation_1_64(self):
        self.assertEqual(sorted(GATE_ORDER), list(range(1, 65)))

    def test_mandala_boundaries(self):
        self.assertEqual(gate_line(302.0), (41, 1))
        self.assertEqual(gate_line(302.0 + 5.625), (19, 1))
        self.assertEqual(gate_line(302.0 + 0.9375), (41, 2))
        self.assertEqual(gate_line(301.9999), (60, 6))
        self.assertEqual(gate_line(302.0 + 360.0), (41, 1))

    def test_36_channels_gate_center_consistent(self):
        self.assertEqual(len(CHANNELS), 36)
        self.assertEqual(len(GATE_CENTER), 64)
        seen = set()
        for ga, gb, ca, cb in CHANNELS:
            self.assertEqual(GATE_CENTER[ga], ca, f"cổng {ga}")
            self.assertEqual(GATE_CENTER[gb], cb, f"cổng {gb}")
            self.assertNotEqual(ca, cb)
            seen.add(tuple(sorted((ga, gb))))
        self.assertEqual(len(seen), 36)

    def test_nine_centers(self):
        self.assertEqual(len(CENTERS), 9)


class TestAstronomyAndTimezone(unittest.TestCase):
    def test_design_arc_45_135(self):
        dt = datetime(1990, 6, 15, 12, 0, tzinfo=timezone.utc)
        for arc in (45.0, 88.0, 135.0):
            ch = compute_hd_chart(dt, design_arc_deg=arc)
            self.assertLess(abs(ch["design_error_arcsec"]), 1.0)
            days = ch["jd_birth"] - ch["jd_design"]
            self.assertTrue(arc / 1.02 < days < arc / 0.95, (arc, days))

    def test_aware_datetime_converted_to_utc(self):
        # 19:45 giờ New York mùa đông (UTC-5) = 00:45 UTC hôm sau; engine phải
        # cho cùng lá số như khi đưa thẳng UTC tương đương (kiểm DST/offset:
        # offset do người gọi cung cấp qua tzinfo, engine không tự suy DST).
        from zoneinfo import ZoneInfo
        local = datetime(1961, 12, 19, 19, 45, tzinfo=ZoneInfo("America/New_York"))
        utc = datetime(1961, 12, 20, 0, 45, tzinfo=timezone.utc)
        a, b = compute_hd_chart(local), compute_hd_chart(utc)
        self.assertEqual(a["birth_utc"], b["birth_utc"])
        self.assertEqual(extract_hd_features(a), extract_hd_features(b))

    def test_dst_offset_applied_by_tzinfo(self):
        from zoneinfo import ZoneInfo
        # Cùng giờ đồng hồ 12:00, tháng 1 (EST, UTC-5) vs tháng 7 (EDT, UTC-4).
        jan = datetime(2000, 1, 15, 12, 0, tzinfo=ZoneInfo("America/New_York"))
        jul = datetime(2000, 7, 15, 12, 0, tzinfo=ZoneInfo("America/New_York"))
        self.assertEqual(jan.utcoffset(), timedelta(hours=-5))
        self.assertEqual(jul.utcoffset(), timedelta(hours=-4))
        self.assertEqual(compute_hd_chart(jan)["birth_utc"], "2000-01-15T17:00:00+00:00")
        self.assertEqual(compute_hd_chart(jul)["birth_utc"], "2000-07-15T16:00:00+00:00")

    def test_naive_datetime_treated_as_utc(self):
        a = compute_hd_chart(datetime(2000, 1, 1, 12, 0))
        b = compute_hd_chart(datetime(2000, 1, 1, 12, 0, tzinfo=timezone.utc))
        self.assertEqual(extract_hd_features(a), extract_hd_features(b))

    def test_reflector_synthetic_datetime(self):
        # Ca quét của J0157 (không phải lá số tham chiếu công bố).
        ch = compute_hd_chart(datetime(1990, 1, 3, 12, 0, tzinfo=timezone.utc))
        self.assertEqual(ch["type"], "Reflector")
        self.assertEqual(ch["authority"], "Lunar")
        self.assertEqual(ch["definition"], "None")

    def test_features_shape(self):
        ch = compute_hd_chart(datetime(1985, 3, 3, 3, 3, tzinfo=timezone.utc))
        f = extract_hd_features(ch)
        self.assertEqual(sum(1 for k in f if k.startswith("center_")), 9)
        self.assertEqual(sum(1 for k in f if k.startswith("channel_")), 36)
        self.assertEqual(sum(1 for k in f if k.startswith("gate_")), 64)
        for k, v in f.items():
            if k.startswith(("center_", "channel_", "gate_")):
                self.assertIn(v, (0, 1))


if __name__ == "__main__":
    unittest.main()
