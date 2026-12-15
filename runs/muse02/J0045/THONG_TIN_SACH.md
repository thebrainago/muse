# J0045 — Thông tin sách

- Tên sách: *Jataka Parijata*, tập II, bản dịch tiếng Anh và chú giải của V. Subrahmanya Sastri (Bangalore, 1932–1933).
- Tác giả gốc: Vaidyanatha Dikshita.
- Nguồn file: Internet Archive (JatakaParijata1932), bản `_text.pdf`, dấu CC Public Domain Mark 1.0 do người đăng ghi; file trong muse-inbox `books/chiem-tinh-jataka-parijata-vss-vol2/`.
- Ngôn ngữ: tiếng Anh kèm nguyên văn Devanagari từng sloka.
- Số trang: PDF 684 trang. Phạm vi job này: PDF 241–360 (phần 3/6); trang in ≈ PDF + 603 (PDF241 = 844, PDF314 = 916, PDF351 = 956 theo ảnh trang). Xem thêm PDF240 và PDF361 chỉ để nối đoạn.
- SHA-256 của PDF: 74a896fae34e0be26b29880721625710123d28c8de00bda148d21c3f9f845598 — khớp INFO.md (kiểm 2026-12-15).
- Cách lấy chữ: lớp chữ OCR qua `pdftotext -layout` (trung vị 1.448 ký tự/trang trong phạm vi). Ba trang thiếu lớp chữ (PDF241, PDF314, PDF351) được OCR bổ sung: render 300 dpi xám, nhị phân hóa Otsu, tesseract 5.3.4 `eng+chi_tra --psm 4`; nội dung các trang này đọc kèm ảnh trang 170 dpi. Mọi số sloka/tên/con số đối chiếu ảnh trang. Bản quét có trang trùng và lộn thứ tự (PDF243 trùng 241, PDF246 trùng 244, sloka 3 đứng trước sloka 2), trang in 932 thiếu (mất cuối sloka 78 và sloka 79–81 Adh XV) — ghi rõ ở mục 5 từng file.
- Nội dung trong phạm vi: cuối Adhyaya XIII (sloka 82), Adhyaya XIV (bhava 7 hôn nhân, bhava 8 thọ, bhava 9 phúc), Adhyaya XV (Pravrajya, Jivanam nghề nghiệp, thu/chi nhà 11/12), Adhyaya XVI nữ mệnh/hôn nhân (chưa trọn, còn tiếp sang phần J0046).
- Quan niệm giới, hôn nhân và đẳng cấp trong sách cổ được thuật lại trung thực kèm trang như tài liệu lịch sử, không khẳng định hay khuyến nghị.
- Công cụ: poppler (pdfinfo, pdftotext, pdftoppm), tesseract 5.3.4, kiểm tra bằng script Python.
