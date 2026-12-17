# J0154 — KIEM_TOAN J0151–J0153 (muse05)

Chạy bằng `code/audit.py` (kết quả `audit_results.json`), đăng ký tiêu chí ở
`DANG_KY_TRUOC.md` commit af1fba6. Ghi chú: cùng worker làm J0153 nên số test
J0153 đã biết trước job này — job này là tổng hợp/kiểm toán, không phải kiểm
định mù mới.

## Kết quả kiểm toán

| Hạng mục | Kết quả |
|---|---|
| Unit test J0151 (`test_manhphai_v2`) | **PASS** — 16 tests OK, rc=0 |
| `verify.py` J0153 chạy lại | **PASS** — DU_DOAN_TEST khớp tính lại (94 ca có trụ), thống kê test khớp results.json kể cả p hoán vị |
| sha256 MANIFEST J0151 | 12/12 outputs khớp (xem lệch 1 bên dưới) |
| sha256 MANIFEST J0152 | 11/11 khớp, status partial |
| sha256 MANIFEST J0153 | 13/13 khớp, status partial |
| Thứ tự commit J0153 | **Đúng**: đăng ký f20fc3e (ts 1797509566) < khóa a3bec25 (1797509599) < kết quả 13c0a59 (1797509755) |
| Số luật khóa J0153 | 10 (MP01–MP10 trong LUAT_KHOA.md) |
| Số phép kiểm chính | 10 — không dò lưới; code chỉ có đúng 10 điều kiện đã đăng ký |

## Lệch và khoảng trống ghi nhận (không sửa file job khác)

1. **J0151 MANIFEST dùng path trần** (tên file, không tiền tố
   `runs/muse05/J0151/` như J0152/J0153). Nội dung sha256/bytes vẫn khớp khi
   đối chiếu trong thư mục job. Lệch hình thức, không lệch nội dung; đợt sau
   nên chuẩn hóa mẫu MANIFEST.
2. **J0152 partial n=213** (mục tiêu ≥400): split train 104/test 109; hon_nhan
   chỉ 19 ca có nhãn, tai_tieng dương 10 ca. Hệ quả: J0153 test theo bài chỉ
   42/9/42/67 ca — dưới chuẩn n_test ≥200 của đề J0153.
3. **J0153 partial** vì lý do mẫu ở mục 2, dù quy trình đăng ký–khóa–chấm một
   lần đầy đủ và thứ tự commit đúng.
4. **Cột trụ giờ đồng hồ trống ở đúng 32 ca thiếu Chân Thái Dương Thời**
   (file J0152): ablation giờ đồng hồ của J0153 vì vậy dùng cùng tập ca với
   phân tích chính, không thêm được ca nào. Trụ giờ đồng hồ về nguyên tắc
   không cần tọa độ — đây là khoảng trống của bước dựng mẫu, nên bổ sung ở
   đợt mẫu sau.
5. **MP03 (Tỷ Kiếp đoạt Tài không chế) bắn 0 ca trên test** ở cả 3 biến thể:
   điều kiện đăng ký quá chặt so với dữ liệu. Ghi nhận là luật chết ở mẫu này.
6. **Neo trang sách còn mỏng** (J0151 tự ghi): nguồn chính là mục lục/ví dụ
   trong sách muse-inbox vì huyen-hoc 403 và một số bản scan không có text
   layer. J0153 kế thừa giới hạn này (đã ghi trong KHOANG_TRONG của J0153).
7. **Định nghĩa Thể/Dụng là một lựa chọn** trong các cách hiểu (J0151
   QUY_UOC §3); MP06 của J0153 phụ thuộc lựa chọn đó. Không phải lệch quy
   trình, nhưng là điều kiện biên khi diễn giải.

## Kết luận kiểm toán

Quy trình đợt 2 (J0151–J0153) đạt chuẩn đăng ký trước/khóa/chấm một lần và
tái lập được bằng code. Điểm yếu nằm ở **dữ liệu** (mẫu n=213, lớp dương hiếm
cho hon_nhan/tai_tieng), không nằm ở thứ tự thao tác. Không phát hiện dò lưới,
không phát hiện sửa luật hậu nghiệm trong J0153.
