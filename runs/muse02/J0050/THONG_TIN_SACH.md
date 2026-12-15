# J0050 — Thông tin sách

- Tên sách: *Brihat Jataka* của Varahamihira, bản dịch tiếng Anh và chú giải của B. Suryanarain Rao (1919).
- Nguồn file: Internet Archive, Digital Library of India (in.ernet.dli.2015.406251); file trong muse-inbox `books/chiem-tinh-brihat-jataka-suryanarain-rao/`. In năm 1919, public domain.
- Ngôn ngữ: tiếng Anh (trang hai cột: stanza dịch và Notes).
- Số trang: PDF 274 trang. Phạm vi job này: PDF 121–240 (phần 2/3). Số trang in không đều (PDF121 = 118, PDF169 = 171, PDF240 = 243) nên ghi chú dẫn trang PDF.
- SHA-256 của PDF: b761f8e5889740dbf86903a2094c70f38b6295087cdf8dd1aabd9abaaaeb5a56 — khớp INFO.md (kiểm 2026-12-15).
- Cách lấy chữ: sách scan không có lớp chữ; file `_djvu.txt` kèm theo là OCR hỏng (nhận nhầm tiếng Anh thành Devanagari) nên không dùng. OCR lại toàn bộ phạm vi: render 300 dpi xám, nhị phân hóa Otsu, tesseract 5.3.4 `-l eng --psm 4` (theo chỉ dẫn riêng của INFO.md cho sách tiếng Anh thuần; mẫu đề chung ghi eng+chi_tra — ghi nhận sai lệch này). OCR hai cột có thể lẫn thứ tự cột; mọi số liệu, bảng bindu, sơ đồ lá số và thứ tự đoạn đều đối chiếu ảnh trang 170 dpi. Mọi ví dụ số học tự tính lại.
- Bản quét thiếu một số trang in (nhảy 127→129 làm mất văn bản stanza 16 Ch. VIII; thiếu trang in 146, 148, 150 ở Ch. XI; trang in 213 thiếu) — ghi rõ ở mục 5 từng file.
- Nội dung trong phạm vi: đuôi Ch. VIII dasa/antardasa, Ch. IX Ashtakavarga, Ch. X nghề nghiệp, Ch. XI Rajayoga, Ch. XII Nabhasa, Ch. XIII Chandrayoga, Ch. XIV Dvigraha, Ch. XV Pravrajya, Ch. XVI nakshatra, Ch. XVII–XVIII graha×rasi, Ch. XIX drishti, Ch. XX Bhava, Ch. XXI Asraya, Ch. XXII Prakirna, Ch. XXIII Anishta, Ch. XXIV nữ mệnh, Ch. XXV niryana (chưa trọn).
- Đặc trưng bản Rao: Notes dài, nhiều ví dụ số học và sơ đồ lá số mẫu, trích Bhattotpala/Gargi/Yavaneshwara/Satyacharya — phân biệt rõ lớp stanza và lớp chú giải xuyên suốt ghi chú.
- Công cụ: poppler (pdfinfo, pdftoppm), tesseract 5.3.4, kiểm tra số học bằng script Python.
