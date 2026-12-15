# J0005 — Nhật ký thực hiện

Mốc thời gian ghi theo giờ Việt Nam (Asia/Bangkok, UTC+7) ngày 15/12/2026, trừ mốc ISO trong MANIFEST ghi UTC.

## Dòng thời gian

- 11:07 — Nhận việc J0005 cho muse02: làm một mạch đến hết, tự cài mọi thứ cần, không hỏi lại.
- 11:07 — Bước 1: tải khóa chỉ đọc muse-inbox của muse02 từ gist bí mật chủ việc gửi về `~/.ssh/muse02_inbox_read`, đặt quyền 600. Khóa không được in ra và không nằm trong thư mục kết quả.
- 11:07–11:11 — Bước 2 clone `thebrainago/muse-inbox` qua SSH cổng 443 bị gateway Muse chặn vì Direct network protocols (ssh/other_tcp) đang Deny. Đã kiểm tra đường thay thế: repo riêng tư nên HTTPS/API không xác thực không đọc được; GitHub connector chưa kết nối. Chủ việc được hướng dẫn bật Ask.
- 11:16 — Chủ việc xác nhận đã bật SSH và Other TCP, yêu cầu clone lại bằng SSH như Bước 2, không dùng HTTPS/Connect GitHub, làm tiếp Bước 3 đến khi push xong lên `thebrainago/muse` bằng khóa push trong đề.
- 11:16–11:17 — Clone muse-inbox thành công (36 file). Đọc `jobs/J0005_muse02.md` và `books/manh-phai-nang-cao-tong-hop/INFO.md`.
- 11:17 — Hệ thống cảnh báo nội dung đã clone không qua kiểm tra rủi ro thực thi; job dừng để xin xác nhận riêng trước khi xử lý PDF/chạy Git trên nội dung đã clone. Chủ việc xác nhận tiếp tục xử lý sách và push như đề J0005.
- 11:18 — Preflight: gist.github.com, gist.githubusercontent.com, github.com và ssh.github.com:443 đều chạm được; xác thực SSH vào muse-inbox thành công. Tải khóa push muse02 từ cùng gist về `~/.ssh/muse02_push`, quyền 600.
- 11:18 — Clone repo `thebrainago/muse` bằng khóa push; repo đang ở commit c526f9e (J0003) và chỉ có ghi chú `runs/muse01/J0003/` để đối chiếu Stage B.
- 11:18 — Chép sách sang thư mục thô nội bộ, kiểm SHA-256 khớp INFO.md. Inbox ở commit eeb0be3.
- 11:19 — Trích chữ: `pdfinfo` xác nhận 182 trang; `pdftotext -layout` trích lớp chữ; tách 182 trang và 10 chunk chương theo mục lục. Render PDF 1 và PDF 6 xem trực tiếp: PDF 1 là bìa, PDF 6 trống.
- 11:19–11:33 — Cài tesseract bị hết thời gian chờ phê duyệt của hệ thống nên không thực hiện và không thử lại; sách có lớp chữ nên OCR không cần cho trang nội dung.
- 11:20–11:34 — Stage A: viết 10 file ghi chú theo chương (01–10), mỗi file đủ 5 mục theo mẫu, ví dụ kèm trang PDF, bảng quy tắc QT. Đánh số lại QT liên tục QT1–QT204 và kiểm tra tính liên tục bằng script.
- Sau Stage A — Stage B: viết TONG_HOP, DOI_CHIEU, MAU_THUAN, VI_DU_THUC_TE. Đối chiếu dùng ghi chú J0003 Kỳ Môn trong repo muse và các sách Manh Phái khác trong muse-inbox (Bắc Kinh 2022, trung cao cấp giảng nghĩa, Lục Thân cao cấp) cùng Uyên Hải Tử Bình cho nền cổ điển.
- Cuối job — Tạo INDEX, THONG_TIN_SACH, SUMMARY, NOTES, MANIFEST.json; kiểm tra chỉ nộp file ghi chú/tổng hợp; push `runs/muse02/J0005/` lên `thebrainago/muse`. Mã commit nộp được báo trong câu trả lời kết thúc của job và kiểm chứng bằng git log trên repo muse sau khi push.

## Lỗi và cách xử lý

- SSH bị chặn Deny: không đi vòng qua proxy để né quyền; chờ chủ việc bật quyền rồi clone lại đúng lệnh SSH cổng 443 của đề.
- Lệnh Bước 1 chủ việc gửi thiếu `curl` trong cú pháp rút gọn: thực hiện đúng ý định tải raw file về `~/.ssh/muse02_inbox_read` rồi chmod 600.
- Cảnh báo rủi ro thực thi sau clone: dừng xử lý, chỉ đọc văn bản thuần, xin xác nhận riêng; sau khi chủ việc xác nhận mới trích PDF và chạy Git tiếp.
- Tesseract hết thời gian phê duyệt: không thử lại; dùng lớp chữ và xem ảnh PDF 1/PDF 6 thay OCR.
- Đánh số chương/ca trong sách trùng hoặc thiếu: giữ nguyên, ghi vào mục Chưa chắc và MAU_THUAN, không tự đoán sửa.
- Ví dụ 22 chương quan chức bị cắt ở cuối chunk chương: phần tiếp ở đầu PDF 94 thuộc chương tài lộc theo vị trí trang; ghi chú quan chức đánh dấu ví dụ này thiếu phần luận trong phạm vi chương.

## Quy tắc nộp đã tuân thủ

- Chỉ nộp ghi chú/tóm tắt tự viết trong `runs/muse02/J0005/`.
- Không nộp PDF, ảnh trang, TXT toàn văn hay bản trích thô của sách khác.
- Không đưa khóa, token hay mật khẩu vào file kết quả/commit; không push lên muse-inbox; không ghi vào thư mục alias khác.
- Trích nguyên văn: các file ghi chú Stage A không dùng trích dạng `>`; file tổng hợp giữ giới hạn đề bài (≤20 từ/chỗ, ≤5 chỗ/file) và ưu tiên diễn giải.
