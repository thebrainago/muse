# J0108 — Tỷ lệ nền, phép hoán vị và so sánh (J0084 + J0085 + nhóm đối chứng)

## 1. Cách tính nền cho mệnh đề khẳng định

Nhận định gốc của J0084/J0085 là mệnh đề khẳng định riêng từng người ("mất trong cửa sổ tuổi 51–60"), không phải câu hỏi chung. Với dạng này có ba mốc so sánh:

- **Nền mệnh đề (nền chéo)**: tỷ lệ mệnh đề cùng loại đúng khi chấm trên tiểu sử của người khác trong mẫu gộp. Đây là mốc chính vì nó trả lời đúng câu hỏi: mệnh đề loại này đúng bao nhiêu phần trăm với một người bất kỳ trong mẫu.
- **Nền max(p, 1−p)** theo đúng chữ đề bài, với p là tỷ lệ mệnh đề đúng trên mẫu gộp: mốc này suy biến với mệnh đề khẳng định — khi tỷ lệ trúng trên 50%, nền bằng chính tỷ lệ trúng của từng loại câu, vì chiến lược "luôn khẳng định hướng đa số" không tồn tại cho mệnh đề riêng từng người (không thể lật mệnh đề sau khi biết kết quả). Vẫn ghi để đối chiếu, không dùng làm mốc chính.
- **Nền 50%** và **phép hoán vị** (xáo trộn bộ mệnh đề giữa các nhân vật 1000 lần, seed 20261216; phân vị 95% là ngưỡng của lá số ngẫu nhiên).

## 2. Kết quả gộp và từng bộ ca

| Mẫu | Mệnh đề chấm được | Trúng nhị phân | Tỷ lệ | Nền chéo (hoán vị TB) | Hoán vị p95 | p hoán vị | Nền max(p,1−p) gộp |
|---|---|---|---|---|---|---|---|
| J0084 (luận đoán mù, 75 mệnh đề) | 74 | 49 | 66,2% | 46,9% | 54,1% | 0,001 | 77,0% |
| J0085 (hồi tố, 95 mệnh đề) | 84 | 72 | 85,7% | 54,2% | 62,7% | 0,001 | 85,7% |
| Gộp J0084+J0085 | 158 | 121 | 76,6% | 48,3% | 53,8% | 0,001 | 77,8% |

12 mệnh đề không chấm chéo được (kieu khac — tính cách thuần túy — và trường sự kiện thiếu dữ kiện), loại khỏi mẫu số; chi tiết trong ANH_XA_NHAN_DINH.csv.

Đọc hai bộ ca khác nhau căn bản: J0085 là luận hồi tố (người luận biết kết cục trước khi viết), nên tỷ lệ 85,7% và p hoán vị 0,001 chỉ chứng minh mệnh đề gắn đúng người, không chứng minh dự báo. J0084 là luận đoán mù đóng băng trước đối chiếu, nên phép hoán vị của nó mới có giá trị nghiệm lý.

## 3. J0084 theo loại câu: tín hiệu nằm ở ứng kỳ

| Loại câu | n | Trúng | Nền chéo | p nhị thức vs nền chéo |
|---|---|---|---|---|
| THO_CUA_SO (mất trong cửa sổ tuổi) | 13 | 76,9% | 25,6% | 0,0002 |
| BIEN_CO_CUA_SO (biến cố lớn trong cửa sổ) | 17 | 88,2% | 51,6% | 0,0018 |
| HON_NHAN_CUA_SO (cưới trong cửa sổ) | 9 | 77,8% | 45,9% | 0,056 |
| QUAN_CAP | 7 | 100% | 90,8% | 0,51 |
| QUAN_DINH_CUA_SO | 4 | 50,0% | 32,3% | 0,39 |
| NGHE_CHINH | 6 | 50,0% | 36,0% | 0,37 |
| CHA_MAT | 2 | 50,0% | 48,2% | 0,73 |
| TAI_LON | 10 | 30,0% | 44,8% | 0,90 |
| HON_NHAN_BIEN_CO | 6 | 16,7% | 41,4% | 0,96 |

Phân tích độ nhạy: mệnh đề ứng kỳ (THO + BIEN_CO) đạt 25/30 = 83,3% so với hoán vị p95 56,7% (p = 0,001); mệnh đề còn lại đạt 24/44 = 54,5% so với p95 56,8% (p = 0,22) — không phân biệt được với hoán vị. Độ rộng cửa sổ tuổi trung vị 10 năm, trung bình 13 năm; nền chéo đã tính cả độ rộng này. TAI_LON và HON_NHAN_BIEN_CO dưới nền chéo: người luận J0084 khẳng định tài lớn và biến cố hôn nhân quá tay, khớp kết luận gốc của J0084.

