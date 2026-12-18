# -*- coding: utf-8 -*-
"""test_tuvi_core.py — Kiểm thử tuvi_core bằng các ca tự tính tay theo quy tắc kinh điển.

Chạy: python3 test_tuvi_core.py   (dùng unittest, không cần thư viện ngoài)
Mỗi ca đều ghi cách tính tay trong docstring/comment.
"""
import unittest

from tuvi_core import (
    CHI, CAN, an_menh_than, can_cung, nap_am, dinh_cuc, an_tu_vi,
    an_14_chinh_tinh, tu_hoa_theo_can, tam_phuong_tu_chinh,
    an_phu_tinh, dai_han, tieu_han, lap_la_so, trang_thai_sao,
    sao_tai_cung, sao_hoi_chieu,
)


class TestAnMenhThan(unittest.TestCase):
    def test_thang1_gio_ty(self):
        # Tháng giêng tại Dần; giờ Tý đếm 0 bước: Mệnh = Thân = Dần.
        self.assertEqual(an_menh_than(1, 0), (2, 2))

    def test_thang1_gio_suu(self):
        # Tháng 1 tại Dần; Mệnh lùi 1 -> Sửu; Thân tiến 1 -> Mão.
        self.assertEqual(an_menh_than(1, 1), (1, 3))

    def test_thang5_gio_ngo(self):
        # Tháng 5: Dần+4 = Ngọ. Giờ Ngọ (6): Mệnh = Ngọ-6 = Tý; Thân = Ngọ+6 = Tý.
        self.assertEqual(an_menh_than(5, 6), (0, 0))

    def test_thang12_gio_hoi(self):
        # Tháng 12: Dần+11 = Sửu. Giờ Hợi (11): Mệnh = Sửu-11 = Dần; Thân = Sửu+11 = Tý.
        self.assertEqual(an_menh_than(12, 11), (2, 0))


class TestDinhCuc(unittest.TestCase):
    def test_giap_menh_dan_hoa_luc(self):
        # Giáp năm: ngũ hổ độn Giáp/Kỷ khởi Bính Dần -> cung Dần can Bính.
        # Bính Dần nạp âm Lư Trung Hỏa -> Hỏa lục cục (6).
        cuc, ten, na = dinh_cuc(0, 2)
        self.assertEqual(cuc, 6)
        self.assertIn("Lư Trung Hỏa", na)

    def test_at_menh_ty_hoa_luc(self):
        # Ất năm: Ất/Canh khởi Mậu Dần. Đếm: Dần Mậu, Mão Kỷ, Thìn Canh, Tỵ Tân,
        # Ngọ Nhâm, Mùi Quý, Thân Giáp, Dậu Ất, Tuất Bính, Hợi Đinh, Tý Mậu.
        # Mậu Tý nạp âm Tích Lịch Hỏa -> Hỏa lục cục.
        cuc, ten, na = dinh_cuc(1, 0)
        self.assertEqual(cuc, 6)
        self.assertIn("Tích Lịch Hỏa", na)

    def test_binh_menh_ngo_thuy_nhi(self):
        # Bính năm: Bính/Tân khởi Canh Dần. Dần Canh, Mão Tân, Thìn Nhâm, Tỵ Quý, Ngọ Giáp.
        # Giáp Ngọ nạp âm Sa Trung Kim? Giáp Ngọ/Ất Mùi = Sa Trung Kim -> Kim tứ cục.
        # Tính lại: hoa giáp Giáp Ngọ là chỉ số 30 -> cặp 15 = Sa Trung Kim. Vậy cục 4.
        cuc, ten, na = dinh_cuc(2, 6)
        self.assertEqual(cuc, 4)
        self.assertIn("Sa Trung Kim", na)

    def test_nap_am_giap_ty(self):
        self.assertEqual(nap_am(0, 0), ("Hải Trung Kim", "Kim"))

    def test_can_cung_ngu_ho(self):
        # Mậu năm khởi Giáp Dần: cung Dần can Giáp, cung Mão can Ất.
        self.assertEqual(CAN[can_cung(4, 2)], "Giáp")
        self.assertEqual(CAN[can_cung(4, 3)], "Ất")


