# TY_LE — J0112 tỷ lệ nền, AUC và phép hoán vị

## 0. Kết luận trước

Tỷ lệ nền của mẫu là 50% sự kiện (20 sự kiện thật, 20 đối chứng).
Không cách định cục nào phân biệt vượt nền có ý nghĩa thống kê trong mẫu này.
Sách bổ: AUC 0,599, p hoán vị 0,177 — hơn nền về hướng, chưa đủ chứng cứ.
Siêu thần tiếp khí: AUC 0,480, p hoán vị 0,664 — ở nền, thậm chí ngược chiều rất nhẹ.
Câu trả lời cho câu hỏi vượt nền hay không là: **không, chưa vượt**.

## 1. Tỷ lệ nền là gì trong đề này

- Nền không phải tỷ lệ sự kiện lớn trong đời thực; nền là thiết kế mẫu cân bằng 20/20.
- Nếu chấm ngẫu nhiên, một bàn bốc ra có 50% là sự kiện thật trước khi nhìn điểm.
- AUC nền là 0,50: xếp hạng ngẫu nhiên đúng chiều một nửa số cặp sự kiện–đối chứng.
- Điểm trung bình nền kỳ vọng bằng nhau giữa hai nhóm nếu điểm không mang thông tin.
- Mọi con số phải so với các mốc 50% và 0,50 này, không so với cảm giác ca nổi tiếng thì bàn phải hung.
- Mẫu cân bằng làm tỷ lệ đọc dễ, nhưng không cho tỷ lệ báo động giả trong đời thực nơi sự kiện lớn rất hiếm.

## 2. Số liệu chính

| Cách định cục | TB sự kiện | TB đối chứng | Chênh | AUC | Hơn nền | p hoán vị |
|---|---:|---:|---:|---:|---:|---:|
| Sách bổ | 1,95 | 1,60 | +0,35 | 0,599 | +0,099 | 0,177 |
| Siêu thần | 1,30 | 1,40 | −0,10 | 0,480 | −0,020 | 0,664 |

- Tổng điểm sách bổ: sự kiện 39 điểm, đối chứng 32 điểm trên 20 bàn mỗi nhóm.
- Tổng điểm siêu thần: sự kiện 26 điểm, đối chứng 28 điểm.
- Chênh tổng sách bổ là 7 điểm dấu hiệu trên 40 bàn; đổi vài dấu hiệu ở ca biên là xóa được chênh này.
- Cục hai cách khác nhau ở 26/40 thời điểm (65%), trùng ở 14/40 (35%).

## 3. Đọc AUC bằng cặp

- Có 20 × 20 = 400 cặp sự kiện–đối chứng cho mỗi cách.
- AUC 0,599 của sách bổ tương đương khoảng 240/400 cặp xếp đúng chiều sau khi tính hòa một nửa.
- Nền ngẫu nhiên kỳ vọng 200/400 cặp; sách bổ hơn khoảng 40 cặp.
- AUC 0,480 của siêu thần tương đương khoảng 192/400 cặp, kém nền khoảng 8 cặp.
- Hơn 40 cặp nghe nhiều nhưng với 40 bàn, các cặp không độc lập: một bàn điểm cao thắng nhiều cặp cùng lúc.
- Vì vậy phải dùng phép hoán vị theo bàn, không đếm cặp như 400 quan sát độc lập.

## 4. Phép hoán vị nói gì

- Phép hoán vị xáo nhãn sự kiện/đối chứng giữa 40 bàn, giữ nguyên điểm, tính lại chênh lệch nhiều lần.
- p là tỷ lệ lần xáo cho chênh lệch ít nhất bằng chênh quan sát theo chiều kiểm định.
- Sách bổ p = 0,177: khoảng 17,7% lần xáo nhãn ngẫu nhiên cũng tạo chênh như vậy hoặc hơn.
- Ngưỡng quy ước 0,05 không đạt; cũng không đạt 0,10.
- Siêu thần p = 0,664: hai phần ba lần xáo cho kết quả cực đoan bằng hoặc hơn; hoàn toàn hợp nền.
- Kiểm hai cách song song: cơ hội ít nhất một cách đạt p nhỏ do ngẫu nhiên cao hơn kiểm một cách.
- Nếu hiệu chỉnh hai phép kiểm, ngưỡng cho mỗi cách còn chặt hơn, sách bổ càng xa ý nghĩa.
- p lớn không chứng minh hiệu lực đúng bằng 0; nó nói mẫu này không tách được tín hiệu khỏi nhiễu.

## 5. Tỷ lệ theo ngưỡng cắt

### Sách bổ

