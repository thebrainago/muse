# J0140 — SUMMARY

J0140 soạn gói đăng ký trước cho kiểm chứng khẳng định U2, chưa chạy mẫu:
không chọn mẫu, không lập lá số mẫu mới, không mở tiểu sử, không tính tỷ
lệ trúng. Cỡ mẫu để trống hai phương án n = 100 (4 khung × 25) và n = 120
(4 khung × 30) chờ chủ việc quyết.

`DANG_KY_TRUOC_U2_KHANG_DINH.md` là bản đăng ký hoàn chỉnh: quy tắc U2
nguyên văn J0117/J0132, định nghĩa biến cố chặt (mất người thân chỉ khi
người mẫu dưới 50 tuổi; bệnh/chấn thương cần chứng cứ nặng độc lập; mất
vị trí cần quyết định chính thức hoặc mất nguồn thu chính từ 1 năm; tử
vong của chính người mẫu tách khỏi danh mục chính), nền chéo, hoán vị
1000 lần seed 20261220, vùng đạt/không đạt/vùng xám chốt trước, độ nhạy
dịch cửa sổ ±2 năm và đối chứng âm U4. Lực kỳ vọng ở kịch bản trung tâm:
0,90 ở n = 100 và 0,92 ở n = 120.

`code/u2_algo.py` cài quy tắc 6/7 thành một thuật toán duy nhất chạy từ
lá số (phiếu G sáu quan hệ làm công, điểm A1–A8/R1–R7, chọn vận điểm
ròng cao nhất). Chạy thử trên dữ kiện sinh J0132: trùng đại vận với
trung vị ba nhóm 13/30 ca (43,3%), trùng đúng cửa sổ 7/30, lệch tuổi đầu
trung bình 15,2 năm — thuật toán là một quy trình dự đoán khác đồng
thuận ba nhóm, ghi thẳng trong `THUAT_TOAN_U2.md`.

`KHUNG_MAU.csv`/`KHUNG_MAU.md` chốt bốn khung chính (nữ toán học 582,
nhà thiên văn Brief list 362, nữ nhạc sĩ 841, cờ vua 260 người đủ điều
kiện theo năm) và hai khung dự phòng, kèm loại trừ toàn bộ người của
J0084, J0107, J0117, J0123, J0132. Cả sáu khung đủ cho cả hai phương án
cỡ mẫu sau loại trừ và lọc ngày sinh.
