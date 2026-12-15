# J0050 — Nhật ký thực hiện

- 2026-12-15T17:09Z: J0045 push xong (d5cf98c), chuyển sang J0050 theo chuỗi.
- Chép sách sang /work/raw/j0050/book.pdf; SHA-256 b761f8e5889740dbf86903a2094c70f38b6295087cdf8dd1aabd9abaaaeb5a56 khớp INFO.md; pdfinfo 274 trang.
- Lấy chữ: sách scan không lớp chữ, djvu.txt hỏng không dùng. Render 300 dpi xám 120–241, nhị phân hóa Otsu, OCR tesseract 5.3.4 -l eng --psm 4 (122 file, 277.060 byte) theo chỉ dẫn riêng của INFO.md cho sách tiếng Anh thuần (mẫu đề chung ghi eng+chi_tra — sai lệch ghi nhận). Render ảnh 170 dpi để đối chiếu hai cột/sơ đồ/số liệu. Bản đồ chương: Ch. VIII đuôi PDF121, Ch. XII hết PDF169, Ch. XIII PDF169, Ch. XIX PDF195, Ch. XX PDF202, Ch. XXV PDF234–240 chưa trọn.
- Stage A: 6 nhóm 20 trang viết song song, mỗi file đủ 5 mục; đánh số lại thành QT1–QT962 liên tục, kiểm mọi dòng QT có trang PDF, 0 dòng trích >.
- Stage B: TONG_HOP.md (311 dòng, phủ QT1–QT962), VI_DU_THUC_TE.md (175 mục kiểm kê, 22 VD), DOI_CHIEU.md (69 dòng, 68 dòng Rao–Iyer), MAU_THUAN.md (MT1–MT65).
- Thực chiến theo THUC_CHIEN_CHUAN + MAU_CHIEM_TINH: THUC_CHIEN.md, BANG_BIEN_THE.md (4 cấu hình; 3 cấu hình ghi không đủ ca ở các nhánh nêu rõ), TU_KIEM.md.
- Đóng gói: INDEX.md (kèm QT1–QT962), THONG_TIN_SACH.md, SUMMARY.md, NOTES.md, MANIFEST.json; kiểm cổng trước push bằng script.
- Nộp bài: chép gói vào runs/muse02/J0050/, git pull --rebase rồi push; sau push kiểm cây remote khớp MANIFEST trước khi chuyển J0009.