| Ngưỡng báo hung | Bắt sự kiện | Báo động đối chứng | Tỷ lệ sự kiện trong nhóm báo | So nền 50% |
|---|---:|---:|---:|---|
| Từ 1 điểm | 17/20 = 85% | 19/20 = 95% | 17/36 = 47,2% | Dưới nền |
| Từ 2 điểm | 14/20 = 70% | 9/20 = 45% | 14/23 = 60,9% | Hơn nền 10,9 điểm |
| Từ 3 điểm | 6/20 = 30% | 4/20 = 20% | 6/10 = 60,0% | Hơn nền 10,0 điểm |
| Từ 4 điểm | 2/20 = 10% | 0/20 = 0% | 2/2 = 100% | Mẫu quá nhỏ |

### Siêu thần tiếp khí

| Ngưỡng báo hung | Bắt sự kiện | Báo động đối chứng | Tỷ lệ sự kiện trong nhóm báo | So nền 50% |
|---|---:|---:|---:|---|
| Từ 1 điểm | 14/20 = 70% | 14/20 = 70% | 14/28 = 50,0% | Bằng nền |
| Từ 2 điểm | 9/20 = 45% | 9/20 = 45% | 9/18 = 50,0% | Bằng nền |
| Từ 3 điểm | 2/20 = 10% | 4/20 = 20% | 2/6 = 33,3% | Dưới nền |
| Từ 4 điểm | 1/20 = 5% | 1/20 = 5% | 1/2 = 50,0% | Bằng nền |

Đọc ngưỡng:

- Ngưỡng tốt nhất của sách bổ nâng tỷ lệ sự kiện từ 50% lên khoảng 61%, đổi lại bỏ sót 30–70% sự kiện.
- Chọn ngưỡng sau khi xem số liệu là tối ưu hậu nghiệm; tỷ lệ 61% này lạc quan hơn hiệu năng trên mẫu mới.
- Siêu thần mọi ngưỡng cho tỷ lệ quanh hoặc dưới nền; không ngưỡng nào dùng được.
- Ngưỡng 4 điểm sách bổ 2/2 không phải bằng chứng: hai ca không lập được tỷ lệ.

## 6. Vì sao điểm cao chưa chắc là phân biệt tốt

- Sách bổ chấm cao hơn siêu thần ở cả hai nhóm: sự kiện 9 thắng, 2 thua; đối chứng 6 thắng, 4 thua.
- Một thang chấm thiên cao sẽ bắt nhiều sự kiện hơn nhưng cũng báo động giả nhiều hơn.
- Phân biệt tốt cần chênh giữa nhóm, không cần mức điểm tuyệt đối cao.
- Đảng thế cụm hung có thể là trục phân biệt thật mà điểm đếm chưa bắt; nhưng đó là giả thuyết mới, cần kiểm riêng.
- Tượng pháp đọc bối cảnh giúp diễn giải ca, không thay phép kiểm nền.

## 7. Độ nhạy ±1 thời thần và tỷ lệ

- Sai giờ ±1 thời thần đổi can giờ và bàn; điểm từng ca có thể đổi, AUC và p đổi theo.
- Chênh sách bổ chỉ 7 điểm tổng; nếu 3–4 ca sự kiện biên mất 1 điểm hoặc đối chứng biên thêm 1 điểm, chênh gần như mất.
- Ngược lại, nếu giờ gốc hệ thống lệch một phía, sửa đúng giờ có thể làm tín hiệu rõ hơn; không biết chiều trước khi kiểm.
- Ca sát ranh tiết khí nhạy nhất với định cục; ca giữa tiết chủ yếu nhạy với can giờ.
- Phân tích độ nhạy đúng cách: lập lại toàn bộ 40 bàn ở −1 và +1 thời thần, tính lại AUC và p, báo cáo cả ba.
- Không được chọn trong ba bàn bàn nào khớp kết quả nhất; chỉ báo cáo khoảng dao động.
- Nếu AUC sách bổ dao động quanh 0,50 khi dịch giờ, kết luận không vượt nền càng chắc.
- Nếu AUC giữ trên 0,60 ở cả ba mốc giờ, tín hiệu đáng kiểm tiếp trên mẫu lớn hơn, vẫn chưa phải khẳng định.

## 8. Cỡ mẫu cần để kết luận

- Với AUC thật quanh 0,60, mẫu 20 + 20 thường thiếu lực; cần cỡ mẫu lớn hơn nhiều lần để p ổn định.
- Tăng mẫu phải giữ quy tắc chọn sự kiện và đối chứng chốt trước, tránh chọn ca bàn đẹp.
- Giờ sự kiện cần nguồn chắc, ghi múi giờ lịch sử; ca giờ mờ tách tầng riêng.
- Thang điểm và ngưỡng cắt chốt trước khi mở nhãn; người chấm mù với nhãn.
- Hai cách định cục báo cáo song song như đề này, không giấu cách thua.
- Cục khác nhau 26/40 cho thấy chọn cách định cục là quyết định lớn; nghiên cứu sau phải chốt một cách chính.