class TestAnTuVi(unittest.TestCase):
    def test_thuy_nhi_ngay1(self):
        # Thủy 2, ngày 1: bổ sung 1 (lẻ), thương 1 -> vị trí thương Dần, lùi 1 -> Sửu.
        self.assertEqual(CHI[an_tu_vi(2, 1)], "Sửu")

    def test_thuy_nhi_ngay2(self):
        # Thủy 2, ngày 2: bổ sung 0, thương 1 -> Dần.
        self.assertEqual(CHI[an_tu_vi(2, 2)], "Dần")

    def test_hoa_luc_ngay1(self):
        # Hỏa 6, ngày 1: bổ sung 5 (lẻ), thương 1 -> Dần lùi 5 -> Dậu.
        self.assertEqual(CHI[an_tu_vi(6, 1)], "Dậu")

    def test_hoa_luc_ngay6(self):
        # Hỏa 6, ngày 6: bổ sung 0, thương 1 -> Dần.
        self.assertEqual(CHI[an_tu_vi(6, 6)], "Dần")

    def test_moc_tam_ngay1(self):
        # Mộc 3, ngày 1: bổ sung 2 (chẵn), thương 1 -> Dần tiến 2 -> Thìn.
        self.assertEqual(CHI[an_tu_vi(3, 1)], "Thìn")

    def test_kim_tu_ngay30(self):
        # Kim 4, ngày 30: bổ sung 2 (32/4=8), thương 8 -> Dần+7 = Dậu, tiến 2 -> Hợi.
        self.assertEqual(CHI[an_tu_vi(4, 30)], "Hợi")


class Test14ChinhTinh(unittest.TestCase):
    def test_tu_vi_dan(self):
        # Tử Vi tại Dần: Cơ Sửu (lùi1), Dương Hợi (lùi3), Vũ Tuất (lùi4),
        # Đồng Dậu (lùi5), Liêm Ngọ (lùi8). Phủ đối xứng qua trục Dần-Thân -> Dần.
        pos = an_14_chinh_tinh(2)
        self.assertEqual(CHI[pos["Thiên Cơ"]], "Sửu")
        self.assertEqual(CHI[pos["Thái Dương"]], "Hợi")
        self.assertEqual(CHI[pos["Vũ Khúc"]], "Tuất")
        self.assertEqual(CHI[pos["Thiên Đồng"]], "Dậu")
        self.assertEqual(CHI[pos["Liêm Trinh"]], "Ngọ")
        self.assertEqual(CHI[pos["Thiên Phủ"]], "Dần")  # Tử Phủ đồng cung Dần

    def test_tu_vi_ngo(self):
        # Tử Vi tại Ngọ: Phủ tại Tuất ((4-6) mod 12 = 10).
        pos = an_14_chinh_tinh(6)
        self.assertEqual(CHI[pos["Thiên Phủ"]], "Tuất")
        self.assertEqual(CHI[pos["Thái Âm"]], "Hợi")   # Phủ+1
        self.assertEqual(CHI[pos["Phá Quân"]], "Thân")  # Phủ+10: (10+10) mod 12 = 8 = Thân

    def test_du_14_sao_phan_biet(self):
        pos = an_14_chinh_tinh(5)
        self.assertEqual(len(pos), 14)
        self.assertEqual(len(set(pos.keys())), 14)

    def test_trang_thai(self):
        self.assertEqual(trang_thai_sao("Thái Dương", 6), "mieu")  # Dương tại Ngọ
        self.assertEqual(trang_thai_sao("Thái Âm", 0), "mieu")     # Âm tại Tý
        self.assertEqual(trang_thai_sao("Thái Dương", 0), "ham")   # Dương tại Tý


