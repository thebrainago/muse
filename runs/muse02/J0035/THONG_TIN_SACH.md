# J0035 — Thông tin sách

- Tên sách: *The Brihat Jataka of Varaha Mihira*, bản dịch tiếng Anh và chú giải của N. Chidambaram Iyer (Madras, Foster Press, 1885).
- Tác giả gốc: Varahamihira (Varāha Mihira), cổ thư Jyotisha thế kỷ 6.
- Nguồn file: Internet Archive, bản Wellcome Library (b2488442x), public domain (in 1885); file trong muse-inbox `books/chiem-tinh-brihat-jataka-chidambaram-iyer/`.
- Ngôn ngữ: tiếng Anh, thuật ngữ Phạn phiên âm; kèm file toàn văn OCR `_djvu.txt` của Internet Archive (không dùng làm nguồn chính vì không có dấu ngắt trang).
- Số trang: PDF 292 trang. Phạm vi job này: PDF 121–240 (phần 2/3); trang in = trang PDF − 42. Xem thêm PDF120 và PDF241 chỉ để không cắt đoạn (sloka 3 Ch.8 ở PDF120; stanza 14 Ch.23 trọn nhờ PDF241).
- SHA-256 của PDF: e2563ce74025df7fc92360f4399cc2f93040a2b88af590b60043c2aebd875971 — khớp INFO.md (kiểm 2026-12-15).
- Cách lấy chữ: sách có lớp chữ OCR cũ của Internet Archive (trung vị 2.174 ký tự/trang trong phạm vi, mọi trang phạm vi đều có chữ). Dùng lớp chữ bằng `pdftotext -layout` làm nền; mọi con số, bảng bindu/hệ số, tên yoga/nakshatra và chỗ chữ nghi sai đều đối chiếu ảnh trang render 170 dpi. Lớp chữ có lỗi nhỏ (chữ tách khoảng, đọc nhầm số: Pisces 12 đọc thành 13, stanza 11 đọc thành 31...) — các lỗi phát hiện được ghi ở mục 5 từng file notes. Không OCR lại toàn bộ vì lớp chữ đủ đọc và ảnh trang đã kiểm các điểm quyết định.
- Cấu trúc trong phạm vi: đuôi Ch.8 (dasa/antardasa), Ch.9 Ashtakavarga và ayurdaya, Ch.10 Avocation (nghề), Ch.11 Rajayoga, Ch.12 Nabhasa, Ch.13 Chandrayoga, Ch.14 Dvigraha, Ch.15 Pravrajya, Ch.16 nakshatra, Ch.17 Moon trong rasi, Ch.18 Sun/Mars và các graha trong rasi, Ch.19 chiếu lên Moon, Ch.20 graha trong Bhava, Ch.21 Asraya, Ch.22 Prakirna, Ch.23 Anishta (chưa trọn, dừng giữa stanza 14 ở PDF240).
- Ba lớp nguồn trong sách được phân biệt xuyên suốt ghi chú: sloka của Varahamihira (bản dịch), chú giải "Notes" của Iyer, và trích đoạn sách khác Iyer đưa vào Notes (Jataka Parijata, Satyachariar, Garga, Yavana...).
- Công cụ: poppler (pdfinfo, pdftotext, pdftoppm), kiểm tra số học bằng script Python.