## 4. J0085 theo loại câu (chỉ để đối chiếu, không phải bằng chứng dự báo)

| Loại câu | n | Trúng | Nền chéo | p |
|---|---|---|---|---|
| NGHE_CHINH | 17 | 94,1% | 20,1% | <0,0001 |
| THO_CUA_SO | 6 | 100% | 22,8% | 0,0001 |
| BIEN_CO_CUA_SO | 22 | 77,3% | 52,2% | 0,014 |
| TAI_LON | 10 | 80,0% | 49,0% | 0,048 |
| QUAN_DINH_CUA_SO | 16 | 93,8% | 85,1% | 0,29 |
| HON_NHAN_BIEN_CO | 8 | 62,5% | 44,8% | 0,26 |

Nghề và thọ là hai loại mệnh đề hồi tố dễ nhất (nghề của người nổi tiếng là kiến thức phổ thông), nên khoảng cách so với nền chéo ở đây đo độ hồi tố, không đo khả năng luận đoán.

## 5. Nhóm đối chứng và nền theo bộ câu hỏi cố định Q1–Q8

Nhóm đối chứng 12 người ít nổi tiếng (DOI_CHUNG.csv) được luận đoán mù bằng cùng bộ 8 câu nhị phân của J0107, đóng băng trước chấm: trúng 57/95 = 60,0%, nền gộp 78,9%, hoán vị trung bình 59,8%, p95 66,3%, p = 0,55 — không vượt nền, cùng kết luận với J0107 (53,9% so với nền 72,3%, p = 0,44).

Nền từng câu thay đổi mạnh theo quần thể, là lý do tỷ lệ trúng thô không so sánh được giữa các bộ ca:

| Câu | J0107 (24 người nổi tiếng) p / nền | Gộp J0084+J0085 (32 người) p / nền | Đối chứng (12 học giả) p / nền |
|---|---|---|---|
| Q1 cưới trước 30 | 62,5% / 62,5% | 68,8% / 68,8% | 25,0% / 75,0% |
| Q2 từng ly hôn | 33,3% / 66,7% | 40,6% / 59,4% | 0,0% / 100% |
| Q3 cha mất trước 20 | 21,7% / 78,3% | 20,7% / 79,3% | 50,0% / 50,0% |
| Q4 mẹ mất trước 20 | 16,7% / 83,3% | 32,1% / 67,9% | 9,1% / 90,9% |
| Q5 mất trước 60 | 45,8% / 54,2% | 25,8% / 74,2% | 25,0% / 75,0% |
| Q6 thọ từ 80 | 20,8% / 79,2% | 45,2% / 54,8% | 41,7% / 58,3% |
| Q7 lãnh đạo quốc gia | 16,7% / 83,3% | 37,5% / 62,5% | 0,0% / 100% |
| Q8 nghề văn hóa/khoa học | 70,8% / 70,8% | 25,0% / 75,0% | 83,3% / 83,3% |

Nhóm đối chứng không ai ly hôn và không ai lãnh đạo quốc gia (nền 100% cho hướng KHONG), trong khi cha mất sớm đạt 50% (học giả Việt Nam sinh 1905–1927 mất cha sớm vì thời cuộc). Cùng một tỷ lệ trúng 60% ở nhóm đối chứng và 53,9% ở J0107 đều dưới nền của quần thể mình.

## 6. Kết luận cho cổng G1

- J0085 không tính được cho G1: hồi tố, không mù.
- J0084: mệnh đề nhị phân vượt hoán vị (66,2% so với p95 54,1%), nhưng tín hiệu tập trung toàn bộ ở mệnh đề ứng kỳ (cửa sổ tuổi của biến cố và thọ); mệnh đề phi ứng kỳ không vượt hoán vị. Đây là bằng chứng gợi ý cơ chế ứng kỳ theo đại vận có tín hiệu, chưa phải bằng chứng phương pháp tổng thể vượt nền.
- Hai nghiệm lý câu hỏi cố định đăng ký trước (J0107 và nhóm đối chứng J0108) đều không vượt nền và không vượt hoán vị.

**Kết luận: cổng G1 chưa đạt.** Bằng chứng hiện có hỗn hợp: một tín hiệu ứng kỳ trong J0084 cần lặp lại tiền cứu bằng mệnh đề cửa sổ tuổi đăng ký trước trên mẫu mới; các câu hỏi nhị phân cố định về hôn nhân, lục thân, thọ ngưỡng, quan và nghề chưa vượt nền ở bất kỳ quần thể nào đã đo.
