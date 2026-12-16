# J0140 — INDEX

J0140 soạn gói đăng ký trước cho kiểm chứng khẳng định U2 (Manh Phái, cổng G1): bản đăng ký hoàn chỉnh, thuật toán luận duy nhất chạy được từ lá số, và khung mẫu đã đếm đủ điều kiện kèm loại trừ. J0140 không chạy mẫu và không chọn cỡ mẫu; hai phương án n = 100 và n = 120 để chờ chủ việc quyết khi giao đề chạy thật.

## File nộp

- `SUMMARY.md` — tóm tắt ≤30 dòng của gói đăng ký.
- `DANG_KY_TRUOC_U2_KHANG_DINH.md` — bản đăng ký hoàn chỉnh: quy tắc U2 nguyên văn J0117/J0132, định nghĩa biến cố chặt, mẫu, luận đoán mù, nền chéo, hoán vị, vùng kết luận, lực thống kê hai phương án cỡ mẫu.
- `THUAT_TOAN_U2.md` — đặc tả thuật toán đơn lẻ (phiếu G, điểm A1–A8/R1–R7, chọn vận, đoạn cửa sổ), các điểm diễn giải đã chốt và kết quả chạy thử trên lá số J0132.
- `code/u2_algo.py` — mã thuật toán; chạy thử đối chiếu J0132 bằng `--test-j0132 NHAN_VAT.csv NHAN_DINH_TRUOC.csv`.
- `KHUNG_MAU.csv` — sáu khung mẫu: số đủ điều kiện, lát cắt ngày sinh, trùng loại trừ, ước lượng qua lọc và số duyệt cho 25/30 người.
- `KHUNG_MAU.md` — phương pháp đếm, danh sách loại trừ tên đầy đủ của J0084/J0107/J0117/J0123/J0132, quy tắc duyệt và giới hạn.
- `TU_KIEM.md` — tự kiểm: tái lập chạy thử, tính xác định, giới hạn.
- `MANIFEST.json` — kê khai đầu vào/đầu ra theo schema `muse-manifest/1`.

## Đầu vào

`runs/muse02/J0117/DANG_KY_TRUOC.md`; `runs/muse02/J0132/` (DANG_KY_TRUOC.md, KHOANG_TRONG.md, NHAN_VAT.csv, NHAN_DINH_TRUOC.csv, code/lap_la_so.py); `runs/muse02/J0138/` (DE_XUAT_TIEP.md đề xuất 1, U2_DANH_GIA.md); `runs/muse02/J0009/QUY_TRINH_LUAN.md`; danh sách người đã dùng ở `runs/muse02/J0084/NHAN_VAT.csv`, `runs/muse02/J0107/NHAN_VAT.csv`, `runs/muse02/J0117/NHAN_VAT.csv`, `runs/muse05/J0123/NHAN_VAT.csv`, `runs/muse02/J0132/NHAN_VAT.csv`. Commit repo đầu vào và commit đề bài ghi trong `MANIFEST.json`.
