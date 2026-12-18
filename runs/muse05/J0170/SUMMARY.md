# SUMMARY — J0170 Chẩn đoán & sửa lỗi Human Design v2

Tái lập J0158 khớp 100% (VERIFY OK; 181/181 lá tính lại 0 trường lệch).
Engine có 1 lỗi thật (góc Incarnation Cross: Juxtaposition chỉ 4/1) nhưng
không chạm đặc trưng nào; `hd_v2_fixed.py` sửa lỗi đó, test 22/22 đạt
(7 lá tham chiếu + ca tổng hợp mọi nhánh Authority). 0/3 của J0158 do
thiếu mẫu/nhãn + luật hiếm/phổ biến + cổng chặt, không do engine.

| Họ luật | test n | Kết quả cổng | Luật gần nhất |
|---|---|---|---|
| HD01/HD02/HD07 v2 | 40 | 0/3 | HD07 prec 0,615, q 0,144 |
| HD01/HD02/HD07 v2_fixed | 40 | 0/3 (số giống hệt v2) | như trên |
| N01–N10 exploratory | 40 | 0/10 | N05 prec 0,833 nhưng fired 6 |

- Power: ở n_test=40, precision thật 70% chỉ cho power qua cổng 16–51%
  tùy tỷ lệ bắn; precision thật 60–65% thì không cỡ mẫu nào đạt power 80%
  với cổng precision ≥70%; cần p_thật ~75% và n_test ~200 (bắn 35%).
- Ablation: 88° hơn 45°/135° ở cả 3 luật cũ nhưng không luật nào qua cổng;
  xáo ngày sinh 10.000 lần: HD07 4,6% lần xáo ≥ thật, HD01 63,2%, HD02 33,6%.
- AUC điểm tổng hợp N08: test 0,5175, train 0,2725 — không phân biệt được.
- Đăng ký trước: checkpoint 7af5959 push trước khi chấm N01–N10; kết quả
  bộ luật mới là exploratory trên test đã lộ, không phải kiểm chứng.
- Kết luận: không luật Human Design nào được thăng hạng trên khung n=213;
  muốn kiểm tiếp cần khung/nhãn/cổng đăng ký mới (KHOANG_TRONG.md).
