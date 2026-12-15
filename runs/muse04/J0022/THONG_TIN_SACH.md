# Thông tin sách — J0022

- Tên: Brihat Parashar Hora Shastram, Vol. 2.
- Tác giả/dịch giả: Maharshi Parashara; dịch và chú giải R. Santhanam.
- Nguồn trong muse-inbox: books/chiem-tinh-bphs-santhanam-vol2/chiem_tinh_bphs_santhanam_vol2.pdf, commit bec5e311155cb598061e3d55eb8b5415bde8a423.
- Toàn sách: 553 trang PDF. Phạm vi J0022: PDF 334-444 (111 trang, phần 4/5), Ch.64 đuôi đến Ch.77 đầu; trang in xấp xỉ PDF+489. Trang 333 và 445 chỉ xem nối đoạn.
- Ngôn ngữ: tiếng Anh kèm kệ Devanagari. SHA-256 file sách khớp INFO.md: a58075b74372b0dda9ab91c301abe1158b0d490d0762301f7e949d9568187ad7.
- Cách lấy chữ: lớp chữ OCR cũ bằng pdftotext -layout tách từng trang để dò và làm nền; render đủ 111 trang 300 dpi thang xám bằng pdftoppm và đối chiếu ảnh trực tiếp ở bảng, số liệu, lá số minh họa và chỗ nghi sai.
- Sai lệch OCR: đề yêu cầu OCR lại eng+chi_tra. Đã thử cài tesseract-ocr + eng + chi_tra (+chi_sim) bằng apt từ archive.ubuntu.com nhưng proxy trả lỗi kết nối, apt không tải được danh sách gói nên không có tesseract trong phiên này. Vì sách không có chữ Hán và lớp chữ tiếng Anh còn đọc được, ghi chú dựa trên lớp chữ đã kiểm chứng bằng ảnh trang ở điểm quyết định; đây là sai lệch ghi rõ, không tuyên bố đã OCR lại. Ở J0015/J0018 cùng bộ sách, eng+chi_tra đã thử và quá chậm nên dùng eng.
- Chất lượng: lớp chữ dính chữ/sai ký tự, Devanagari bị đọc thành ký tự Latin; không đối chiếu độc lập toàn bộ kệ Phạn, dựa vào bản dịch và Notes của Santhanam, tách hai lớp. Số học trong ví dụ được tính lại và chỗ lệch ghi ở mục Chưa chắc/MAU_THUAN.md.
- Công cụ: git, poppler-utils (pdfinfo/pdftotext/pdftoppm), python3; xem ảnh trang trực tiếp.
- Chỉ nộp ghi chú tự viết; không PDF, ảnh trang hay toàn văn thô.
