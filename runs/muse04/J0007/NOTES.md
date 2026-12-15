# J0007 — Nhật ký xử lý

Mốc thời gian UTC, ngày 2026-12-15. Không ghi nội dung khóa vào file này.

- 04:34:58Z — Nhận đề J0007 cho muse04: tải khóa đọc từ gist, clone muse-inbox chỉ bằng SSH qua ssh.github.com:443, đọc jobs/J0007_muse04.md, làm hết và push bằng khóa push trong đề.
- Preflight domain: gist.githubusercontent.com tải khóa đọc thành công; ssh.github.com:443 clone muse-inbox thành công; gist raw tải khóa push thành công; ssh.github.com:443 clone thebrainago/muse thành công. github.com không cần dùng trực tiếp vì mọi git đi SSH; gist.github.com là trang chứa gist, raw dùng gist.githubusercontent.com.
- 04:35Z — Clone muse-inbox xong sau khoảng 49 giây, chậm ở khâu mạng nhưng không lỗi. Đọc đề J0007: sách 156 trang, Stage A rồi Stage B, chỉ push ghi chú tự viết vào runs/muse04/J0007/, không push PDF/toàn văn, không push muse-inbox.
- Hệ thống gắn cờ rủi ro thực thi cho nội dung clone; đã dừng hỏi người dùng. Người dùng xác nhận tiếp tục xử lý J0007 và push kết quả, sau đó mới xử lý PDF/git trong repo.
- 04:36Z — Kiểm INFO.md: Đoàn Kiến Nghiệp, 156 trang, text layer, SHA-256 khớp file. Chép sách sang thư mục raw nội bộ, pdftotext -layout thành công, không OCR. Inbox commit eeb0be3f6096cb4d981fd8e4baa6dcfcf834a8fa.
- 04:36–04:37Z — Tải khóa push muse04_push từ raw gist, chmod 600, kiểm khóa hợp lệ không in nội dung, clone thebrainago/muse bằng SSH. Repo muse chỉ có runs/muse01/J0003; đọc MANIFEST/INDEX/SUMMARY của J0003 làm mẫu schema.
- Đối chiếu: trích lớp chữ nội bộ của bốn sách cùng mảng trong muse-inbox (Đoàn Kiến Nghiệp 2022 Bắc Kinh, Manh Phái nâng cao tổng hợp tiếng Việt, Lục thân cao cấp, Uyên Hải Tử Bình) để tìm trang đối chiếu; không đưa toàn văn các sách này vào kết quả.
- Stage A: chia 14 chương thành 5 nhóm làm song song, mỗi chương một file notes, QT phân dải trước để liên tục QT1–QT135. Kiểm tra sau khi xong: đủ 14 file, QT không thiếu số, 0 dòng trích nguyên văn.
- Lỗi/ghi chú dữ liệu: mục lục PDF 2–4 không khớp chương cuối; ranh giới chương tràn trang; bảng PDF 38 và 44–45 vỡ cột; một số ca chú thích sửa giờ/can chi hoặc mâu thuẫn năm. Đã ghi vào mục Chưa chắc và MAU_THUAN.md, không tự sửa dữ liệu sách.
- Stage B: viết TONG_HOP.md, DOI_CHIEU.md, MAU_THUAN.md, VI_DU_THUC_TE.md từ notes Stage A và đối chiếu sách khác.
- File chung: INDEX.md kèm danh sách QT1–QT135, THONG_TIN_SACH.md, SUMMARY.md, NOTES.md này.
- Khi pull --rebase trước push, remote đã có thêm J0005 của muse02; rebase dừng vì thiếu git identity, đã đặt identity cục bộ muse04 trong repo muse, hoàn tất rebase và cập nhật DOI_CHIEU/SUMMARY để ghi nhận J0005.
- Nộp: tạo MANIFEST.json schema muse-manifest/1 với hash mọi file trừ manifest, chép vào runs/muse04/J0007/ của repo muse, commit và push bằng khóa push SSH. Nếu push va chạm thì pull --rebase và push lại tối đa 6 lần theo đề.
- Kiểm tra cuối trước push: chỉ file .md và MANIFEST.json trong thư mục nộp; không PDF/TXT/ảnh/khóa; không ghi vào thư mục alias khác.
