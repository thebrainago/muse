# J0142 — INDEX

J0142 soạn gói đăng ký trước cho phép lặp lại mệnh đề thọ trên 70 của Vedic (J0111 Q2): bản đăng ký hoàn chỉnh, script cài quy tắc đã tái lập đúng kết quả J0111, và khung 134 ứng viên Astro-Databank mức AA/A. J0142 không chạy mẫu và không tra tuổi mất của ứng viên.

## File nộp

- `SUMMARY.md` — tóm tắt ≤30 dòng của gói đăng ký.
- `DANG_KY_TRUOC_THO70.md` — bản đăng ký hoàn chỉnh: quy tắc J0111 nguyên văn, mẫu 100 người, quy trình mù, tiêu chí chính, phân tầng độ nhạy Lagna ±30 phút.
- `code/tho70.py` — script dự đoán thọ trên 70 từ dữ kiện sinh; chạy tái lập J0111 bằng `--reproduce-j0111`.
- `KHUNG_MAU.csv` — 134 ứng viên: mã, tên, ngày sinh, giờ sinh, nơi sinh, mức tin cậy Rodden, URL Astro-Databank; không cột ngày/tuổi mất.
- `KHUNG_MAU.md` — nguồn và cách lập khung, danh sách loại trừ J0086/J0109/J0111/J0121/J0136, kiểm chứng độc lập và giới hạn.
- `TU_KIEM.md` — tự kiểm: tái lập 15/22, khớp dự đoán 23/23, lệch độ Lagna còn lại, giới hạn.
- `MANIFEST.json` — kê khai đầu vào/đầu ra theo schema `muse-manifest/1`.

## Đầu vào

`runs/muse04/J0111/` (CA_MOI.md, CHAM_LAI.md, TY_LE_NEN.md, NHAN_DINH_TRUOC.csv, NHAN_VAT_MOI.csv, TU_KIEM.md); `runs/muse04/J0086/NHAN_VAT.csv`; `runs/muse03/J0109/`; `runs/muse05/J0136/`; `runs/muse04/J0121/`; `runs/muse02/J0138/DE_XUAT_TIEP.md` đề xuất 3; Astro-Databank (astro.com) cho khung ứng viên. Commit repo đầu vào và commit đề bài ghi trong `MANIFEST.json`.
