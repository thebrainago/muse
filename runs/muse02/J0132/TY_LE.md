# J0132 — TỶ LỆ NỀN CHÉO VÀ HOÁN VỊ

Phương pháp theo đăng ký: nền chéo = cửa sổ của người i chấm trên tiểu sử người j (mọi cặp i≠j); hoán vị xáo trộn cửa sổ ↔ tiểu sử 1000 lần, seed 20261219; p = (số lần ≥ quan sát + 1)/1001; phân vị 95% kiểm tra bằng chạy lại đúng seed — khớp. Mã thống kê: code/thong_ke.py.

## Tiêu chí chính: U2

| Phân tích | Trúng | Nền chéo | Hoán vị TB | Hoán vị 95% | p |
|---|---|---|---|---|---|
| U2 chính thức (trung vị 3 nhóm) | 11/30 = 36,7% | 22,8% | 23,0% | 33,3% | **0,0390** |
| Loại biến cố biên giới | 7/30 = 23,3% | 17,2% | 17,2% | 26,7% | 0,2268 |
| Dịch cửa sổ −2 năm | 11/30 = 36,7% | 23,2% | 23,2% | 33,3% | 0,0440 |
| Dịch cửa sổ +2 năm | 10/30 = 33,3% | 23,8% | 24,2% | 36,7% | 0,1409 |
| Nhóm luận 1 | 10/30 = 33,3% | 24,8% | 24,8% | 36,7% | 0,1528 |
| Nhóm luận 2 | 8/30 = 26,7% | 18,9% | 19,3% | 30,0% | 0,1918 |
| Nhóm luận 3 | 9/30 = 30,0% | 22,1% | 22,0% | 33,3% | 0,1768 |

Tiêu chí đăng ký (U2 > nền chéo VÀ p < 0,05): **đạt ở phân tích chính** (36,7% > 22,8%; p = 0,0390).

## Độ bền của kết quả (đọc cùng tiêu chí)

- Loại 20 biến cố biên giới khỏi 75 biến cố: tỷ lệ trúng rơi xuống 23,3%, p = 0,2268 — không còn ý nghĩa. Bốn trong 11 ca trúng (NV02, NV04, NV20, NV23) chỉ trúng nhờ biến cố biên giới.
- Không nhóm luận đơn lẻ nào đạt p < 0,05 (0,15–0,19); cửa sổ trung vị ba nhóm mới đạt. Tín hiệu nằm ở phần đồng thuận giữa ba nhóm hơn là ở từng nhóm.
- Dịch cửa sổ +2 năm làm mất ý nghĩa (p = 0,1409); dịch −2 năm giữ được (p = 0,0440). Cửa sổ có độ nhạy vị trí rõ.
- Nền chéo 22,8% cao hơn J0117 (10,5%) vì mẫu J0132 có mật độ biến cố cao hơn (75 biến cố/30 người, trung vị 2 biến cố/người; J0117 có 11/27 người không biến cố định năm được, J0132 chỉ 3/30).

## Tham khảo U1/U4 (không đổi tiêu chí)

| Mệnh đề | Trúng | Nền chéo | p |
|---|---|---|---|
| U1 tuổi mất | 6/30 = 20,0% | 12,9% | 0,1568 |
| U4 đỉnh nghề | 3/30 = 10,0% | 19,7% | 0,9640 |
| U4 mốc đỉnh thay thế | 3/24 = 12,5% | 17,9% | 0,8801 |

U1 không vượt hoán vị (J0117: U1 7,4%, p = 0,94 — quy tắc tuổi mất vẫn không dùng được). U4 dưới nền chéo: quy tắc đỉnh nghề theo đại vận không mang thông tin trên mẫu này, trái ngược J0117 (U4 25,9%, p = 0,25, cũng không đạt).

## Gộp với J0117 (phân tích phụ, 57 người)

| Phân tích gộp | Trúng | Nền chéo | p |
|---|---|---|---|
| U2 gộp | 20/57 = 35,1% | 17,0% | 0,0010 |
| U2 gộp loại biên giới | 14/57 = 24,6% | 13,6% | 0,0060 |

Số liệu J0117 trong phân tích gộp tái lập đúng từ file đã nộp (9/27, nền chéo 74/702 = 10,5%; loại biên giới 7/27). Gộp hai mẫu độc lập, U2 vượt hoán vị kể cả khi loại biến cố biên giới.

## Kết luận thẳng

Theo tiêu chí chốt trước, **U2 lặp lại được trên mẫu mới: vượt nền**. Nhưng bằng chứng còn mỏng: kết quả chính phụ thuộc biến cố biên giới và cửa sổ đồng thuận ba nhóm; từng nhóm luận và độ nhạy loại biên giới trên riêng J0132 đều không đạt. Điểm mạnh nhất là tính nhất quán hai mẫu độc lập (gộp p = 0,0010; gộp loại biên giới p = 0,0060). G1: thành phần U2 nay có hai lần tiền cứu vượt nền chéo và hoán vị; các thành phần còn lại (U1, U4, câu hỏi nhị phân cố định, chỉ số đảng thế tĩnh) đều không. U2 là ứng viên duy nhất đáng đưa vào một kiểm chứng khẳng định mẫu lớn hơn với định nghĩa biến cố chặt hơn.
