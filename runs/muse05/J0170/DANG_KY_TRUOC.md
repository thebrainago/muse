# Đăng ký trước J0170 (commit checkpoint TRƯỚC khi chấm bộ luật mới)

Thời điểm đăng ký: checkpoint này được commit + push trước mọi lệnh chấm
N01–N10 và trước khi tính bảng so sánh v2 vs v2_fixed (thứ tự commit trong
git log là bằng chứng). Định nghĩa luật nằm ở `code/rules.py` và
`THIET_KE_LUAT.md` trong cùng checkpoint.

## (a) So sánh v2 vs v2_fixed — kiểm chứng, không exploratory
- Đúng 3 luật đã khóa của J0158: HD01 `center_Heart=1`, HD02
  `channel_21_45=1`, HD07 `center_Sacral=1` → `giau_lon=1`.
- Cùng split train/test và cùng 181 `utc_datetime` của J0158; tính lại lá
  số bằng engine v2 gốc (J0157) và `hd_v2_fixed.py`, so từng đặc trưng
  181 lá, rồi chấm train/test bằng cùng thống kê.
- Kỳ vọng đăng ký: đặc trưng hai bản giống hệt (lỗi góc Incarnation Cross
  không nằm trong đặc trưng) nên mọi số HD01/HD02/HD07 trùng J0158 và
  không luật nào qua cổng.

## (b) Bộ luật thiết kế lại N01–N10 — EXPLORATORY trên test đã lộ
- 10 luật như `THIET_KE_LUAT.md`/`code/rules.py`, dự đoán `giau_lon=1`,
  chấm trên cùng split J0158 (test có nhãn n=40 là chính, train n=40 để
  đối chiếu). Đây là thiết kế/đăng ký trước cho khung mới chưa lộ nhãn;
  số trên test hiện tại chỉ mô tả, **không gọi là đã kiểm chứng**, kể cả
  nếu có luật qua cổng.
- Thống kê mỗi luật: n, n_fired, hits, precision, coverage, nền, lift,
  Wilson 95%, Fisher một phía, hoán vị nhãn ≥10.000 lần (seed cố định
  "J0170|<mã luật>"), q BH trong họ 10 luật (họ 3 luật cũ tính riêng như
  J0158), AUC cho điểm tổng hợp N08, cổng J0158.
- Ablation: Design 88° vs 45°/135° cho 3 luật cũ (dùng cột arc đã lưu của
  J0158, đã kiểm khớp khi tính lại) và xáo ngày sinh ≥1.000 lần (hoán vị
  hàng đặc trưng giữa ca test có nhãn, seed cố định) cho 3 luật cũ + N08.
- Không đổi luật/ngưỡng/cổng sau checkpoint này; mọi sai lệch thực thi
  (nếu có) ghi vào NOTES.md.
