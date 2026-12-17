# J0143 — THONG_TIN_NGUON (thông tin nguồn)

## Nguồn đầu vào trong repo

- Đăng ký và khung mẫu: `runs/muse02/J0140/` (DANG_KY_TRUOC_U2_KHANG_DINH.md, THUAT_TOAN_U2.md, KHUNG_MAU.md, KHUNG_MAU.csv, code/u2_algo.py — bản sao trong gói này giữ nguyên sha256).
- Quy tắc luận: `runs/muse02/J0009/QUY_TRINH_LUAN.md` (bước 4 đảng thế, bước 13 đại vận; quy tắc 6/7 cho U2, 5/10/13 cho U4).
- Hai mẫu trước: `runs/muse02/J0117/` và `runs/muse02/J0132/` (DANG_KY_TRUOC.md, NHAN_VAT.csv, NHAN_DINH_TRUOC.csv, SU_KIEN.csv, TY_LE.md) cho phân loại lại và so sánh.
- Danh sách loại trừ: NHAN_VAT.csv của J0084, J0107, J0117, J0123, J0132 cộng mục 3.3 đăng ký J0132 (J0085, J0113, nhóm đối chứng J0108, J0119, J0121), phân xử họ đơn lẻ theo J0140 KHUNG_MAU.md (Rubin = Vera Rubin, Rockefeller = John D. Rockefeller).
- Đề bài: `jobs/J0143_muse02.md` trong thebrainago/muse-inbox tại commit 38519480faad3a874355e1333931f6aa1a978052.

## Nguồn khung mẫu (chụp ngày 2026-12-17)

- F1 nữ toán học: https://en.wikipedia.org/wiki/List_of_women_in_mathematics (bản sửa 2026-12-13T03:26:33Z).
- F2 nhà thiên văn, mục Brief alphabetical list: https://en.wikipedia.org/wiki/List_of_astronomers (bản sửa 2026-12-04T06:15:02Z).
- F3 nữ nhạc sĩ: https://en.wikipedia.org/wiki/List_of_women_composers_by_name (bản sửa 2026-11-29T20:19:15Z).
- F4 đại kiện tướng cờ vua: https://en.wikipedia.org/wiki/List_of_chess_grandmasters (bản sửa 2026-12-08T02:50:41Z).
- Khung dự phòng R1/R2 không kích hoạt (cả bốn khung chính đủ 30 người).
- Quy tắc sắp họ A→Z: họ là từ cuối của tên hiển thị chuẩn hóa (bỏ dấu, bỏ dấu câu); tên hiển thị dạng "Họ, Tên" (bảng cờ vua) lấy phần trước dấu phẩy làm họ; hòa họ thì theo tên chuẩn hóa đầy đủ.

## Nguồn dữ kiện sinh và sự kiện

- Ngày sinh, nơi sinh, mốc nghề: URL từng người ở NHAN_VAT.csv (Wikipedia, MacTutor, trang cơ quan/hội nghề, Britannica, FIDE...). Toàn bộ 120 ca giờ sinh khong_ro (không nguồn mức (a)/(b) nào được tìm thấy ở khâu chọn mẫu) nên lá số ba trụ.
- Biến cố và đỉnh nghề: URL từng biến cố ở SU_KIEN.csv (Wikipedia, cáo phó, trang cơ quan/hội nghề, Britannica, NAS memoir, Royal Society, FIDE, Olympedia...). Chỉ nguồn hợp pháp; không LibGen/Anna's Archive; không đăng nhập Scribd.
- Lá số: lunar_python 1.5.0, sect=1, năm/tháng theo tiết khí, tuổi hiệu số năm (`code/lap_la_so.py`).

## Nguồn thống kê

- Nền chéo, hoán vị 1000 lần seed 20261220 (+100000 lần cho tiêu chí chính/cửa sổ phụ/gộp), Wilson 95%: `code/thong_ke.py`.
- Phân loại lại J0117/J0132 theo danh mục chặt: `code/phan_loai_lai.py` trên SU_KIEN.csv đã nộp của hai đề, năm ghi đè thủ công có lý do trong mã.
- Lực thống kê kỳ vọng: mô phỏng Monte Carlo của J0140 (đăng ký mục 6.4), không chạy lại ở J0143.