class TestTuHoa(unittest.TestCase):
    def test_giap(self):
        # Khẩu quyết Toàn Thư: 甲廉破武陽 — Liêm Lộc, Phá Quyền, Vũ Khoa, Dương Kỵ.
        h = tu_hoa_theo_can(0)
        self.assertEqual(h["Liêm Trinh"], "Hóa Lộc")
        self.assertEqual(h["Phá Quân"], "Hóa Quyền")
        self.assertEqual(h["Vũ Khúc"], "Hóa Khoa")
        self.assertEqual(h["Thái Dương"], "Hóa Kỵ")

    def test_quy(self):
        # 癸破巨陰貪 — Phá Lộc, Cự Quyền, Âm Khoa, Tham Kỵ.
        h = tu_hoa_theo_can(9)
        self.assertEqual(h["Phá Quân"], "Hóa Lộc")
        self.assertEqual(h["Tham Lang"], "Hóa Kỵ")

    def test_moi_can_du_4_hoa(self):
        for can in range(10):
            self.assertEqual(len(tu_hoa_theo_can(can)), 4)


class TestTamPhuong(unittest.TestCase):
    def test_ty(self):
        tp = tam_phuong_tu_chinh(0)
        self.assertEqual(sorted(CHI[c] for c in tp["tam_hop"]), ["Thân", "Thìn"])
        self.assertEqual(CHI[tp["doi_cung"][0]], "Ngọ")

    def test_dan(self):
        tp = tam_phuong_tu_chinh(2)
        self.assertEqual(sorted(CHI[c] for c in tp["tam_hop"]), ["Ngọ", "Tuất"])
        self.assertEqual(CHI[tp["doi_cung"][0]], "Thân")


class TestPhuTinh(unittest.TestCase):
    def test_ta_huu_thang1(self):
        # Tháng 1: Tả Phù tại Thìn, Hữu Bật tại Tuất.
        p = an_phu_tinh(0, 0, 1, 0)
        self.assertEqual(CHI[p["Tả Phù"]], "Thìn")
        self.assertEqual(CHI[p["Hữu Bật"]], "Tuất")

    def test_xuong_khuc_gio_ty(self):
        # Giờ Tý: Văn Xương tại Tuất, Văn Khúc tại Thìn.
        p = an_phu_tinh(0, 0, 1, 0)
        self.assertEqual(CHI[p["Văn Xương"]], "Tuất")
        self.assertEqual(CHI[p["Văn Khúc"]], "Thìn")

    def test_loc_ton_kinh_da_giap(self):
        # Giáp năm: Lộc Tồn Dần, Kình Dương Mão, Đà La Sửu (kẹp Lộc Tồn).
        p = an_phu_tinh(0, 0, 1, 0)
        self.assertEqual(CHI[p["Lộc Tồn"]], "Dần")
        self.assertEqual(CHI[p["Kình Dương"]], "Mão")
        self.assertEqual(CHI[p["Đà La"]], "Sửu")

    def test_khoi_viet_binh(self):
        # Bính năm: Thiên Khôi Hợi, Thiên Việt Dậu.
        p = an_phu_tinh(2, 2, 1, 0)
        self.assertEqual(CHI[p["Thiên Khôi"]], "Hợi")
        self.assertEqual(CHI[p["Thiên Việt"]], "Dậu")

    def test_thien_ma(self):
        # Năm Dần (Dần Ngọ Tuất): Thiên Mã tại Thân.
        p = an_phu_tinh(0, 2, 1, 0)
        self.assertEqual(CHI[p["Thiên Mã"]], "Thân")

    def test_khong_kiep_gio_ty(self):
        # Giờ Tý: Địa Không = Địa Kiếp = Hợi (cùng cung khởi).
        p = an_phu_tinh(0, 0, 1, 0)
        self.assertEqual(CHI[p["Địa Không"]], "Hợi")
        self.assertEqual(CHI[p["Địa Kiếp"]], "Hợi")


