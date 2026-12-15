# NOTES — Nhật ký J0008 muse05

Mốc thời gian UTC, ngày 2026-12-15. Khóa SSH chỉ lưu ngoài thư mục kết quả, chmod 600, không in nội dung khóa, không đưa khóa vào file nộp.

- 04:41 — Nhận đề J0008 cho muse05: làm một mạch Stage A rồi Stage B, nộp `runs/muse05/J0008/` lên thebrainago/muse bằng khóa push trong đề.
- 04:41 — Bước 1: tải khóa chỉ đọc muse-inbox từ gist raw về `~/.ssh/muse05_inbox_read`, chmod 600. Kiểm tra chỉ xem dòng đầu dạng private key đã che, không in khóa.
- 04:41–04:42 — Bước 2: clone `ssh://git@ssh.github.com:443/thebrainago/muse-inbox.git` bằng SSH (không HTTPS, không Connect GitHub). Commit inbox: `eeb0be3f6096cb4d981fd8e4baa6dcfcf834a8fa`. Đọc `jobs/J0008_muse05.md`.
- 04:42 — Preflight: gist.github.com trả 302, gist.githubusercontent.com trả 301, github.com trả 200, ssh.github.com:443 mở TCP được. Công cụ sẵn có: git, pdfinfo, pdftotext, pdftoppm, Python 3.12.3; không có tesseract nhưng không cần vì sách có lớp chữ.
- 04:42 — Chép PDF sách sang thư mục raw ngoài thư mục nộp. SHA-256 `06961ec8f576ae608df563e77b6fc65ac3c205dd0138abb4b0aff5bf58e95e34` khớp INFO.md. pdfinfo: 219 trang, A4, không mã hóa.
- 04:42 — Lấy chữ: `pdftotext -layout`. pdftotext báo lỗi font Adobe-GB1/AdobeSongStd-Light nhưng text vẫn đọc được; 215/219 trang ≥200 ký tự không khoảng trắng, trung vị 348; PDF 1 không có chữ, PDF 2/35/166 ít chữ. Render PDF 1 ở 100 dpi xem trực tiếp: bìa 盲派高级班培训资料（应期 象法 职业 财官 灾难）.
- 04:42 — Tải khóa push muse05 từ cùng gist về `~/.ssh/muse05_push`, chmod 600; clone repo thebrainago/muse bằng SSH qua ssh.github.com:443 để đọc runs cũ (J0003, J0005, J0007) phục vụ đối chiếu và mẫu MANIFEST. Commit muse khi clone: `fadb6db41e8144a9aca7e27e6ab6332c8517e628`, nhánh main.
- 04:43–04:45 — Stage A: chia 10 file notes theo chương, QT1–QT225 phân bổ liên tục trước để không trùng mã. Kiểm tra tự động: đủ QT1–QT225, không thiếu, không trùng; mỗi file đủ 5 mục mẫu.
- 04:45 — Stage B: gom VI_DU_THUC_TE từ mục 3 các notes (349 mục ca), dựng INDEX kèm bảng QT1–QT225, viết TONG_HOP/DOI_CHIEU/MAU_THUAN, SUMMARY, THONG_TIN_SACH.
- Lỗi/chưa chắc trong quá trình: watermark quảng cáo lẫn trong lớp chữ (bỏ qua); ký tự 已/己, 未/末 và tứ trụ dính chữ dễ nhầm (ghi chưa chắc, không đoán); metadata PDF ghi Title/Author khác trang tựa (ghi ở THONG_TIN_SACH và MAU_THUAN); một số ca trùng tứ trụ nhưng vận khác, đánh số ca thiếu/trùng (giữ nguyên, ghi chưa chắc).
- Kiểm tra trước nộp: chỉ gom INDEX.md, THONG_TIN_SACH.md, SUMMARY.md, NOTES.md, MANIFEST.json, notes/*.md, synthesis/*.md; không PDF/ảnh trang/TXT toàn văn/khóa. MANIFEST.json schema muse-manifest/1, hash SHA-256 và bytes từng file trừ chính manifest.
- 07:29 — Chủ việc xác nhận tiếp tục commit/push vào repo muse đã clone; chép thư mục nộp vào `runs/muse05/J0008/`, commit và push bằng khóa push muse05 qua SSH.
