# J0028 — Nhật ký thực hiện

- 2026-12-15T08:23Z: J0019 push xong (3d58879), chuyển sang J0028 theo chuỗi đã xác nhận; khóa và repo đã sẵn từ J0019 (muse-inbox d69e7d2, muse đã clone), preflight domain đã đạt ở J0019.
- Chép sách sang /work/raw/j0028/book.pdf; SHA-256 507852339d4205bee3ab7f9b009888e77c551bfb1ff0c627d0a07a7b01c4a96f khớp INFO.md; pdfinfo 460 trang; sách scan không lớp chữ.
- Lấy chữ: render pdftoppm -r 300 -gray trang 120–241; nhị phân hóa Otsu; OCR đủ 120 trang phạm vi 121–240 bằng tesseract 5.3.4 -l eng+chi_tra --psm 4 (không vie, không chi_sim theo đề), OMP_THREAD_LIMIT=1, hoàn tất 08:29Z, tổng 145.685 byte. chi_tra trên chữ giản thể sai nhiều ở bảng cục nên Stage A đọc ảnh trang 170 dpi trực tiếp, OCR chỉ dò vị trí.
- Lập bản đồ chương từ ảnh trang mẫu: tượng số nền PDF121–141, chương 5 khắc ứng/đoán cục PDF142–182, trang chia hạ biên PDF183, trang trắng PDF184, hạ biên bệnh/hôn/thai/thi/công việc PDF185–240.
- Stage A: 6 nhóm chương viết song song, mỗi file đủ 5 mục, mục 3 liệt kê mọi minh họa/ca, bảng cục 9 cung chép từ ảnh; đánh số lại bằng script thành QT1–QT754 liên tục (chuẩn hóa cột trang thành "PDF n" ở 3 file), kiểm 0 dòng trích >.
- Stage B phần 1: TONG_HOP.md (322 dòng, phủ QT1–QT754) và VI_DU_THUC_TE.md (306 dòng, 28 ca đầy đủ).
- Stage B phần 2: DOI_CHIEU.md (60 dòng đối chiếu J0011/J0010/J0003) và MAU_THUAN.md (MT1–MT60, chưa kết luận).
- Đóng gói: INDEX.md (kèm danh sách QT1–QT754), THONG_TIN_SACH.md, SUMMARY.md, NOTES.md, MANIFEST.json; kiểm cổng trước push bằng script.
- Nộp bài: chép gói vào runs/muse02/J0028/, git pull --rebase rồi push; sau push kiểm cây remote khớp MANIFEST trước khi chuyển sang J0052.
