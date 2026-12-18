# Tổng hợp J0170

1. **Tái lập**: J0158 tái lập đúng mọi số (verify gốc VERIFY OK; tính lại
   181 lá từ dataset khớp 0 trường lệch với charts_features đã lưu).
2. **Engine**: 21/21 test gốc, 22/22 test mới. Một lỗi thật duy nhất —
   phân loại góc Incarnation Cross (5/1, 5/2, 6/2 bị xếp Juxtaposition,
   3/6 bị xếp Left Angle; chuẩn: Juxtaposition chỉ 4/1, 3/6 là Right
   Angle). 64/181 lá đổi góc khi sửa, 0 lá đổi đặc trưng. Mọi nhánh
   Authority (kể cả Sacral/Self-Projected/Mental/Ego/Lunar) đúng thứ bậc
   qua ca tổng hợp kiểm logic; múi giờ/DST của dataset khớp zoneinfo
   181/181. `hd_v2_fixed.py` chỉ sửa lỗi góc + tách hàm thuần để kiểm.
3. **Chẩn đoán 0/3**: test có nhãn chỉ 40 ca; HD01 (fired 14) và HD02
   (fired 6) không thể qua điều kiện n_fired ≥15; HD07 bắn 65% nên cần
   precision ≥0,731, thực tế 0,615; nhãn thiếu 3/4 bài toán; mẫu người
   nổi tiếng lệch giới/thời đại. Power qua cổng ở precision thật 70% chỉ
   16–51%; ở 60–65% không cỡ mẫu nào cứu được cổng precision ≥70%.
4. **Kiểm định lại**: đăng ký trước ở checkpoint 7af5959 trước khi chấm.
   Ba luật cũ v2 = v2_fixed từng số, 0/3 qua cổng. Mười luật mới
   (exploratory trên test đã lộ) 0/10 qua cổng, AUC điểm tổng hợp test
   0,5175/train 0,2725. Ablation 88° nhỉnh hơn 45°/135° nhưng không đủ;
   xáo ngày sinh chỉ HD07 ở mức 4,6% chưa hiệu chỉnh.
5. **Kết luận thẳng**: trên khung hiện tại, Human Design không cho luật
   nào vượt nền đủ chuẩn thăng hạng; kết quả âm tính này chủ yếu phản ánh
   thiếu power và cổng không khớp hiệu ứng vừa, nên cũng không chứng minh
   được mọi luật đều sai trong dân số chung. Điều kiện để kiểm lại cho đủ
   chuẩn ở KHOANG_TRONG.md.
