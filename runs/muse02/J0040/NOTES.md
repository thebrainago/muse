# J0040 — Nhật ký thực hiện

- 2026-12-15T16:41Z: J0035 push xong (4789f3a), chuyển sang J0040 theo chuỗi đã xác nhận; khóa và repo đã sẵn.
- Chép sách sang /work/raw/j0040/book.pdf; SHA-256 4e918350d562e5e404313e2bdc295bc72a5cb9243c9d2cb070501b65906c8a62 khớp INFO.md; pdfinfo 662 trang.
- Lấy chữ: pdftotext -layout phạm vi 360–481 (trung vị 1.400 ký tự/trang); render ảnh 170 dpi 360–481. Bản đồ chương: Adhyaya VI (giữa–cuối) PDF361–396, Adhyaya VII PDF397–480 (còn tiếp); trang in ≈ PDF−25.
- Stage A: 6 nhóm 20 trang viết song song, mỗi file đủ 5 mục; đánh số lại thành QT1–QT390 liên tục, kiểm mọi dòng QT có trang PDF, 0 dòng trích >.
- Stage B: TONG_HOP.md (268 dòng, phủ QT1–QT390), VI_DU_THUC_TE.md (233 mục kiểm kê, 20 VD), DOI_CHIEU.md (65 dòng), MAU_THUAN.md (MT1–MT60).
- Thực chiến theo THUC_CHIEN_CHUAN + MAU_CHIEM_TINH: THUC_CHIEN.md, BANG_BIEN_THE.md (4 cấu hình; nhánh không hủy Kemadruma và Panchamahapurushayoga ghi không đủ ca thật), TU_KIEM.md.
- Đóng gói: INDEX.md (kèm QT1–QT390), THONG_TIN_SACH.md, SUMMARY.md, NOTES.md, MANIFEST.json; kiểm cổng trước push bằng script.
- Nộp bài: chép gói vào runs/muse02/J0040/, git pull --rebase rồi push; sau push kiểm cây remote khớp MANIFEST trước khi chuyển J0045.
