# TU_KIEM J0148 — muse05

- Đăng ký trước: commit 96eaaec (DANG_KY_TRUOC.md sha256 6c9d704e218cd11a012a24b3c98c4393565e381d779b65f326a85fecaa207d6b), push riêng trước khi thu thập nhãn.
- Khóa luật: commit 20ab197 (LUAT_KHOA.md sha256 781137de9e1a425f1534f6816718795decbea96cfe178f25ebc3d7080b7f70b0; DU_DOAN_TEST.csv sha256 617cb15849e4b84425a8009ee02354de6a08c16020d0c8827f7366b4f06077b7), push riêng trước khi chạy cham.py. Không sửa luật sau khi thấy test.
- Điểm yếu đã biết và ghi thẳng: (1) mẫu nhỏ và mất cân bằng split (train 0 sự kiện) khiến bước chọn luật thoái hóa — R01 được chọn theo tie-break đã đăng ký, không phải theo tín hiệu train; (2) định nghĩa vận hành của ln_xung_can và đại vận xấp xỉ được chốt trong code/suckhoe.py trước khi chấm test nhưng sau khi đăng ký — đã khai báo ở LUAT_KHOA.md; (3) 4 ca bổ sung từ toàn văn Wikipedia (manual overrides trong code/build_data.py) — Ascari/Ayulo vào nhóm nhãn 1 nhờ sửa mẫu từ khóa P509 (`car collision`, `died while racing`) trước khi khóa luật; ghi rõ để người đọc tự đánh giá.
- Kiểm tra chéo: mọi tỷ lệ trong SUMMARY/CHAM_DIEM/TY_LE khớp results.json do code/cham.py sinh; MAU.csv (29 dòng) khớp DAC_TRUNG.csv; SU_KIEN_SUC_KHOE.csv có 5 dòng nhãn 1.
- Không dùng LibGen/Anna's Archive; không dùng cửa sổ U2.
