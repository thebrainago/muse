# NOTES — J0158

- Đăng ký trước: `DANG_KY_TRUOC.md` tạo 2026-12-17T15:11:14Z (sửa một câu về ca thiếu múi giờ trước mọi phép tính, tái băm), sha256 cuối = `94e9be96e4cd71371fea3beac65825f173780e69d5cd23388b80f1ad58a62dd9`. Ghi vào NOTES này trước khi chạy thống kê kết cục.
- Khóa luật: `LUAT_KHOA.md` sha256 = `d7885d9bf4cc187966309291ac2d134c733c29974fa699f4ad444346ff1fee10`; `DU_DOAN_TEST.csv` sha256 = `6189a0d174e224cd11d558ffd79f0acfb074ea287fe68806559b00db5b095ac6` (2026-12-17T15:12:04Z, trước khi ghép nhãn test để chấm).
- Khung mẫu: tái dùng 213 dòng `dataset_n400.csv` của J0156 (nguồn adb_master_400.csv/J0152, đã đối chiếu 25/25 dòng ở J0156 — xem KIEM_TRA_CHAT_LUONG.md). Job yêu cầu n≥400 nên nộp partial.
- Nhãn: chỉ `giau_lon` dùng được (40/40/133 trống, kèm URL nguồn từng ca từ J0152). `lanh_dao` trống 213/213; `nghe_thuat`, `ly_hon` chưa thu thập — không bịa, để trống.
- Chia mẫu làm lại theo quy tắc J0158 bằng `code/build_dataset.py` (không dùng cột split cũ của J0156).
- Engine: bản sao `humandesign_v2.py` của J0157 trong `code/` (đã kiểm chứng 21/21 test, 7/7 lá số tham chiếu ở J0157).
- Ablation xáo ngày sinh: hoán vị `utc_datetime` giữa các ca tương đương hoán vị hàng đặc trưng đã tính (lá số chỉ phụ thuộc thời điểm sinh) — tính bằng cách xáo hàng đặc trưng để tái lập được mà không tính lại 213.000 lá số; ghi rõ phương pháp ở ABLATION.md.
