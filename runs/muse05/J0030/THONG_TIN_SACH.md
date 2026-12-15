# Thông tin sách — J0030

- Tên sách: 神奇之门 — 奇门遁甲入门教程 (Thần Kỳ Chi Môn — Kỳ Môn Độn Giáp nhập môn giáo trình), tác giả 张志春 (Trương Chí Xuân).
- Nguồn trong muse-inbox: `books/ky-mon-than-ky-chi-mon/` tại commit inbox `d69e7d281f06618fbd2aa6804b19dcf0632a273c`. INFO.md ghi nguồn Scribd document 613779447, chủ việc tải 2026-12-15; job này không dùng Scribd/đăng nhập.
- Số trang toàn sách: 460 trang PDF. Phạm vi J0030 phần 4/4: PDF361–460 (100 trang), trang in = PDF − 20 (PDF361 in 341, PDF460 in 440). Nội dung: đuôi chương tố tụng, thể thao, quân sự, Ch14 thiên thời khí tượng, Ch15 địa lý môi trường, Ch16 nhân sinh cơ duyên, Ch17 tạp hạng, kết luận và phụ lục giới thiệu tác giả. PDF360 chỉ xem nối đoạn.
- Ngôn ngữ: chữ Hán giản thể, bản quét.
- File: `ky_mon_than_ky_chi_mon.pdf`, SHA-256 `507852339d4205bee3ab7f9b009888e77c551bfb1ff0c627d0a07a7b01c4a96f` — khớp INFO.md. Metadata PDF Title 神奇之门, Producer FreePic2Pdf, 2007.
- Cách lấy chữ: scan không lớp chữ (`pdftotext` gần như rỗng). Render PDF360–460 ở 300 dpi thang xám, OCR đủ 100 trang phạm vi bằng tesseract 5.3.4 `-l eng+chi_tra --psm 4` đúng đề, tổng khoảng 146.460 byte. Không dùng vie/chi_sim theo đề, dù sách giản thể nên OCR xuất nhiều chữ phồn thể và lỗi; sơ đồ cục/số liệu đối chiếu ảnh trang.
- Chất lượng: văn xuôi Hán đọc được phần lớn; sơ đồ cửu cung, can chi trong ô và số liệu OCR độ tin thấp, chỗ nghi ghi chưa chắc. Không trang trắng/bìa trong phạm vi.
- Công cụ: git/OpenSSH ssh.github.com:443, poppler-utils, tesseract-ocr eng/chi_tra, Python 3.12.3.
- Bản quyền: chỉ học cá nhân; chỉ nộp ghi chú tự viết runs/muse05/J0030/, không PDF/ảnh/toàn văn thô/khóa.
