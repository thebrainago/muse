# DANG_KY_TRUOC — Đăng ký trước (pre-registration) J0172

Sinh tự động từ đặc tả luật TRƯỚC khi chấm. Pipeline từ chối chạy nếu
sha256 của bất kỳ file đăng ký nào dưới đây thay đổi sau đăng ký.

- Seed mô phỏng: 20261218
- Cỡ mẫu mô phỏng: 800 (DU_LIEU_MO_PHONG, null thuần)
- Chia train/test: phân tầng theo tổng số nhãn dương, thứ tự tất định
  theo sha256(id), ~20% vào test (test là tập chính để chấm cổng).
- Cổng: precision >= 0,70; coverage >= 0,15; n_fired >= 15;
  cận dưới bootstrap CI 95% > nền; q_BH < 0,05 (BH trên 15 luật,
  p đầu vào Fisher exact một phía 'greater').
- Bootstrap 2.000 lần, hoán vị 10.000 lần, seed cố định theo luật.

## Hash file đặc tả

- `LUAT_15.md` sha256: `7407a08e3d7e880c2f23ddb57299d4771c398239e80f59790cfe837e5df5099f`
- `code/laws.py` sha256: `ce1b7e460a5c203919bf783dd09709d17f9c8f95dd0c770c46b3e3155c1613dd`

## Luật và bài toán nhị phân

- MP01 — Tài/Quan khách bị chủ hợp lấy; nhãn `y_giau_dia_vi`; hướng: bắn -> giàu/địa vị cao hơn nền
- MP02 — Thực Thương chế Quan Sát; nhãn `y_quyen_lanh_dao`; hướng: bắn -> quyền lực/lãnh đạo cao hơn nền
- MP03 — Tỷ Kiếp chế Tài (nhật chủ vượng); nhãn `y_giau_dia_vi`; hướng: bắn -> giàu/địa vị cao hơn nền
- MP04 — Thương quan hợp Sát; nhãn `y_quyen_lanh_dao`; hướng: bắn -> quyền lực/lãnh đạo cao hơn nền
- MP05 — Khố tài bị xung khai; nhãn `y_giau_dia_vi`; hướng: bắn -> giàu/địa vị cao hơn nền
- MP06 — Khố tài bị hợp khóa; nhãn `y_tai_kho_phat`; hướng: bắn -> tài khó phát cao hơn nền (hướng ngược MP05, nhãn đã đảo)
- MP07 — Quan/Tài nhập mộ ở trụ giờ; nhãn `y_ung_ky_muon`; hướng: bắn -> ứng kỳ muộn cao hơn nền
- MP08 — Thực thần sinh Tài; nhãn `y_giau_on_dinh`; hướng: bắn -> giàu ổn định cao hơn nền
- MP09 — Quan khách có chế ở chủ; nhãn `y_quyen_lanh_dao`; hướng: bắn -> quyền lực/lãnh đạo cao hơn nền
- MP10 — Lộc/Nhận bị xung/xuyên; nhãn `y_bien_dong`; hướng: bắn -> biến động lớn cao hơn nền
- MP11 — Hợp hóa đổi Thể/Dụng; nhãn `y_doi_huong`; hướng: bắn -> đổi hướng cục cao hơn nền
- MP12 — Xuyên vào cung ngày/giờ; nhãn `y_trac_tro`; hướng: bắn -> trắc trở cao hơn nền
- MP13 — Tài/Quan thấu can có gốc; nhãn `y_giau_dia_vi`; hướng: bắn -> giàu/địa vị cao hơn nền (lực mạnh, kết luận rõ hơn)
- MP14 — Nhật chủ vô căn; nhãn `y_the_yeu_kho_thanh`; hướng: bắn -> thể yếu/khó thành cao hơn nền (nhãn đã đảo)
- MP15 — Lưu niên xung khai khố/hợp động chữ làm công; nhãn `y_su_kien`; hướng: bắn -> sự kiện trong cửa sổ ứng kỳ cao hơn nền
