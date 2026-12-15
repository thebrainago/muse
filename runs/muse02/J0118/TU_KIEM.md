# J0118 — TỰ KIỂM

## Đạt

- Đăng ký trước: DANG_KY_TRUOC.md push tại commit 661ab6458ddb650a9232e33df27c22034ca409c4 trước khi tính chỉ số; CHI_SO_TRUOC.csv push riêng tại commit 959e983ec7d9790067cba6cd0277bebcc407b0b5 (sha256 f618d284b6856185ec0babde75cf8827562f43ff0e01d3c9a4d25415c3133901), không cột kết cục; kết cục gộp sau đó. Không sửa dự đoán sau đối chiếu.
- Mẫu ≥ 80: 112 người sau khử trùng (119 lượt − 6 trùng − 1 thiếu ngày sinh). Ba giả thuyết đều có 112 ca chấm được.
- Công thức tính lại được: scripts/dang_the.py nộp kèm; mọi hằng số nằm trong DANG_KY_TRUOC.md mục 3; lá số tính lại thống nhất một cách (lunar_python, sect=1, tiết khí).
- Nền và hoán vị đúng đăng ký: nền max(p,1−p) kèm nền 50%; hoán vị 1000 lần seed 20261218; phân vị 95% kiểm tra bằng chạy lại cùng seed — khớp; AUC báo kèm như mô tả.
- Tách nhóm có giờ/ba trụ đã báo; độ nhạy đăng ký trước (ngưỡng 0,50/0,60, không hợp/xung, loại biên giới O_TAI, phía còn lại MAU_THUAN năm mất) đã chạy đủ.
- Kết cục kèm URL; MAU_THUAN ghi cả hai phía, chưa kết luận: trụ lệch P014/P043/P071; năm mất P043 (1937/1939), P086 (2003/2004), P106 (1974/1995).
- Kết luận thẳng: 0/3 giả thuyết đạt, chỉ số không vượt nền — ghi rõ ở KIEM_DINH.md, TY_LE.md, SUMMARY.md và cảnh báo đầu THUC_CHIEN.md.
- BANG_BIEN_THE.md: 5 cấu hình, mỗi cấu hình ≥3 ca mỗi phía; THUC_CHIEN.md có 3 ví dụ ghi rõ giả định kèm điều kiện bác bỏ.

## Một phần

- Mức mù: mù ở tầng công thức, không mù kết cục tuyệt đối (một phần kết cục đã biết từ J0107/J0108/J0117). Đã ghi thẳng trong đăng ký và KIEM_DINH.md; chỉ số do script tính từ dữ kiện sinh nên không có can thiệp tay, nhưng chuẩn mù tuyệt đối không đạt.
- O_TAI: 39/112 ca biên giới — tỷ lệ cao; phán quyết từng ca kèm căn cứ và độ nhạy loại biên giới không đổi kết luận, nhưng độ sắc của kết cục này chỉ ở mức một phần.

## Chưa đạt / giới hạn còn lại

- Thang lực K1 cho đảng thế chưa có: công thức v1 bị bác bỏ như máy dự đoán; G4 vẫn mở.
- 95/112 ca ba trụ: chỉ số chưa kiểm chứng được ở lá số bốn trụ đầy đủ trên mẫu lớn.
- Chưa chạy độ nhạy theo trụ gốc cho 3 ca lệch trụ (ngoài đăng ký); ghi nhận ở KHOANG_TRONG.md.
- Mẫu thiên về người nổi tiếng; chưa có kiểm chứng trên mẫu ít nổi tiếng cho riêng công thức này ngoài nhóm J0117 (51,9% ở cả ba giả thuyết).
