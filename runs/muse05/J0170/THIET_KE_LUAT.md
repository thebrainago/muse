# Thiết kế lại bộ luật định lượng (J0170) — exploratory, cho khung mới

Nguyên tắc: tối đa 10 giả thuyết, định nghĩa tính được bằng code
(`code/rules.py`, commit cùng checkpoint đăng ký trước), chọn theo giáo lý/
cấu trúc Human Design và bài học tần suất của J0158 (tránh luật kênh quá
hiếm kiểu HD02; ưu tiên đặc trưng cấp Type/Authority/Definition/trung tâm
và một điểm tổng hợp định sẵn), **không dò lưới vét cạn, không chọn ngưỡng
theo kết quả test**. Vì test của J0158 đã lộ, mọi kết quả chấm bộ luật này
trên khung hiện tại chỉ là exploratory/mô tả; giá trị của thiết kế là đăng
ký trước cho một khung mới chưa lộ nhãn (cỡ mẫu/nhãn ở KHOANG_TRONG.md).
Mọi luật dự đoán `giau_lon=1`.

| Mã | Định nghĩa | Lý do giáo lý/cấu trúc |
|---|---|---|
| N01 | Type Manifestor hoặc Manifesting Generator | Motor nối Throat: khả năng khởi xướng/biểu hiện trực tiếp |
| N02 | Authority Ego (Manifested/Projected) | Ý chí (Heart) là thẩm quyền quyết định |
| N03 | Số trung tâm định nghĩa ≥ 6 | Lá số "đặc" nhiều năng lượng cố định |
| N04 | Definition = Single | Mạch năng lượng liền một khối |
| N05 | Profile hào 1 = 4 (4/6, 4/1) | Hào 4 Opportunist: mạng lưới quan hệ |
| N06 | channel_26_44 = 1 | Kênh Đầu hàng (Heart–Spleen), mạch bộ tộc/bán hàng; ghi nhận hiếm (6/181) như đối chứng tần suất |
| N07 | center_Throat = 1 | Trung tâm biểu hiện định nghĩa |
| N08 | Điểm tổng hợp ≥ 3/5: Heart + kênh 21–45 + kênh 26–44 + Throat + Type motor-nối-Throat, trọng số bằng nhau chốt trước | Gộp tín hiệu ý chí/biểu hiện thay luật nhị phân hiếm; kèm AUC của điểm 0–5 |
| N09 | center_G = 1 | Trung tâm bản sắc/hướng đi định nghĩa |
| N10 | Profile hào 1 = 5 (5/1, 5/2) | Hào 5 Heretic: trường phóng chiếu, giải pháp thực dụng |

Cổng thăng hạng giữ nguyên J0158 (precision ≥70%, coverage ≥15%,
n_fired ≥15, Wilson_lo > nền, q_BH <0,05 trong họ 10 luật, vượt đối chứng
ablation) để so sánh được; POWER_ANALYSIS.md đã chỉ rõ cổng này chỉ khả
thi cho precision thật ≥~75% — khuyến nghị đổi cổng phải đăng ký trước
cho khung mới, không áp hồi tố.
