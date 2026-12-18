# -*- coding: utf-8 -*-
"""Kiểm tra các bảng kinh điển của bazi_relations (chạy bằng unittest)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bazi_relations as br


class TestBangCoBan(unittest.TestCase):
    def test_du_10_can_12_chi(self):
        self.assertEqual(len(br.CAN), 10)
        self.assertEqual(len(br.CHI), 12)
        self.assertEqual(len(set(br.CAN)), 10)
        self.assertEqual(len(set(br.CHI)), 12)

    def test_vong_sinh_khac(self):
        self.assertTrue(br.sinh("moc", "hoa"))
        self.assertTrue(br.sinh("thuy", "moc"))
        self.assertTrue(br.khac("moc", "tho"))
        self.assertTrue(br.khac("kim", "moc"))
        self.assertFalse(br.sinh("moc", "tho"))

    def test_tang_can_ban_khi(self):
        self.assertEqual(br.TANG_CAN["Ty"], ["Quy"])
        self.assertEqual(br.TANG_CAN["Dan"][0], "Giap")
        self.assertEqual(br.TANG_CAN["Thin"][0], "Mau")
        for chi in br.CHI:
            self.assertTrue(br.TANG_CAN[chi])


class TestQuanHeChi(unittest.TestCase):
    def test_luc_xung(self):
        self.assertTrue(br.xung("Ty", "Ngo"))     # Tý-Ngọ xung
        self.assertTrue(br.xung("Thin", "Tuat"))  # Thìn-Tuất xung
        self.assertTrue(br.xung("Ty2", "Hoi"))    # Tỵ-Hợi xung
        self.assertFalse(br.xung("Ty", "Suu"))
        self.assertEqual(len(br.LUC_XUNG), 6)

    def test_luc_hop(self):
        self.assertTrue(br.hop_chi("Ty", "Suu"))  # Tý-Sửu hợp
        self.assertTrue(br.hop_chi("Dan", "Hoi"))
        self.assertFalse(br.hop_chi("Ty", "Ngo"))
        self.assertEqual(len(br.LUC_HOP), 6)

    def test_tam_hinh_va_tu_hinh(self):
        self.assertTrue(br.hinh("Dan", "Ty2"))   # Dần-Tỵ
        self.assertTrue(br.hinh("Ty2", "Than"))  # Tỵ-Thân
        self.assertTrue(br.hinh("Dan", "Than"))  # Dần-Thân
        self.assertTrue(br.tam_hinh_du(["Dan", "Ty2", "Than", "Ty"]))
        self.assertTrue(br.tam_hinh_du(["Suu", "Tuat", "Mui"]))
        self.assertFalse(br.tam_hinh_du(["Dan", "Ty2"]))
        self.assertTrue(br.hinh("Ty", "Mao"))    # Tý-Mão hình
        self.assertTrue(br.hinh("Thin", "Thin"))  # Thìn tự hình
        self.assertTrue(br.hinh("Dau", "Dau"))
        self.assertFalse(br.hinh("Ty", "Ty"))

    def test_luc_hai_xuyen(self):
        self.assertTrue(br.hai("Ty", "Mui"))
        self.assertTrue(br.xuyen("Mao", "Than"))
        self.assertTrue(br.xuyen("Dau", "Tuat"))
        self.assertEqual(br.LUC_HAI, br.LUC_XUYEN)
        self.assertEqual(len(br.LUC_HAI), 6)

    def test_tam_hop_ban_hop_tam_hoi(self):
        self.assertEqual(br.tam_hop_hanh(["Than", "Ty", "Thin"]), ["thuy"])
        self.assertEqual(br.tam_hop_hanh(["Dan", "Ngo", "Tuat"]), ["hoa"])
        self.assertEqual(br.ban_hop_hanh(["Than", "Ty"]), ["thuy"])
        self.assertEqual(br.ban_hop_hanh(["Ty", "Thin"]), ["thuy"])
        self.assertEqual(br.ban_hop_hanh(["Than", "Thin"]), [])  # thiếu đế vượng
        self.assertEqual(br.tam_hoi_hanh(["Dan", "Mao", "Thin"]), ["moc"])
        self.assertEqual(br.tam_hoi_hanh(["Hoi", "Ty", "Suu"]), ["thuy"])


class TestQuanHeCan(unittest.TestCase):
    def test_ngu_hop_can(self):
        self.assertTrue(br.hop_can("Giap", "Ky"))   # Giáp-Kỷ hợp
        self.assertEqual(br.hanh_hoa_hop_can("Giap", "Ky"), "tho")
        self.assertEqual(br.hanh_hoa_hop_can("At", "Canh"), "kim")
        self.assertEqual(br.hanh_hoa_hop_can("Binh", "Tan"), "thuy")
        self.assertEqual(br.hanh_hoa_hop_can("Dinh", "Nham"), "moc")
        self.assertEqual(br.hanh_hoa_hop_can("Mau", "Quy"), "hoa")
        self.assertFalse(br.hop_can("Giap", "At"))
        self.assertEqual(len(br.HOP_CAN), 5)

    def test_xung_can(self):
        self.assertTrue(br.xung_can("Giap", "Canh"))
        self.assertTrue(br.xung_can("Dinh", "Quy"))
        self.assertFalse(br.xung_can("Mau", "Ky"))


class TestThapThan(unittest.TestCase):
    def test_nhat_chu_giap(self):
        # Nhật chủ Giáp (dương mộc)
        self.assertEqual(br.thap_than("Giap", "Giap"), "ty_kien")
        self.assertEqual(br.thap_than("Giap", "At"), "kiep_tai")
        self.assertEqual(br.thap_than("Giap", "Binh"), "thuc_than")
        self.assertEqual(br.thap_than("Giap", "Dinh"), "thuong_quan")
        self.assertEqual(br.thap_than("Giap", "Mau"), "thien_tai")
        self.assertEqual(br.thap_than("Giap", "Ky"), "chinh_tai")
        self.assertEqual(br.thap_than("Giap", "Canh"), "that_sat")
        self.assertEqual(br.thap_than("Giap", "Tan"), "chinh_quan")
        self.assertEqual(br.thap_than("Giap", "Nham"), "thien_an")
        self.assertEqual(br.thap_than("Giap", "Quy"), "chinh_an")

    def test_nhat_chu_at_va_quy(self):
        self.assertEqual(br.thap_than("At", "Canh"), "chinh_quan")
        self.assertEqual(br.thap_than("At", "Tan"), "that_sat")
        self.assertEqual(br.thap_than("Quy", "Mau"), "chinh_quan")
        self.assertEqual(br.thap_than("Quy", "Ky"), "that_sat")
        self.assertEqual(br.thap_than("Quy", "Giap"), "thuong_quan")

    def test_moi_cap_can_ra_thap_than_hop_le(self):
        for nc in br.CAN:
            thay = {br.thap_than(nc, c) for c in br.CAN}
            self.assertEqual(thay, set(br.THAP_THAN))

    def test_the_dung_phan_loai(self):
        self.assertTrue(br.la_the("ty_kien"))
        self.assertTrue(br.la_the("chinh_an"))
        self.assertTrue(br.la_dung("chinh_tai"))
        self.assertTrue(br.la_dung("that_sat"))
        self.assertFalse(br.la_the("thuc_than"))


class TestKhoMoLocNhan(unittest.TestCase):
    def test_kho_cua_tung_hanh(self):
        self.assertTrue(br.kho_cua("Thin", "thuy"))  # Thìn thủy khố
        self.assertTrue(br.kho_cua("Tuat", "hoa"))   # Tuất hỏa khố
        self.assertTrue(br.kho_cua("Suu", "kim"))    # Sửu kim khố
        self.assertTrue(br.kho_cua("Mui", "moc"))    # Mùi mộc khố
        self.assertFalse(br.la_kho("Ty"))

    def test_khai_kho_bang_xung(self):
        self.assertTrue(br.khai_kho("Thin", "Tuat"))
        self.assertTrue(br.khai_kho("Suu", "Mui"))
        self.assertFalse(br.khai_kho("Thin", "Mui"))

    def test_loc_nhan(self):
        self.assertEqual(br.LOC["Giap"], "Dan")
        self.assertEqual(br.LOC["Quy"], "Ty")
        self.assertEqual(br.NHAN["Giap"], "Mao")
        self.assertEqual(br.NHAN["Canh"], "Dau")


class TestLoiDauVao(unittest.TestCase):
    def test_can_chi_sai_bao_loi(self):
        with self.assertRaises(ValueError):
            br.thap_than("Giap", "Xyz")
        with self.assertRaises(ValueError):
            br.xung("Ty", "Xyz")


if __name__ == "__main__":
    unittest.main(verbosity=2)
