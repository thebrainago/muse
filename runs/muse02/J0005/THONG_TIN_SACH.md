# J0005 — Thông tin sách

- Tên sách: *Manh Phái Mệnh Lý Nâng Cao Tổng Hợp* (命理盲派综合进阶) — giáo trình khóa nâng cao giảng tại Trùng Khánh
- Giảng viên: Đoàn Kiến Nghiệp (段建业)
- Biên dịch: Nguyễn Văn Đoàn
- Nguồn trong muse-inbox: `books/manh-phai-nang-cao-tong-hop/` tại commit `eeb0be3f6096cb4d981fd8e4baa6dcfcf834a8fa` (đề yêu cầu commit 13dac15 hoặc mới hơn)
- Nguồn gốc theo INFO.md: Scribd document 1019957762, chủ việc tải ngày 2026-12-15; sách có bản quyền, chỉ dùng học cá nhân trong repo riêng tư. Job này không dùng tài khoản Scribd và không đưa file sách hay toàn văn lên repo công khai.
- Số trang: 182 trang PDF (trang in = trang PDF − 1; chương 1 bắt đầu PDF 7 / trang in 6)
- Phạm vi đã làm: toàn bộ 182 trang PDF — PDF 1 bìa, PDF 2 trang tựa, PDF 3–5 mục lục, PDF 6 trống, PDF 7–182 nội dung chương 1–7
- SHA-256 file sách: `d658bb1f4bec6564fc7358ea0383a304cbf309f479fe2a6d4dfed543f4e28a30` (khớp INFO.md)
- Kích thước: 1,315,395 bytes; PDF 1.7, không mã hóa, tạo bằng PDF24

## Cách lấy chữ

- Lớp chữ: **text**. Dùng `pdfinfo` và `pdftotext -layout` trích toàn văn ra bản thô nội bộ (không nộp).
- Kiểm chứng: 180/182 trang có ≥200 ký tự; trung vị khoảng 790 ký tự/trang theo INFO.md; tổng lớp chữ trích được khoảng 213,782 ký tự tính theo trang.
- Trang gần như không có chữ: PDF 1 (bìa ảnh, đã xem ảnh trực tiếp: chỉ có tên sách, giảng viên, dịch giả và hình bát quái) và PDF 6 (trang trống in số 5, đã xem ảnh trực tiếp). Hai trang này không chứa nội dung bài giảng nên không cần OCR.
- OCR: không dùng cho trang nội dung vì lớp chữ có thật và đọc được. Việc cài tesseract bị hết thời gian chờ phê duyệt của hệ thống trong lúc job chạy nên không thực hiện; kết quả không phụ thuộc OCR. Các chỗ chữ nghi sai trong lớp chữ được ghi ở mục “Chưa chắc” của từng file ghi chú và trong `synthesis/MAU_THUAN.md`.
- Chất lượng chữ: lớp chữ tiếng Việt có dấu đọc tốt ở phần văn xuôi; lỗi chủ yếu là lỗi in/biên tập của sách (đánh số chương trùng, vài can/chi in sai vị trí, đánh số ca bệnh thiếu/trùng) chứ không phải lỗi trích chữ. Các lỗi này được giữ nguyên dạng nghi sai, không tự sửa thành nội dung đoán.

## Công cụ

- git, OpenSSH (clone/push qua ssh.github.com cổng 443 bằng deploy key riêng của muse02; khóa không nằm trong thư mục kết quả và không được in ra)
- poppler-utils: `pdfinfo`, `pdftotext`, `pdftoppm` (render PDF 1 và PDF 6 để xem trực tiếp)
- Python 3.12.3: tách trang/chương, kiểm tra cấu trúc ghi chú, đánh số QT liên tục, tạo MANIFEST
- Đối chiếu Stage B dùng ghi chú J0003 trong repo `thebrainago/muse` và bản trích chữ nội bộ của các sách Manh Phái khác trong muse-inbox; bản trích thô không được nộp.

## Cấu trúc sách theo mục lục

1. Ứng kỳ (PDF 7–19)
2. Tượng pháp (PDF 20–61): tượng can chi, tượng Thần Sát, ứng dụng của tượng
3. Đặc điểm của Thương quan (PDF 62–69)
4. Tổ hợp cách cục “Qua cầu rút ván” (PDF 70–74)
5. Cách xem mệnh quan chức (PDF 75–93; thân sách in “Chương 3”)
6. Cách luận giải về mệnh tài lộc (PDF 94–126; mục lục in “Chương 4”)
7. Tai họa lao tù (PDF 127–142)
8. Chuyên đề bệnh tật (PDF 143–169)
9. Chuyên đề tai nạn giao thông (PDF 170–182)

Đánh số chương trong sách không nhất quán (Chương 4 và Chương 5 xuất hiện hai lần trong mục lục/thân sách); ghi chú giữ tên chuyên đề kèm trang PDF để tránh nhầm.
