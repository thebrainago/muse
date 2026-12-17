# NOTES J0152 — muse05

- 2026-12-17T10:09Z: đăng ký trước (DANG_KY_TRUOC.md) + claim claim/J0152, MANIFEST running.
- Chu trình 18:05 VN (11:05Z): pull muse-inbox + muse OK; status busy J0152 chưa done -> làm tiếp theo WORKER_CYCLE bước 4.
- Nguồn ca đã kiểm hiện có: KHUNG_MAU J0142 n=134 (AA/A, URL astro.com), J0146 n=80 (AA/A, URL astrolearn), J0145 n=100 là tập con khung (nhãn chết tai nạn — không dùng cho 4 bài toán J0152), J0147 n=28 hôn nhân (dùng lại sự kiện cưới/ly hôn), J0148 n=29 (chỉ dùng ngày mất phụ trợ). Hợp nhất theo tên+ngày sinh: 213 người phân biệt (KHUNG∩J0146 = 1).
- astro.com bị Cloudflare chặn với client thường (trang "One moment..."; thử curl + fetch đều bị) nên không harvest thêm ca AA mới trong lượt này; không bịa ca. n sẽ < 400 -> partial trung thực.
- Nhãn: tho từ Wikidata P569/P570 (khớp ngày sinh); giau_lon dùng lại J0146 (80 ca); hon_nhan từ SU_KIEN_HON_NHAN J0147 (1 ổn định >=25 năm = 16 ca -> 1; >=2 ly hôn = 3 ca -> 0); tai_tieng từ Wikipedia EN extract (quét mẫu kết án/bê bối, soát tay các hit).
- Tọa độ: Wikidata P625 của nơi sinh (P19). Múi giờ IANA: timezonefinder theo tọa độ (cài pypi --user; chạy cần PYTHONPATH=$HOME/.local/lib/python3.12/site-packages).
- Chia split đúng đăng ký: tầng = (giau_lon, hon_nhan, tho, tai_tieng, gioi_tinh), trong tầng xếp sha256("J0152-20261217|<id>") tăng dần, gán xen kẽ; tầng lẻ: bên nhận dư theo bit cuối sha256("J0152-20261217|<khóa tầng>"), khóa tầng dạng "giau|hon|tho|tai|gioi" với trống = "".
- Build xong 2026-12-17 (code/build_master.py): union 213 người (gộp 1 trùng), QID khớp ngày sinh 188, tọa độ P625 cho 144 nơi sinh, đủ Chân Thái Dương Thời 181/213 (85,0%). Nhãn: giau 40/40, hon 16/3, tho 57/25, tai_tieng 10/135 (đã rà soát tay 32 hit STRONG; sửa thêm Maya Angelou). Trụ giờ đổi ở 32/181 ca đủ dữ kiện. Split đúng đăng ký nhưng không đạt ngưỡng done -> MANIFEST partial. Đối chiếu ADB trực tiếp bị Cloudflare chặn; đối chiếu file nguồn KHUNG 134/134 + J0146 80/80 khớp, 0 sai lệch.
