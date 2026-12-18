"""Unit tests J0173 — chạy: python -m unittest discover -s tests -v"""

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import confluence_engine as engine  # noqa: E402
from adapters import human_design, manh_phai, tu_vi  # noqa: E402

SCHEMA = engine.load_schema()
WEIGHTS = engine.load_weights()


def person(**over):
    base = {
        "person_id": "PX", "gioi_tinh": "nu", "ngay_sinh": "1990-05-15",
        "gio_sinh": "08:30", "mui_gio": "Asia/Saigon", "vi_do": 10.82,
        "kinh_do": 106.63, "do_tin_cay_gio_sinh": 0.9,
    }
    base.update(over)
    return base


def event(**over):
    base = {
        "event_id": "EX", "person_id": "PX", "loai_su_kien": "tai_loc",
        "thoi_gian_bat_dau": "2020-01-01", "thoi_gian_ket_thuc": "2020-12-31",
        "do_phan_giai": "nam", "chieu_huong": "tich_cuc",
        "nguon": "minh họa tự tạo cho test", "ghi_chu": None,
    }
    base.update(over)
    return base


def signal(he, du_doan, do_manh=0.6, bat_dau="2020-01-01", ket_thuc="2020-12-31", **chi_tiet):
    sig = {
        "he": he, "event_id": "EX", "du_doan": du_doan, "do_manh": do_manh,
        "cua_so_thoi_gian": {"bat_dau": bat_dau, "ket_thuc": ket_thuc},
        "luat_kich_hoat": ["TEST"], "giai_thich": "Tín hiệu test tự tạo.",
    }
    if chi_tiet:
        sig["chi_tiet"] = chi_tiet
    return sig


class TestSchema(unittest.TestCase):
    def test_person_hop_le(self):
        engine.validate_instance(person(), "Person", SCHEMA)

    def test_event_hop_le(self):
        engine.validate_instance(event(), "LifeEvent", SCHEMA)

    def test_person_thieu_gio_van_hop_le(self):
        engine.validate_instance(
            person(gio_sinh=None, vi_do=None, kinh_do=None, do_tin_cay_gio_sinh=0.0),
            "Person", SCHEMA,
        )

    def test_loai_su_kien_sai_bi_tu_choi(self):
        with self.assertRaises(ValueError):
            engine.validate_instance(event(loai_su_kien="trung_so"), "LifeEvent", SCHEMA)

    def test_thieu_truong_bi_tu_choi(self):
        bad = person()
        del bad["mui_gio"]
        with self.assertRaises(ValueError):
            engine.validate_instance(bad, "Person", SCHEMA)

    def test_do_manh_ngoai_khoang_bi_tu_choi(self):
        with self.assertRaises(ValueError):
            engine.validate_instance(signal("manh_phai", "ung_ho", 1.5), "SystemSignal", SCHEMA)

    def test_diem_hoi_tu_ngoai_khoang_bi_tu_choi(self):
        result = engine.compute_confluence(
            event(), [signal("manh_phai", "ung_ho")], WEIGHTS, person()
        )
        result["diem_hoi_tu"] = 2.0
        with self.assertRaises(ValueError):
            engine.validate_instance(result, "ConfluenceResult", SCHEMA)


class TestWeights(unittest.TestCase):
    def test_chuan_hoa_tong_bang_1(self):
        w = engine.normalize_weights(
            {"manh_phai": 0.4, "tu_vi": 0.35, "human_design": 0.25},
            ["manh_phai", "tu_vi", "human_design"],
        )
        self.assertAlmostEqual(sum(w.values()), 1.0, places=5)

    def test_chuan_hoa_bo_he_thieu_du_kien(self):
        w = engine.normalize_weights(
            {"manh_phai": 0.4, "tu_vi": 0.35, "human_design": 0.25},
            ["manh_phai", "human_design"],
        )
        self.assertNotIn("tu_vi", w)
        self.assertAlmostEqual(sum(w.values()), 1.0, places=5)
        self.assertGreater(w["manh_phai"], w["human_design"])

    def test_chuan_hoa_rong_khi_khong_he_nao_du(self):
        self.assertEqual(engine.normalize_weights({"manh_phai": 1.0}, []), {})

    def test_tin_cay_gio_sinh_thap_giam_trong_so_tu_vi(self):
        cao = engine.effective_weights(WEIGHTS, "tai_loc",
                                       ["manh_phai", "tu_vi", "human_design"],
                                       person(do_tin_cay_gio_sinh=1.0))
        thap = engine.effective_weights(WEIGHTS, "tai_loc",
                                        ["manh_phai", "tu_vi", "human_design"],
                                        person(do_tin_cay_gio_sinh=0.0))
        self.assertLess(thap["tu_vi"], cao["tu_vi"])


