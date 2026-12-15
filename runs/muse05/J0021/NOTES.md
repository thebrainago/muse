# J0021 — Nhật ký

- 2026-12-15 07:30Z — Nhận chuỗi J0021 rồi J0030; làm mới khóa đọc muse05_inbox_read từ gist, chmod 600, không in khóa.
- 07:31Z — git pull muse-inbox eeb0be3→d69e7d2 bằng SSH ssh.github.com:443. Kiểm tra an toàn tự động đánh dấu nội dung clone; chủ việc xác nhận 07:45Z xử lý và push cả hai đề, không hỏi lại.
- 07:45Z — Bắt đầu J0021. Preflight: gist.github.com 302, gist.githubusercontent.com 301, github.com 200, ssh.github.com:443 mở.
- 07:46Z — Chép PDF sang thư mục raw ngoài thư mục nộp; SHA-256 khớp INFO.md, 553 trang, không mã hóa. Lớp chữ cũ chỉ dò mục lục/tiêu đề.
- 07:47Z — apt-get update mặc định treo ở repo phụ (github cli/nodesource/mirror phụ) quá 5 phút nên dừng; cài tesseract-ocr 5.3.4 + eng/chi_sim/chi_tra/vie bằng apt với nguồn thu hẹp Azure Ubuntu noble, thành công.
- 07:48–07:53Z — Render 111 trang PDF223–333, 300 dpi xám; OCR lại mọi trang tesseract eng+chi_tra psm4, 3 luồng, tổng khoảng 134.188 byte.
- 07:53–07:58Z — Stage A 7 notes theo chương, QT1–QT165; kiểm tự động đủ mã không thiếu/trùng, mục 3 tổng 396 mục. Bảng Ch64 và số cung nghi sai đối chiếu ảnh trang.
- 07:58Z — Stage B: TONG_HOP, DOI_CHIEU (J0020 cùng sách, J0013 Phaladeepika), MAU_THUAN, VI_DU_THUC_TE gom toàn bộ 396 mục; INDEX/THONG_TIN_SACH/SUMMARY/MANIFEST.
- Nộp: chép thư mục out vào runs/muse05/J0021/ của repo muse, commit muse05, pull --rebase, push bằng khóa muse05_push qua SSH 443. Không đưa PDF, ảnh trang, toàn văn thô hay khóa vào commit.
