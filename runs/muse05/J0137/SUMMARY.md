# SUMMARY — J0137 kiểm kê và bảng số liệu repo thebrainago/muse

Kiểm kê tại HEAD muse `7c37efd` và muse-inbox `e580b2f` ngày 2026-12-16, bằng `code/kiem_ke.py` và `code/bang_so_lieu.py`.

## Kiểm kê
- 96 thư mục job trong `runs/`: muse01 18, muse02 17, muse03 22, muse04 19, muse05 20; tổng 1.935 file, 27.175.962 bytes. Chi tiết từng job ở `KIEM_KE.csv`.
- Status trong MANIFEST: `done` 89, `completed` 4 (muse05/J0038, J0043, J0048, J0074), `partial` 2 (muse01/J0116, muse01/J0133), trống 1 (muse02/J0118). Cả 96 thư mục đều có MANIFEST.json.
- Không có SUMMARY.md: 4 job (muse01/J0073, muse01/J0077, muse04/J0068, muse05/J0074). SUMMARY dưới 1 KB: 57/92 job có SUMMARY.
- Mỏng theo tổng dung lượng dưới 10 KB: 5 job — muse01/J0133 (7.206 B), muse01/J0116 (7.416 B), muse03/J0120 (7.543 B), muse01/J0105 (9.182 B), muse03/J0110 (9.601 B).
- Chưa nộp: muse03/J0134 và muse04/J0135 chưa có trong repo; J0137 là bản này, J0138 (muse02) và J0139 (muse01) mới soạn. 46 đề muse06–09 có file đề nhưng nộp qua bundle theo thiết kế; J0100–J0104 không thấy file đề trong muse-inbox. Xem `CHUA_NOP.md`.

## Ba job mới từ 04:40 ngày 16/12
- J0132 (muse02, Manh Phái U2): 30 người mới, U2 36,7% so nền chéo 22,8%, p = 0,039, đạt tiêu chí đăng ký; nhưng loại biến cố biên giới p = 0,2268 và từng nhóm luận riêng đều không đạt — độ bền thấp.
- J0133 (muse01, Kỳ Môn cung mệnh): `partial`, 7.206 bytes, SUMMARY 117 bytes; phụ đề vẫn 0/8 YouTube, bù 10 nguồn web hiện đại, không chốt được G3. Cờ chất lượng lớn nhất trong ba job.
- J0136 (muse05, Vedic): 30 người × 4 mệnh đề, gộp 50,8% so nền 75,0%, p = 0,898; cả bốn mệnh đề dưới nền riêng — không vượt nền.
- Chi tiết ở `JOB_MOI_TU_0440.md`.

## Bảng số liệu ca thật (21 job, 61 dòng phép thử ở `BANG_SO_LIEU.csv`)
1. Dòng là phép thử/mệnh đề, không phải job độc lập: 61 dòng gồm cả dòng gộp, dòng con và dòng chấm lại mẫu cũ (J0108 chấm lại J0084/J0085; J0132 có dòng gộp J0117+J0132), nên không cộng dồn như 61 bằng chứng độc lập.
2. Theo cột `vuot_nen`: 12 dòng `co`, 38 dòng `khong`, 11 dòng trống (thiếu nền hoặc job gốc không kết luận). `co` theo so số chưa phải có ý nghĩa: nhiều dòng `co` có p ≥ 0,05 hoặc không có p (ví dụ J0082, J0112 sách bổ, J0117 gộp U1–U4 p = 0,0549).
3. Chỉ 7/61 dòng có p hoán vị dưới 0,05, tất cả thuộc Manh Phái: J0108 chấm lại J0084 (2 dòng, p = 0,001) và J0085 hồi tố (p = 0,001), J0117 U2 (p = 0,003), J0132 U2 chính (p = 0,039) và hai dòng gộp J0117+J0132 (p = 0,001; loại biên giới p = 0,006).
4. Tín hiệu dương duy nhất lặp lại trên mẫu mới là U2 Manh Phái (J0117 rồi J0132), nhưng J0132 mong manh theo biến cố biên giới và cửa sổ trung vị ba nhóm; cần mẫu khẳng định lớn hơn, định nghĩa biến cố chặt hơn.
5. Kỳ Môn ca thật (J0082, J0083, J0106, J0112, J0119, J0122) và Vedic (J0086, J0109, J0111, J0121, J0136) không có dòng nào đạt p < 0,05 trong bảng; phần lớn dòng gộp nằm dưới tỷ lệ nền.
6. Đảng thế/thời điểm (J0118 H1–H3, J0123, J0124) đều dưới nền ở dòng chính/gộp, p từ 0,274 đến 0,667 ở các dòng có p.
7. Chất lượng chuẩn tăng theo lượt: các job sớm (J0084–J0086) thiếu tỷ lệ nền và p; từ J0107 trở đi phần lớn dòng có đăng ký trước (49/61 dòng `co`) nhưng mù tuyệt đối vẫn ít (14/61 `co`, 35/61 `mot_phan`) và 30/61 dòng thiếu p hoán vị.
8. Khi gộp kho, ưu tiên dòng chính/gộp đã đăng ký của mỗi job, ghi riêng dòng con/dòng chấm lại, và không dùng các tỷ lệ AUC quy đổi của J0112/J0122 như tỷ lệ trúng ca thường. Lệch số và chỗ trống chi tiết ở `TU_KIEM.md`.
