# Thông tin sách — J0021

- Tên sách: *Brihat Parashar Hora Shastram* (Brihat Parasara Hora Sastra), Vol. 2, dịch và chú giải tiếng Anh R. Santhanam; tác giả quy thuộc Maharshi Parashara.
- Nguồn trong muse-inbox: `books/chiem-tinh-bphs-santhanam-vol2/` tại commit inbox `d69e7d281f06618fbd2aa6804b19dcf0632a273c`. INFO.md ghi nguồn Scribd document 623154606, chủ việc tải 2026-12-15; job này không dùng Scribd/đăng nhập.
- Số trang toàn sách: 553 trang PDF. Phạm vi J0021 phần 3/5: PDF 223–333 (111 trang), trang in khoảng 712–822 (trang in ≈ PDF + 489). Nội dung: đuôi Ch58 Antardasa trong Dasa Mercury, Ch59 Dasa Ketu, Ch60 Dasa Venus, Ch61 Pratyantar, Ch62 Sookshma, Ch63 Prana, Ch64 Antardasa Kalachakra (chương còn tiếp ngoài phạm vi). PDF 222 và 334 chỉ xem nối đoạn cắt ngang.
- Ngôn ngữ: tiếng Anh kèm kệ Devanagari.
- File: `chiem_tinh_bphs_santhanam_vol2.pdf`, SHA-256 `a58075b74372b0dda9ab91c301abe1158b0d490d0762301f7e949d9568187ad7` — khớp INFO.md.
- Cách lấy chữ: lớp chữ cũ là OCR nhiều lỗi, chỉ dùng dò tiêu đề/đối chiếu. Render đủ 111 trang PDF 223–333 ở 300 dpi thang xám (`pdftoppm -r 300 -gray`), OCR lại mọi trang bằng tesseract 5.3.4 `-l eng+chi_tra --psm 4` đúng đề (tổng OCR khoảng 134.188 byte/111 trang). Không dùng vie/chi_sim. Trang bảng Kalachakra và chỗ số cung nghi sai đối chiếu ảnh trang trực tiếp.
- Chất lượng: văn xuôi Anh đọc được; kệ Devanagari OCR không tin cậy nên nội dung dựa bản dịch Anh và chú giải Santhanam, tách rõ lớp kệ/chú giải; số trong bảng Ch64 dễ sai OCR nên chỉ ghi ô đã kiểm bằng ảnh, còn lại mô tả cấu trúc. Chỗ nghi sai ghi mục Chưa chắc/MAU_THUAN.
- Công cụ: git/OpenSSH qua ssh.github.com:443, poppler-utils, tesseract-ocr + eng/chi_sim/chi_tra/vie cài bằng apt từ mirror Azure Ubuntu noble (apt update mặc định treo ở repo phụ nên dùng danh sách nguồn thu hẹp), Python 3.12.3.
- Bản quyền: sách có bản quyền, chỉ học cá nhân; chỉ nộp ghi chú/tóm tắt tự viết vào `runs/muse05/J0021/`, không PDF/ảnh trang/toàn văn thô/khóa.
