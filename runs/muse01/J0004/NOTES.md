# J0004 — Nhật ký làm việc

Giờ Việt Nam (Asia/Bangkok), 2026-12-15.

- 12:22 — Nhận đề J0004 muse01. Tải khóa đọc muse-inbox từ gist chủ việc cấp, chmod 600, không in khóa.
- 12:23 — SSH thẳng ssh.github.com:443 timeout/reset qua proxy; chuyển CONNECT qua proxy HTTPS máy như J0003, clone `thebrainago/muse-inbox` commit `eeb0be3f6096cb4d981fd8e4baa6dcfcf834a8fa`. Không HTTPS clone, không Connect GitHub, không push muse-inbox.
- 12:24 — Đọc `jobs/J0004_muse01.md`, `books/yuanhai_ziping/INFO.md`: 109 trang, lớp chữ text, không OCR; nộp Stage A+B lên `runs/muse01/J0004/` repo muse, không đẩy sách/toàn văn.
- 12:25 — Chủ việc duyệt xử lý sách và push ghi chú. SHA-256 khớp INFO.md, pdftotext trích toàn văn nội bộ, trích từng trang. Tải khóa đẩy muse01 chmod 600, clone repo muse, thấy J0003/J0005/J0007 đối chiếu.
- 12:25–12:27 — Stage A 9 file notes PDF 1–109, QT1–QT183; Stage B 4 file synthesis; INDEX/THONG_TIN/SUMMARY/NOTES/MANIFEST xong, chờ duyệt push riêng.
- 14:18 — Chủ việc duyệt commit/push. Phát hiện `/work` bị xóa khi máy khởi động lại, bản kết quả ở đó mất. Viết lại toàn bộ Stage A+B vào thư mục bền trong workspace, clone lại repo muse (đã có thêm J0010/J0011/J0013/J0015 khác hệ), dựng lại INDEX/MANIFEST rồi commit/push chỉ `runs/muse01/J0004/`.

## Lỗi và cách xử lý

- SSH thẳng bị proxy reset: CONNECT qua proxy HTTPS tới ssh.github.com:443, giữ SSH/deploy key.
- `/work` không bền qua khởi động lại: làm lại trong workspace, kiểm SHA-256 sách lại trước khi viết.
- Bản Wikisource chưa hoàn thành/nguồn chưa rõ, giản/phồn lẫn: ghi THONG_TIN_SACH, "Chưa chắc", MAU_THUAN; không đoán.
- Ca thực thần PDF 11 thiếu Sửu; Độc Bộ ngược vận ấn–tài PDF 91/93: ghi MT8, MT2.
