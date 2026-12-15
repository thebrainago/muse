# J0132 — THÔNG TIN NGUỒN

## Nguồn mẫu (danh sách công khai, duyệt họ A→Z)

- Danh sách A — kiến trúc sư: https://en.wikipedia.org/wiki/List_of_architects (duyệt 23 người, lấy 10, dừng ở họ Alexander).
- Danh sách B — nhạc trưởng: https://en.wikipedia.org/wiki/List_of_conductors — trang chuyển hướng tới "List of principal conductors by orchestra"; khung 367 người đương nhiệm, chỉ 3 người đủ điều kiện (đã mất), khung cạn; bù 7 người từ danh sách C theo điều khoản dự phòng của đăng ký.
- Danh sách C — vận động viên Olympic nữ điền kinh: https://en.wikipedia.org/wiki/List_of_Olympic_medalists_in_athletics_(women) (trích 1012 người duy nhất sau khử trùng; duyệt 73 + 27 người, lấy 17, dừng ở họ Brown).
- Ngày sinh và năm mất từng người kèm URL trong NHAN_VAT.csv; nhật ký bỏ qua kèm lý do nằm trong hồ sơ làm việc và tóm tắt ở NOTES.md.

## Nguồn sự kiện

- Biến cố 4.2, tuổi mất, đỉnh nghề: Wikipedia, Olympics.com, World Athletics, Olympedia, trang cơ quan/hội nghề và cáo phó công khai. URL từng biến cố nằm trong SU_KIEN.csv, copy nguyên văn từ kết quả công cụ tra cứu.
- MAU_THUAN ghi cả hai phía kèm URL trong ghi_chu của SU_KIEN.csv và NHAN_VAT.csv (ngày sinh: NV02, NV06, NV12, NV13, NV18, NV20, NV08; năm mất và các mốc khác theo từng ca).
- Số liệu J0117 cho phân tích gộp lấy từ file đã nộp runs/muse02/J0117/NHAN_DINH_TRUOC.csv và SU_KIEN.csv; tái lập đúng 9/27 và nền chéo 74/702 = 10,5%.

## Công cụ và quy tắc nguồn

- lunar_python (sect=1, tiết khí) lập lá số và đại vận (code/lap_la_so.py); thống kê hoán vị Python random seed 20261219 (code/thong_ke.py).
- Chỉ nguồn hợp pháp theo đề: ctext, Wikisource, archive.org public domain, phụ đề YouTube công khai, Wikipedia, trang cơ quan/hội nghề công khai. Không LibGen, Anna's Archive; không đăng nhập Scribd; không nộp PDF hay toàn văn thô.
