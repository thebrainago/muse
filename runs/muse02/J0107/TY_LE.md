# J0107 — Tỷ lệ trúng, tỷ lệ nền và phép hoán vị

Phương pháp: 24 nhân vật × 8 câu nhị phân = 192 nhận định đăng ký trước (NHAN_DINH_TRUOC.csv, mã băm trong NOTES.md); 191 câu chấm được, 1 câu không kiểm được (NV21-Q3, danh tính cha ruột tranh cãi). Tỷ lệ nền của một câu = max(p, 1−p) với p là tỷ lệ đáp án thật CÓ trong mẫu — tức tỷ lệ trúng của chiến lược luôn đoán hướng phổ biến. Phép hoán vị: gán toàn bộ vector nhận định của lá số người này cho tiểu sử người khác, xáo trộn 1000 lần, seed 20261216; phân vị 95% là ngưỡng tỷ lệ trúng của lá số ngẫu nhiên. Kiểm định nhị thức một phía so với nền và với 50%.

## Kết quả tổng thể

- Tỷ lệ trúng của phương pháp: **103/191 = 53.9%**.
- Tỷ lệ nền gộp (luôn đoán hướng phổ biến từng câu): **72.3%**. Chênh lệch: **-18.3 điểm phần trăm**.
- Phép hoán vị lá số: trung bình 53.2%, phân vị 95% 57.6%, p = 0.441.
- **Kết luận: KHÔNG VƯỢT NỀN.** Tỷ lệ trúng của phương pháp thấp hơn tỷ lệ nền gộp và không phân biệt được với lá số xáo trộn (p = 0,44).

## Theo từng câu hỏi

| Câu | Nội dung | n | Trúng | Tỷ lệ trúng | p (thật CÓ) | Nền max(p,1−p) | Chênh vs nền | p nhị thức vs nền | p hoán vị |
|---|---|---|---|---|---|---|---|---|---|
| Q1 | Cưới lần đầu trước 30 tuổi | 24 | 15 | 62.5% | 62.5% | 62.5% | +0.0 | 0.590 | 1.000 |
| Q2 | Từng ly hôn | 24 | 12 | 50.0% | 33.3% | 66.7% | -16.7 | 0.972 | 0.158 |
| Q3 | Cha mất trước khi mệnh chủ 20 tuổi | 23 | 9 | 39.1% | 21.7% | 78.3% | -39.1 | 1.000 | 0.601 |
| Q4 | Mẹ mất trước khi mệnh chủ 20 tuổi | 24 | 15 | 62.5% | 16.7% | 83.3% | -20.8 | 0.997 | 0.779 |
| Q5 | Mất trước 60 tuổi | 24 | 13 | 54.2% | 45.8% | 54.2% | -0.0 | 0.583 | 0.628 |
| Q6 | Thọ từ 80 tuổi | 24 | 10 | 41.7% | 20.8% | 79.2% | -37.5 | 1.000 | 0.742 |
| Q7 | Lãnh đạo tối cao cấp quốc gia | 24 | 17 | 70.8% | 16.7% | 83.3% | -12.5 | 0.965 | 0.656 |
| Q8 | Nghề văn hóa–nghệ thuật–khoa học | 24 | 12 | 50.0% | 70.8% | 70.8% | -20.8 | 0.991 | 0.941 |

Không câu nào vượt nền của chính nó. Ba mẫu lệch lớn nhất:

- Q3 (cha mất sớm): phương pháp trúng 39,1% so với nền 78,3%. Người luận đoán CÓ ở 18/24 ca trong khi thật chỉ 5/23 ca cha mất trước tuổi 20 — quy tắc lục thân đọc quá tay dấu hiệu Tài bị chế/xung thành cha mất sớm.
- Q6 (thọ 80+): trúng 41,7% so với nền 79,2%. Nhận định CÓ 15/24, thật chỉ 5/24 thọ từ 80 — luận đoán lạc quan hệ thống về thọ nguyên.
- Q1 (cưới trước 30): cả 24 nhận định đều CÓ nên tỷ lệ trúng 62,5% bằng đúng nền; câu này không có thông tin phân biệt trong mẫu vì người luận không phân hóa được cửa sổ cưới.

Q7 (lãnh đạo quốc gia) trúng 70,8% so với nền 83,3%: nhận định bỏ sót 3 trong 4 lãnh đạo quốc gia thật ở nhóm luận B/C (NV11, NV15, NV16 đều đoán KHONG) và đoán CÓ thừa ở nhóm A (NV03, NV05, NV06, NV08 không phải lãnh đạo quốc gia).

## Theo nhóm giờ sinh và giới

| Nhóm | Số người | n câu | Trúng | Tỷ lệ | Nền gộp | Hoán vị TB | Hoán vị p95 | p hoán vị |
|---|---|---|---|---|---|---|---|---|
| Giờ chắc (4 trụ) | 16 | 128 | 69 | 53.9% | 69.5% | 55.1% | 61.7% | 0.692 |
| Giờ chưa chắc/không giờ (3 trụ) | 8 | 63 | 34 | 54.0% | 77.8% | 49.2% | 57.1% | 0.227 |
| Nữ | 12 | 95 | 53 | 55.8% | 69.5% | 58.1% | 64.2% | 0.798 |
| Nam | 12 | 96 | 50 | 52.1% | 75.0% | 51.2% | 58.3% | 0.521 |

Nhóm giờ chắc (53,9%) và nhóm 3 trụ (54,0%) cho tỷ lệ gần như nhau và cả hai đều dưới nền của nhóm mình; dữ kiện giờ trong mẫu này không nâng tỷ lệ trúng nhị phân. Nhóm nữ 55,8% và nhóm nam 52,1% cũng đều dưới nền.

## Đọc kết quả cho đúng

Tỷ lệ 53,9% nghe như trên mức ngẫu nhiên 50%, nhưng nền đúng để so không phải 50%: các câu hỏi trong mẫu lệch mạnh về một hướng (chẳng hạn 83,3% không mất mẹ trước 20 tuổi), nên đoán hướng phổ biến đạt 72,3% mà không cần lá số. Phép hoán vị cho thấy gán lá số của người khác vào tiểu sử vẫn trúng 53,2% trung bình — phần lớn số trúng của phương pháp đến từ phân bố đáp án của bộ câu hỏi, không từ tương ứng lá số–tiểu sử. Với n = 191 câu, chênh lệch cần thiết để vượt phân vị 95% của hoán vị là đạt trên 57,6%; phương pháp đạt 53,9%.

Giới hạn: mẫu 24 người nổi tiếng đã mất, thiên lệch về văn hóa–nghệ thuật (Q8 thật CÓ 70,8%) và về người có tiểu sử đầy đủ; kết luận không vượt nền áp dụng cho bộ câu hỏi và cách luận này trên mẫu này, không tự động áp dụng cho mọi cách luận Manh Phái hay mọi quần thể. Muốn kết luận mạnh hơn cần mẫu lớn hơn, câu hỏi cân bằng hai hướng hơn, và người luận độc lập lặp lại.
