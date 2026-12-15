# J0018 — Nhật ký

Giờ Việt Nam 2026-12-15.

- 14:20 — Nhận chuỗi J0018 rồi J0027 sau J0004. Tải lại khóa đọc inbox chmod 600, pull muse-inbox tới d69e7d2 qua CONNECT proxy (SSH thẳng bị proxy reset như trước). Làm việc trong workspace bền thay /work để tránh mất khi máy khởi động lại.
- 14:21 — Đọc jobs/J0018_muse01.md và INFO.md: BPHS Vol.1 PDF 389–482 phần 5/5, OCR lại. SHA-256 khớp INFO.md.
- 14:21–14:27 — Apt bị khóa bởi tiến trình khôi phục hệ thống; trích tesseract từ gói cache apt, tải chi_tra traineddata, render 94 trang 300 dpi xám. Thử eng+chi_tra: đơn lẻ 8,7s/trang, song song >100s/trang do CPU throttle, sách không chữ Hán nên OCR chính eng psm4, ghi sai lệch như J0015. OCR xong 94/94, 155.183 ký tự.
- 14:28 — Stage A 5 file notes Ch39–45, QT1–QT169, đối chiếu ảnh trang số liệu nghi sai.
- Sau đó — Stage B, INDEX/THONG_TIN/SUMMARY/NOTES/MANIFEST, commit/push chỉ runs/muse01/J0018, rồi chuyển J0027.

Lỗi: apt lock, chi_tra chậm, lớp chữ cũ lỗi, Devanagari không OCR tin cậy, lỗi in 180/108 PDF 431, Deeptadi bản dịch thiếu Dukkhita. Cách xử lý ghi THONG_TIN_SACH và MAU_THUAN.
