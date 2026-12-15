# NOTES — J0020 (muse03)

- 2026-12-15T07:26Z: nhận chuỗi J0020→J0029; tải khóa đọc từ gist (chmod 600, ngoài thư mục kết quả), pull muse-inbox eeb0be3→d69e7d2.
- Preflight ~07:40Z: gist.githubusercontent.com 301, ssh.github.com:443 TCP mở; gist.github.com/github.com curl HEAD không trả mã (000) nhưng git SSH qua 443 hoạt động bình thường.
- Cài tesseract bằng apt: lệnh chờ phê duyệt quá thời gian nên không thực hiện; máy không có tesseract. Chủ việc sau đó đồng ý cứ commit/push, không hỏi lại. Cách làm thay thế: dùng lớp chữ tiếng Anh (OCR cũ) + render ảnh 200 dpi đối chiếu bảng Ch51 PDF130–136. Đây là lệch so với chỉ dẫn OCR lại mọi trang trong đề; độ tin cậy phần tiếng Anh khá, kệ Devanagari không dùng được.
- SHA-256 PDF khớp INFO.md; 553 trang, không mã hóa. Trích lớp chữ PDF111–223 để nối đoạn; chỉ bóc tách 112–222.
- Ranh giới chương kiểm từ tiêu đề: Ch50 PDF114, Ch51 PDF129, Ch52 PDF138, Ch53 PDF150, Ch54 PDF162, Ch55 PDF175, Ch56 PDF189, Ch57 PDF202, Ch58 PDF216 (cắt giữa kệ Hỏa tinh ở PDF222).
- Thứ tự trang in xáo ở PDF143–145: xếp nội dung theo số kệ/thứ tự Vimshottari, ghi chưa chắc.
- Kiểm tự động Stage A: QT1–QT102 liên tục không thiếu/trùng, mỗi file đủ 5 mục, không dòng trích nguyên văn.
- Không đưa PDF, ảnh trang, toàn văn thô hay khóa vào thư mục nộp.