class TestConfluence(unittest.TestCase):
    def test_ba_he_dong_thuan_muc_cao(self):
        signals = [signal(he, "ung_ho", 0.7) for he in engine.HE_LIST]
        r = engine.compute_confluence(event(), signals, WEIGHTS, person())
        self.assertEqual(r["muc_dong_thuan"], "cao")
        self.assertGreater(r["diem_hoi_tu"], 0.7)  # raw 0,7 + thưởng 0,1
        self.assertLessEqual(r["diem_hoi_tu"], 1.0)

    def test_hai_mot_muc_trung_binh(self):
        signals = [signal("manh_phai", "ung_ho", 0.7),
                   signal("tu_vi", "ung_ho", 0.7),
                   signal("human_design", "phan_doi", 0.7)]
        r = engine.compute_confluence(event(), signals, WEIGHTS, person())
        self.assertEqual(r["muc_dong_thuan"], "trung_binh")
        self.assertGreater(r["diem_hoi_tu"], 0)
        self.assertTrue(any(c["loai"] == "huong" for c in r["mau_thuan"]))

    def test_doi_nghich_hoan_toan_mau_thuan(self):
        signals = [signal("manh_phai", "ung_ho", 0.8),
                   signal("tu_vi", "phan_doi", 0.8),
                   signal("human_design", "trung_lap", 0.0)]
        r = engine.compute_confluence(event(), signals, WEIGHTS, person())
        self.assertEqual(r["muc_dong_thuan"], "mau_thuan")
        self.assertLess(abs(r["diem_hoi_tu"]), 0.25)

    def test_mot_he_thieu_du_kien_chuan_hoa_lai(self):
        signals = [signal("manh_phai", "ung_ho", 0.8),
                   signal("tu_vi", "khong_du_du_kien", 0.0),
                   signal("human_design", "ung_ho", 0.8)]
        r = engine.compute_confluence(event(), signals, WEIGHTS, person())
        self.assertNotIn("tu_vi", r["trong_so_chuan_hoa"])
        self.assertAlmostEqual(sum(r["trong_so_chuan_hoa"].values()), 1.0, places=5)
        self.assertTrue(any(c["loai"] == "thieu_du_kien" for c in r["mau_thuan"]))

    def test_tat_ca_thieu_du_kien_diem_0(self):
        signals = [signal(he, "khong_du_du_kien", 0.0) for he in engine.HE_LIST]
        r = engine.compute_confluence(event(), signals, WEIGHTS, person())
        self.assertEqual(r["diem_hoi_tu"], 0.0)
        self.assertEqual(r["muc_dong_thuan"], "thap")
        self.assertEqual(r["trong_so_chuan_hoa"], {})

    def test_tat_ca_trung_lap_muc_thap(self):
        signals = [signal(he, "trung_lap", 0.0) for he in engine.HE_LIST]
        r = engine.compute_confluence(event(), signals, WEIGHTS, person())
        self.assertEqual(r["diem_hoi_tu"], 0.0)
        self.assertEqual(r["muc_dong_thuan"], "thap")


class TestConflicts(unittest.TestCase):
    def test_mau_thuan_thoi_diem(self):
        signals = [signal("manh_phai", "ung_ho", 0.6, "2020-01-01", "2020-06-30"),
                   signal("tu_vi", "ung_ho", 0.6, "2022-01-01", "2022-12-31"),
                   signal("human_design", "trung_lap", 0.0)]
        r = engine.compute_confluence(event(), signals, WEIGHTS, person())
        self.assertTrue(any(c["loai"] == "thoi_diem" for c in r["mau_thuan"]))

    def test_mau_thuan_trong_cung_he(self):
        signals = [signal("manh_phai", "ung_ho", 0.5,
                          mau_thuan_noi_bo=["Luật A dương, luật B âm (test)."]),
                   signal("tu_vi", "ung_ho", 0.6),
                   signal("human_design", "ung_ho", 0.6)]
        r = engine.compute_confluence(event(), signals, WEIGHTS, person())
        self.assertTrue(any(c["loai"] == "trong_cung_he" for c in r["mau_thuan"]))

    def test_phan_xu_khi_suc_tin_hieu_chenh_ro(self):
        signals = [signal("manh_phai", "ung_ho", 1.0),
                   signal("tu_vi", "phan_doi", 0.1),
                   signal("human_design", "ung_ho", 1.0)]
        r = engine.compute_confluence(event(), signals, WEIGHTS, person())
        huong = [c for c in r["mau_thuan"] if c["loai"] == "huong"]
        self.assertTrue(huong and huong[0]["da_phan_xu"])