class TestHan(unittest.TestCase):
    def test_dai_han_duong_nam_thuan(self):
        # Giáp (dương) nam, Hỏa lục cục, Mệnh Dần: hạn 1 Dần 6-15, hạn 2 Mão 16-25.
        dh = dai_han(2, 6, 0, "nam")
        self.assertEqual((dh[0]["cung_chi_ten"], dh[0]["tuoi_dau"], dh[0]["tuoi_cuoi"]), ("Dần", 6, 15))
        self.assertEqual((dh[1]["cung_chi_ten"], dh[1]["tuoi_dau"]), ("Mão", 16))

    def test_dai_han_am_nam_nghich(self):
        # Ất (âm) nam: đại hạn nghịch: hạn 2 từ Dần lùi -> Sửu.
        dh = dai_han(2, 3, 1, "nam")
        self.assertEqual(dh[1]["cung_chi_ten"], "Sửu")
        self.assertEqual(dh[0]["tuoi_dau"], 3)

    def test_dai_han_am_nu_thuan(self):
        # Ất (âm) nữ: đại hạn thuận.
        dh = dai_han(2, 3, 1, "nu")
        self.assertEqual(dh[1]["cung_chi_ten"], "Mão")

    def test_tieu_han(self):
        # Năm Dần: tiểu hạn khởi Thìn; nam tuổi 1 Thìn, tuổi 2 Tỵ; nữ tuổi 2 Mão.
        self.assertEqual(CHI[tieu_han(2, "nam", 1)], "Thìn")
        self.assertEqual(CHI[tieu_han(2, "nam", 2)], "Tỵ")
        self.assertEqual(CHI[tieu_han(2, "nu", 2)], "Mão")


class TestLapLaSo(unittest.TestCase):
    def test_la_so_co_ban(self):
        # Ca tự tạo: ngày 15 tháng 3, năm Giáp Tý, giờ Ngọ, nam.
        # Tháng 3: Dần+2 = Thìn; giờ Ngọ(6): Mệnh = Thìn-6 = Tuất; Thân = Thìn+6 = Tuất.
        ls = lap_la_so(15, 3, 0, 0, 6, "nam")
        self.assertEqual(CHI[ls["menh_chi"]], "Tuất")
        self.assertEqual(CHI[ls["than_chi"]], "Tuất")
        # Giáp năm, Mệnh Tuất: ngũ hổ Bính Dần -> Tuất can Giáp? Dần Bính, Mão Đinh,
        # Thìn Mậu, Tỵ Kỷ, Ngọ Canh, Mùi Tân, Thân Nhâm, Dậu Quý, Tuất Giáp.
        # Giáp Tuất nạp âm Sơn Đầu Hỏa -> Hỏa lục cục.
        self.assertEqual(ls["cuc"], 6)
        # Hỏa 6 ngày 15: bổ sung 3 (18/6=3, lẻ), thương 3 -> Dần+2 = Thìn, lùi 3 -> Sửu.
        self.assertEqual(CHI[ls["tu_vi_chi"]], "Sửu")

    def test_sao_tai_menh_va_hoi_chieu(self):
        ls = lap_la_so(15, 3, 0, 0, 6, "nam")
        menh_sao = sao_tai_cung(ls, "Mệnh")
        self.assertIsInstance(menh_sao, list)
        hc = sao_hoi_chieu(ls, "Mệnh")
        self.assertEqual(set(hc.keys()), {"ban_cung", "tam_hop", "doi_cung"})
        # Tổng sao trên toàn lá số: 14 chính + 14 phụ = 28.
        tong = sum(len(v) for v in ls["sao_theo_cung"].values())
        self.assertEqual(tong, 28)

    def test_12_cung_du(self):
        ls = lap_la_so(1, 1, 4, 4, 3, "nu")
        self.assertEqual(len(ls["cung_theo_chi"]), 12)
        self.assertEqual(set(ls["cung_theo_chi"].values()),
                         {"Mệnh", "Huynh Đệ", "Phu Thê", "Tử Tức", "Tài Bạch", "Tật Ách",
                          "Thiên Di", "Nô Bộc", "Quan Lộc", "Điền Trạch", "Phúc Đức", "Phụ Mẫu"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