## 9. Câu trích dẫn chuẩn

Trong mẫu cân bằng 20 sự kiện và 20 đối chứng, tỷ lệ nền là 50%.
Định cục sách bổ cho AUC 0,599 với p hoán vị 0,177; siêu thần tiếp khí cho AUC 0,480 với p 0,664.
Cả hai đều không phân biệt vượt nền có ý nghĩa; sách bổ chỉ là tín hiệu yếu cần mẫu lớn hơn.
Mọi trích dẫn bỏ p, bỏ nền 50% hoặc chỉ kể ca khớp đều làm sai kết quả.

## 10. Kết luận tỷ lệ

- Nền: 50% sự kiện, AUC nền 0,50.
- Sách bổ hơn nền 9,9 điểm AUC nhưng p = 0,177, chưa có ý nghĩa.
- Siêu thần kém nền 2,0 điểm AUC, p = 0,664, không phân biệt.
- Cục khác nhau 26/40; hai cách không thay thế nhau.
- **Kết luận thẳng: chưa cách nào vượt nền có ý nghĩa trong mẫu J0112.**

## 11. Bảng đối chiếu nhanh hai cách

| Tiêu chí | Sách bổ | Siêu thần | Đọc thế nào |
|---|---|---|---|
| Điểm TB sự kiện | 1,95 | 1,30 | Sách bổ chấm sự kiện cao hơn |
| Điểm TB đối chứng | 1,60 | 1,40 | Sách bổ cũng chấm đối chứng cao hơn |
| Chênh hai nhóm | +0,35 | −0,10 | Chỉ sách bổ đúng chiều kỳ vọng |
| AUC | 0,599 | 0,480 | Nền là 0,50 |
| p hoán vị | 0,177 | 0,664 | Ngưỡng quy ước 0,05, cả hai không đạt |
| Ngưỡng 2 điểm: bắt sự kiện | 70% | 45% | Sách bổ nhạy hơn |
| Ngưỡng 2 điểm: báo động giả | 45% | 45% | Cùng mức báo động giả |
| Tỷ lệ sự kiện khi báo hung từ 2 | 60,9% | 50,0% | Nền mẫu 50% |
| Kết luận | Tín hiệu yếu | Không tín hiệu | Chưa cách nào vượt nền có ý nghĩa |

## 12. Những cách đọc sai cần tránh

- Đọc AUC 0,599 thành đúng 59,9% ca: sai, AUC là tỷ lệ cặp xếp đúng chiều, không phải độ chính xác từng ca.
- Đọc p = 0,177 thành xác suất hệ sai 17,7%: sai, p tính dưới giả thuyết nền, không phải xác suất giả thuyết.
- Kể vài ca sách bổ điểm 4 mà bỏ đối chứng điểm 3: chọn ca hậu nghiệm.
- Gộp hai cách lấy điểm cao hơn từng ca: phép gộp hậu nghiệm luôn thổi phồng tỷ lệ.
- Đổi ngưỡng cắt tới khi tỷ lệ đẹp: ngưỡng phải chốt trước mẫu kiểm.
- Dịch giờ ±1 thời thần rồi giữ bàn khớp nhất: cùng lỗi chọn hậu nghiệm.
- So tỷ lệ 60,9% trong mẫu cân bằng với đời thực: ngoài mẫu, sự kiện lớn hiếm nên tỷ lệ đúng khi báo động sẽ thấp hơn nhiều.
- Tuyên bố siêu thần bị bác bỏ vĩnh viễn: mẫu nhỏ chỉ nói chưa thấy tín hiệu ở bộ dấu hiệu và mẫu này.
- Tuyên bố sách bổ đã chứng minh: p = 0,177 không cho phép câu đó.

## 13. Việc kiểm tiếp để tỷ lệ có nghĩa

1. Mở rộng mẫu sự kiện và đối chứng theo quy tắc chọn chốt trước.
2. Ưu tiên ca giờ chắc, tách tầng ca giờ mờ và ca sát ranh tiết khí.
3. Chốt một cách định cục chính trước, cách còn lại là phân tích phụ.
4. Chốt thang điểm có xét cụm đảng thế trước khi chấm, nếu muốn kiểm trục đó.
5. Chấm mù, hai người chấm độc lập, báo cáo độ trùng khớp.
6. Báo cáo AUC, p hoán vị, tỷ lệ nền và bảng ngưỡng trong cùng một bảng.
7. Chạy độ nhạy −1, 0, +1 thời thần cho toàn mẫu và báo cáo khoảng AUC.
8. Giữ nguyên ca sai trong bảng; không loại ca vì bàn không khớp chuyện.
