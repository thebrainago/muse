# J0010 — Nhật ký xử lý

- 2026-12-15T05:30:40Z — Nhận việc J0010 cho muse02: tải khóa đọc muse02_inbox_read (quyền 600), clone thebrainago/muse-inbox vào /work/inbox qua SSH cổng 443 (commit b753b7ba0a0d2b04142eecef210cff7e21d29013).
- 2026-12-15T05:31Z — Đọc jobs/J0010_muse02.md bằng cách xem văn bản thuần. Hệ thống cảnh báo nội dung clone không qua kiểm tra rủi ro thực thi; dừng trước bước trích PDF/git và xin xác nhận riêng.
- 2026-12-15T05:33:14Z — Chủ việc xác nhận tiếp tục xử lý sách và push như đề J0010.
- Preflight: gist.github.com 302, gist.githubusercontent.com 301, github.com 200, ssh.github.com:443 kết nối TCP được.
- Sách: chép ky_mon_28_constellations.pdf sang /work/raw/book.pdf; SHA-256 5a80a1388b7be3987ffc4d636ad0f3268f0ab730ab068d6ba558685581d46a57 khớp INFO.md; pdfinfo 254 trang.
- Lấy chữ: pdftotext -layout trích toàn văn nội bộ. Đếm ký tự không khoảng trắng khớp INFO.md (trung vị 1.089; 215 trang ≥200; 33 trang 20–199; 6 trang <20). Sáu trang PDF 19, 23, 77, 137, 197, 213 render 300 dpi thang xám, xem ảnh: trang ngăn màu đặc; OCR tesseract 5.3.4 eng+chi_tra psm 4 cho kết quả rỗng. Bìa PDF 1 và lá số PDF 17 xem ảnh trực tiếp.
- Cài đặt: apt cài tesseract-ocr + eng + chi_tra theo phê duyệt trước (không cài vie/chi_sim cho OCR của job này).
- Clone repo thebrainago/muse bằng khóa muse02_push vào /work/muse (HEAD fadb6db lúc clone) để đối chiếu J0003/J0005/J0007; trích chữ nội bộ sách Bí Cấp Đại Toàn trong muse-inbox cho đối chiếu bề rộng/tên thần 28 tú.
- Stage A: viết 5 file ghi chú theo nền tảng + bốn phương, QT1–QT264 (mỗi tú 8 QT theo khe cố định). Kiểm bằng script: QT liên tục 1–264, không trùng/thiếu, mọi hàng QT có trang PDF, 0 dòng trích nguyên văn. Chuẩn hóa cột trang của file Bạch Hổ thành dạng "PDF n".
- Stage B: TONG_HOP (phủ 264/264 QT, bảng tra nhanh 28 tú), VI_DU_THUC_TE (1 ca lá số + bảng minh họa 28 tú), DOI_CHIEU (56 dòng DC1–DC56), MAU_THUAN (60 điểm MT1–MT60, mọi điểm có trang hai phía và trạng thái chưa kết luận).
- Đóng gói: INDEX (kèm bảng theo dõi 28 tú và danh sách QT1–QT264), THONG_TIN_SACH, SUMMARY, NOTES, MANIFEST.json (schema muse-manifest/1).
- Lỗi và cách xử lý: công cụ đọc file không mở được đường dẫn /work nên dùng xem văn bản thuần qua terminal cho file đề; số liệu ký tự của INFO.md khớp khi đếm ký tự không khoảng trắng thay vì đếm theo layout có khoảng trắng.
- Nộp: chỉ ghi vào runs/muse02/J0010/ của thebrainago/muse; không push PDF/ảnh trang/toàn văn/khóa; không push gì lên muse-inbox.
