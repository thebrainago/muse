# Thông tin sách — J0018

- Tên sách: *Brihat Parashar Hora Shastram*, dịch và chú giải R. Santhanam, Vol. 1.
- Tác giả quy thuộc: Maharshi Parashara.
- Nguồn trong muse-inbox: `books/chiem-tinh-bphs-santhanam-vol1/` tại commit inbox `d69e7d2` (mới nhất khi clone/pull 2026-12-15).
- Nguồn gốc theo INFO.md: Scribd document 953487099, chủ việc tải 2026-12-15; job này không dùng Scribd/đăng nhập.
- Số trang toàn sách: 482 trang PDF. Phạm vi J0018 phần 5/5: PDF 389–482 (94 trang), gồm đuôi Ch39 Raja Yoga, Ch40 Royal Association, Ch41 Wealth, Ch42 Penury, Ch43 Longevity, Ch44 Maraka, Ch45 Avasthas, PDF 482 errata/quảng cáo.
- Ngôn ngữ: tiếng Anh kèm kệ Devanagari.
- SHA-256 PDF: `13609f1af89541e070c798b8c70c6bfd74a8b9a71a71388913bf898e9f9ddf3f`, khớp INFO.md.
- Bản quyền theo INFO.md: sách có bản quyền, học cá nhân trong repo riêng tư; kết quả chỉ ghi chú tự viết, không PDF/ảnh/toàn văn.

## Cách lấy chữ

- Lớp chữ cũ là OCR nhiều lỗi, chỉ dùng dò tiêu đề/đối chiếu.
- Render đủ 94 trang PDF 389–482 ở 300 dpi thang xám (`pdftoppm -r 300 -gray`), OCR lại tesseract 5.3.4 `--psm 4`.
- Sai lệch ngôn ngữ OCR có ghi rõ: đề ghi `-l eng+chi_tra`; đã thử đúng tổ hợp, một trang đơn lẻ 8,7 giây nhưng chạy song song bị CPU throttle kéo quá 100 giây/trang và sách không có chữ Hán (Anh + Devanagari). OCR chính dùng `-l eng` (khoảng 2,3 giây/trang đơn lẻ, tổng OCR 155.183 ký tự/94 trang), cùng cách J0015 đã ghi cho cùng sách. Không dùng vie/chi_sim.
- Kệ Devanagari OCR không tin cậy; nội dung dựa bản dịch Anh và chú giải, chỗ nghi số liệu/bảng đối chiếu ảnh trang (gồm PDF 419–420, 424, 431, 449, 455).
- Chất lượng: văn xuôi Anh đọc được, lỗi dính chữ/số liệu còn ở bảng thọ và bảng Anka; ghi mục Chưa chắc và MAU_THUAN.

## Công cụ

git/OpenSSH deploy key muse01 qua CONNECT proxy; poppler-utils; tesseract trích từ gói cache apt + chi_tra traineddata để thử; Python đánh số QT/INDEX/MANIFEST. Đối chiếu J0013, J0015, J0005/J0007/J0003 trong repo muse.
