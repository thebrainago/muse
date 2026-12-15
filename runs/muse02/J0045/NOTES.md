# J0045 — Nhật ký thực hiện

- 2026-12-15T16:55Z: J0040 push xong (5572a4c), chuyển sang J0045 theo chuỗi.
- Chép sách sang /work/raw/j0045/book.pdf; SHA-256 74a896fae34e0be26b29880721625710123d28c8de00bda148d21c3f9f845598 khớp INFO.md; pdfinfo 684 trang.
- Lấy chữ: pdftotext -layout phạm vi 240–361 (trung vị 1.448 ký tự/trang); render ảnh 170 dpi 240–361. Ba trang thiếu lớp chữ 241/314/351: xem ảnh xác nhận có chữ, OCR bổ sung 300 dpi xám + Otsu + tesseract eng+chi_tra psm4, chèn vào lát cắt kèm ghi chú đọc kèm ảnh. Bản đồ chương: cuối Adh XIII PDF241, Adh XIV PDF242–293, Adh XV PDF294–331, Adh XVI PDF332–360 (còn tiếp); trang in ≈ PDF+603.
- Stage A: 6 nhóm 20 trang viết song song, mỗi file đủ 5 mục; đánh số lại thành QT1–QT743 liên tục, kiểm mọi dòng QT có trang PDF, 0 dòng trích >.
- Stage B: TONG_HOP.md (337 dòng, phủ QT1–QT743), VI_DU_THUC_TE.md (345 mục kiểm kê, 17 VD), DOI_CHIEU.md (66 dòng), MAU_THUAN.md (MT1–MT62).
- Thực chiến theo THUC_CHIEN_CHUAN + MAU_CHIEM_TINH: THUC_CHIEN.md, BANG_BIEN_THE.md (4 cấu hình, cả bốn ghi không đủ ca thật kết cục kèm nơi đã tìm), TU_KIEM.md.
- Đóng gói: INDEX.md (kèm QT1–QT743), THONG_TIN_SACH.md, SUMMARY.md, NOTES.md, MANIFEST.json; kiểm cổng trước push bằng script.
- Nộp bài: chép gói vào runs/muse02/J0045/, git pull --rebase rồi push; sau push kiểm cây remote khớp MANIFEST trước khi chuyển J0050.
