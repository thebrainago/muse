# NOTES — J0015 nhật ký

- 2026-12-15T05:46Z: nhận việc J0015 (muse04), BPHS Santhanam Vol.1 phần 2/5, PDF 98-194. Tải khóa chỉ đọc muse-inbox từ gist của chủ việc về ~/.ssh (chmod 600, không in khóa).
- Hệ thống gắn cờ rủi ro thực thi với nội dung repo/khóa; chủ việc xác nhận rõ tiếp tục xử lý J0015 và push kết quả.
- git pull muse-inbox tại /work/inbox: fast-forward tới commit 4b3f89bfc2d2305a44a8ab688e7bb83222a0e9fa, có jobs/J0015_muse04.md. Đọc đề: Stage A + Stage B, nộp runs/muse04/J0015/ trên thebrainago/muse, chỉ ghi chú tự viết.
- Preflight: gist.githubusercontent.com, ssh.github.com:443 và github.com đều chạm được (tải khóa, pull inbox, pull muse đều thành công qua SSH cổng 443).
- Chép sách sang thư mục raw ngoài thư mục nộp; SHA-256 13609f1af89541e070c798b8c70c6bfd74a8b9a71a71388913bf898e9f9ddf3f khớp INFO.md; pdfinfo: 482 trang.
- Lớp chữ: pdftotext tách trang 97-195 để dò chương; xác định ranh giới chương Ch.7 đuôi-Ch.24 đầu và trang in ≈ PDF + 1.
- Render 300 dpi thang xám đủ PDF 98-194 (97 trang) bằng pdftoppm.
- Cài tesseract: apt-get update mặc định rất chậm/treo ở mirror phụ; xử lý bằng nguồn archive.ubuntu.com (noble/noble-updates/noble-security, main+universe, không tải bản dịch) rồi cài tesseract-ocr 5.3.4 + eng + chi_tra.
- OCR: thử `-l eng+chi_tra --psm 4` đúng mẫu đề bài, các trang đầu không xong sau nhiều phút (sách tiếng Anh + Devanagari, không có chữ Hán). Chuyển OCR chính sang `-l eng --psm 4` cho đủ 97 trang: 152.435 ký tự, trung vị 1.551 ký tự/trang. Sai lệch này ghi rõ trong THONG_TIN_SACH.md. Không dùng vie/chi_sim.
- Stage A: 18 file notes theo chương, QT1-QT584 liên tục; đối chiếu ảnh trang ở số liệu/bảng/sơ đồ; mục 3 kiểm kê đủ ví dụ/minh họa/cấu hình theo chương.
- Đối chiếu sách khác: trích lớp chữ Phaladeepika, Vimshottari Dasha của K.N. Rao và BPHS Vol.2 PDF 1-60 trong muse-inbox; đọc SUMMARY các job cũ J0003/J0005/J0007/J0010/J0011 trong repo muse.
- Stage B: TONG_HOP, DOI_CHIEU (34 hàng), MAU_THUAN (33 điểm), VI_DU_THUC_TE (kiểm kê 180 mục, chọn 39).
- Kiểm tra trước nộp: không còn mã QT placeholder, mọi QT tham chiếu trong 1-584, không dòng trích nguyên văn bắt đầu bằng dấu lớn, không file PDF/ảnh/toàn văn trong thư mục nộp, không khóa/token trong file kết quả.
- Nộp: clone/pull thebrainago/muse bằng khóa đẩy muse04 (lưu ngoài thư mục kết quả, chmod 600), chép thư mục kết quả vào runs/muse04/J0015/, tạo MANIFEST.json schema muse-manifest/1, commit và push; nếu va chạm thì pull --rebase rồi push lại.