class TestAdapters(unittest.TestCase):
    def test_manh_phai_xung_khai_kho_tai_loc(self):
        # Sinh 1984 (Giáp Tý), sự kiện 1990 (Canh Ngọ): Ngọ xung Tý.
        p = person(ngay_sinh="1984-11-02", gio_sinh="10:00")
        e = event(thoi_gian_bat_dau="1990-06-01", thoi_gian_ket_thuc="1990-12-31")
        sig = manh_phai.signal(p, e)
        self.assertIn("MP01_XUNG_KHAI_KHO", sig["luat_kich_hoat"])
        self.assertEqual(sig["du_doan"], "ung_ho")

    def test_tu_vi_thieu_gio_sinh(self):
        sig = tu_vi.signal(person(gio_sinh=None), event())
        self.assertEqual(sig["du_doan"], "khong_du_du_kien")

    def test_human_design_tho_tinh_phan_hoi(self):
        # Sinh 1990-05-15, sự kiện 2019-06-01: khoảng 29 tuổi.
        e = event(loai_su_kien="su_nghiep", thoi_gian_bat_dau="2019-06-01",
                  thoi_gian_ket_thuc="2019-12-31")
        sig = human_design.signal(person(), e)
        self.assertIn("HD01_THO_TINH_PHAN_HOI_1", sig["luat_kich_hoat"])
        self.assertEqual(sig["du_doan"], "ung_ho")

    def test_human_design_thieu_gio_sinh(self):
        sig = human_design.signal(person(gio_sinh=None), event())
        self.assertEqual(sig["du_doan"], "khong_du_du_kien")

    def test_adapter_khong_doc_nguon_va_ghi_chu(self):
        e1 = event(nguon="nguồn A", ghi_chu="ghi chú A")
        e2 = event(nguon="nguồn B", ghi_chu="ghi chú B")
        for adapter in (manh_phai.signal, tu_vi.signal, human_design.signal):
            self.assertEqual(adapter(person(), e1), adapter(person(), e2))


class TestRunAndCli(unittest.TestCase):
    def test_tai_lap_ket_qua_giong_nhau(self):
        persons = engine.load_json(ROOT / "examples" / "persons.json")["persons"]
        events = engine.load_json(ROOT / "examples" / "events.json")["events"]
        r1 = engine.run(copy.deepcopy(persons), copy.deepcopy(events), WEIGHTS, SCHEMA)
        r2 = engine.run(copy.deepcopy(persons), copy.deepcopy(events), WEIGHTS, SCHEMA)
        self.assertEqual(r1, r2)
        self.assertEqual(len(r1), len(events))

    def test_su_kien_gan_nguoi_khong_ton_tai(self):
        with self.assertRaises(ValueError):
            engine.run([person()], [event(person_id="KHONG_CO")], WEIGHTS, SCHEMA)

    def test_cli_end_to_end(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "results.json"
            proc = subprocess.run(
                [sys.executable, str(ROOT / "confluence_engine.py"),
                 "--persons", str(ROOT / "examples" / "persons.json"),
                 "--events", str(ROOT / "examples" / "events.json"),
                 "--out", str(out)],
                capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            data = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(len(data["results"]), 8)
            for result in data["results"]:
                engine.validate_instance(result, "ConfluenceResult", SCHEMA)

    def test_cli_du_lieu_sai_tra_ma_loi(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad_persons = Path(tmp) / "persons.json"
            bad_persons.write_text(json.dumps([person(gioi_tinh="sai")]), encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(ROOT / "confluence_engine.py"),
                 "--persons", str(bad_persons),
                 "--events", str(ROOT / "examples" / "events.json"),
                 "--out", str(Path(tmp) / "results.json")],
                capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 2)


class TestCalibration(unittest.TestCase):
    def test_logistic_de_xuat_trong_so_tong_1(self):
        samples = []
        for i in range(40):
            x = 0.8 if i % 2 == 0 else -0.8
            samples.append({
                "features": {"manh_phai": x, "tu_vi": 0.0, "human_design": 0.0},
                "label": 1 if x > 0 else 0,
            })
        out = engine.calibrate_weights_logistic(samples)
        self.assertAlmostEqual(sum(out["trong_so_de_xuat"].values()), 1.0, places=5)
        self.assertGreater(out["trong_so_de_xuat"]["manh_phai"],
                           out["trong_so_de_xuat"]["tu_vi"])

    def test_logistic_mot_nhan_bi_tu_choi(self):
        samples = [{"features": {"manh_phai": 0.5}, "label": 1}]
        with self.assertRaises(ValueError):
            engine.calibrate_weights_logistic(samples)


if __name__ == "__main__":
    unittest.main()
