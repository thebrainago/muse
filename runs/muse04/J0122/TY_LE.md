# TY_LE — J0122 Kỳ Môn nghiệm lý sự kiện có đối chứng (mở rộng J0112)

## 0. Kết luận thẳng

**Không vượt tỷ lệ nền.** Trên mẫu đăng ký trước gồm 40 thời điểm sự kiện và 40 thời điểm đối chứng, rubric hung đã chốt trước cho kết quả:

| Cách định cục | TB sự kiện | TB đối chứng | Chênh | AUC | p hoán vị | Kết luận |
|---|---:|---:|---:|---:|---:|---|
| Sách bổ (拆补) | 1,70 | 1,65 | +0,05 | 0,527 | 0,456 | Ở nền |
| Siêu thần tiếp khí (xấp xỉ) | 1,575 | 1,65 | −0,075 | 0,473 | 0,656 | Dưới nền, không ý nghĩa |

- AUC 0,5 là mức đoán ngẫu nhiên khi xếp hạng một bàn sự kiện so với một bàn đối chứng.
- Sách bổ chỉ nhỉnh hơn nền 0,027 đơn vị AUC; chênh trung bình chỉ 0,05 điểm trên thang hung.
- Siêu thần đi ngược hướng kỳ vọng, AUC dưới 0,5, nhưng p lớn nên không kết luận ngược có ý nghĩa.
- Cả hai p hoán vị đều xa ngưỡng thông dụng 0,05; dữ kiện tương thích với giả thuyết không phân biệt.
- Không đổi rubric, không đổi ngưỡng, không chọn cách định cục sau khi mở nhãn để cứu kết quả.

## 1. Đăng ký trước và tính nguyên vẹn

- Commit đăng ký trước DANG_KY_TRUOC.md: `d6abb10344924073942dfc428e3622d9e47a35ce`.
- Commit điểm trước DIEM_TRUOC.csv: `1885093f1af72b783206a2f1ae28a87bbcc047ba`.
- SHA-256 của file điểm trước: `f8101d7cec35633aee2e57f7f637ad3657958a503939d3056def482129eaa713`.
- Rubric, ngưỡng và hai cách định cục được chốt trong đăng ký trước khi đối chiếu nhãn.
- Điểm từng bàn nằm trong DIEM_TRUOC.csv; file này chỉ tổng hợp, không chấm lại theo cảm tính.
- Thuật ngữ Tượng pháp và đảng thế dùng để đọc cấu hình, không thay thế phép kiểm thống kê.
- Nếu một bàn đọc đảng thế nghe rất hung nhưng điểm rubric thấp, vẫn giữ điểm đã đăng ký.
- Ngược lại, bàn đối chứng điểm cao không bị loại vì lý do hậu nghiệm.

## 2. Thiết kế và tỷ lệ nền

- Nhóm sự kiện: 40 thời điểm công khai có giờ.
- Nhóm đối chứng: 40 thời điểm cùng nơi, cùng giờ, ngày lệch theo seed cố định.
- Tỷ lệ nền của nhãn trong toàn mẫu là 40/80 = 50%.
- Một bộ phân loại luôn đoán sự kiện sẽ đúng 50% nhãn nhưng không có khả năng phân biệt.
- Một bộ phân loại luôn đoán đối chứng cũng đúng 50% nhãn.
- Vì vậy độ đúng thô quanh 50% không phải bằng chứng; phải xét AUC, chênh điểm và hoán vị.
- Hoán vị nhãn giữ nguyên phân bố điểm, chỉ phá liên hệ điểm–nhãn, nên kiểm đúng câu hỏi phân biệt.
- p = 0,456 của sách bổ nghĩa là chênh quan sát rất thường gặp khi nhãn bị xáo trộn.
- p = 0,656 của siêu thần còn thường gặp hơn theo hướng kiểm một phía đã đăng ký.

## 3. Phân bố điểm sách bổ

| Điểm | Sự kiện | Đối chứng | Nhận xét |
|---:|---:|---:|---|
| 0 | 5 | 6 | Gần như bằng nhau |
| 1 | 12 | 14 | Đối chứng nhiều hơn |
| 2 | 13 | 11 | Sự kiện nhiều hơn nhẹ |
| 3 | 10 | 6 | Sự kiện nhiều hơn |
| 4 | 0 | 3 | Chỉ đối chứng đạt điểm cao nhất |
| Tổng | 40 | 40 | Tổng điểm 68 so 66 |

- Toàn bộ chênh sách bổ chỉ là 2 điểm dấu hiệu trên 80 bàn.
- Năm sự kiện điểm 0 cho thấy rubric bỏ sót sự kiện thật.
- Ba đối chứng điểm 4 cho thấy dấu hiệu hung xuất hiện cả khi không có sự kiện ghi nhận.
- Phân bố hai nhóm chồng lấp gần như hoàn toàn; không có vùng điểm tách sạch.
- Đọc đảng thế từng bàn có thể kể chuyện khớp sau việc, nhưng phân bố tổng không ủng hộ phân biệt.

## 4. Phân bố điểm siêu thần tiếp khí (xấp xỉ)

| Điểm | Sự kiện | Đối chứng | Nhận xét |
|---:|---:|---:|---|
| 0 | 5 | 6 | Gần bằng |
| 1 | 19 | 13 | Sự kiện dồn ở điểm thấp |
| 2 | 6 | 12 | Đối chứng nhiều hơn |
| 3 | 8 | 7 | Gần bằng |
| 4 | 2 | 2 | Bằng nhau |
| Tổng | 40 | 40 | Tổng điểm 63 so 66 |

- Siêu thần cho tổng điểm sự kiện thấp hơn đối chứng 3 điểm.
- AUC 0,473 nằm dưới nền; không diễn giải thành khả năng dự báo ngược vì p = 0,656.
- Cách siêu thần trong đề là xấp xỉ đã ghi trong đăng ký, không phải mọi biến thể truyền thống.
- Kết luận chỉ áp cho cách triển khai đã chốt, không phán quyết mọi trường phái Kỳ Môn.

## 5. Ngưỡng cắt đã ghi

Ngưỡng nhận định ghi trong đăng ký trước được áp nguyên vẹn; bảng dưới chỉ cho thấy hệ quả vận hành của các ngưỡng nguyên trên điểm rubric, không chọn ngưỡng tối ưu hậu nghiệm.

### 5.1 Sách bổ

| Ngưỡng báo hung | Bắt sự kiện | Báo động giả | Độ nhạy | Tỷ lệ giả dương | Tỷ lệ sự kiện trong nhóm báo |
|---|---:|---:|---:|---:|---:|
| Điểm ≥ 1 | 35/40 | 34/40 | 87,5% | 85,0% | 35/69 = 50,7% |
| Điểm ≥ 2 | 23/40 | 20/40 | 57,5% | 50,0% | 23/43 = 53,5% |
| Điểm ≥ 3 | 10/40 | 9/40 | 25,0% | 22,5% | 10/19 = 52,6% |

- Mọi ngưỡng đều cho tỷ lệ sự kiện trong nhóm báo quanh nền 50%.
- Ngưỡng ≥2 nhỉnh nhất cũng chỉ 53,5%, tương ứng chênh rất nhỏ và không ý nghĩa.
- Hạ ngưỡng bắt thêm sự kiện nhưng kéo theo gần như cùng số báo động giả.
- Nâng ngưỡng giảm báo động giả nhưng bỏ sót phần lớn sự kiện.

### 5.2 Siêu thần tiếp khí (xấp xỉ)

| Ngưỡng báo hung | Bắt sự kiện | Báo động giả | Độ nhạy | Tỷ lệ giả dương | Tỷ lệ sự kiện trong nhóm báo |
|---|---:|---:|---:|---:|---:|
| Điểm ≥ 1 | 35/40 | 34/40 | 87,5% | 85,0% | 35/69 = 50,7% |
| Điểm ≥ 2 | 16/40 | 21/40 | 40,0% | 52,5% | 16/37 = 43,2% |
| Điểm ≥ 3 | 10/40 | 9/40 | 25,0% | 22,5% | 10/19 = 52,6% |

- Ở ngưỡng ≥2, nhóm báo của siêu thần chứa ít sự kiện hơn nền.
- Không có ngưỡng nguyên nào biến rubric thành bộ lọc dùng được trên mẫu này.
- Chọn ngưỡng sau khi xem bảng sẽ là tối ưu hậu nghiệm và bị cấm bởi đăng ký trước.

## 6. So sánh cặp sự kiện–đối chứng (sách bổ)

| Mã sự kiện | Điểm sự kiện | Mã đối chứng | Điểm đối chứng | Chênh cặp |
|---|---:|---|---:|---:|
| E01 | 3 | C01 | 3 | +0 |
| E02 | 1 | C02 | 1 | +0 |
| E03 | 1 | C03 | 1 | +0 |
| E04 | 3 | C04 | 2 | +1 |
| E05 | 1 | C05 | 1 | +0 |
| E06 | 1 | C06 | 2 | -1 |
| E07 | 2 | C07 | 2 | +0 |
| E08 | 2 | C08 | 3 | -1 |
| E09 | 0 | C09 | 1 | -1 |
| E10 | 2 | C10 | 1 | +1 |
| E11 | 1 | C11 | 3 | -2 |
| E12 | 2 | C12 | 2 | +0 |
| E13 | 3 | C13 | 1 | +2 |
| E14 | 2 | C14 | 1 | +1 |
| E15 | 2 | C15 | 3 | -1 |
| E16 | 3 | C16 | 0 | +3 |
| E17 | 2 | C17 | 0 | +2 |
| E18 | 2 | C18 | 1 | +1 |
| E19 | 2 | C19 | 4 | -2 |
| E20 | 3 | C20 | 1 | +2 |
| E21 | 0 | C21 | 0 | +0 |
| E22 | 2 | C22 | 0 | +2 |
| E23 | 2 | C23 | 4 | -2 |
| E24 | 3 | C24 | 2 | +1 |
| E25 | 1 | C25 | 2 | -1 |
| E26 | 1 | C26 | 1 | +0 |
| E27 | 2 | C27 | 1 | +1 |
| E28 | 1 | C28 | 4 | -3 |
| E29 | 1 | C29 | 0 | +1 |
| E30 | 0 | C30 | 3 | -3 |
| E31 | 3 | C31 | 2 | +1 |
| E32 | 0 | C32 | 3 | -3 |
| E33 | 3 | C33 | 1 | +2 |
| E34 | 3 | C34 | 2 | +1 |
| E35 | 0 | C35 | 2 | -2 |
| E36 | 3 | C36 | 1 | +2 |
| E37 | 1 | C37 | 0 | +1 |
| E38 | 2 | C38 | 1 | +1 |
| E39 | 1 | C39 | 2 | -1 |
| E40 | 1 | C40 | 2 | -1 |

- Cặp sự kiện cao hơn đối chứng: 18/40 cặp.
- Cặp bằng điểm: 8/40 cặp.
- Cặp sự kiện thấp hơn đối chứng: 14/40 cặp.
- Ưu thế 18 so 14 cặp là chênh nhỏ, phù hợp AUC 0,527 và p 0,456.
- Không có tính nhất quán kiểu hầu hết sự kiện đều hung hơn đối chứng của chính nó.

## 7. So sánh cặp (siêu thần xấp xỉ)

| Mã sự kiện | Điểm sự kiện | Mã đối chứng | Điểm đối chứng | Chênh cặp |
|---|---:|---|---:|---:|
| E01 | 1 | C01 | 3 | -2 |
| E02 | 1 | C02 | 0 | +1 |
| E03 | 1 | C03 | 0 | +1 |
| E04 | 1 | C04 | 1 | +0 |
| E05 | 1 | C05 | 1 | +0 |
| E06 | 1 | C06 | 2 | -1 |
| E07 | 1 | C07 | 2 | -1 |
| E08 | 1 | C08 | 1 | +0 |
| E09 | 3 | C09 | 1 | +2 |
| E10 | 1 | C10 | 2 | -1 |
| E11 | 1 | C11 | 1 | +0 |
| E12 | 1 | C12 | 2 | -1 |
| E13 | 0 | C13 | 1 | -1 |
| E14 | 2 | C14 | 0 | +2 |
| E15 | 3 | C15 | 1 | +2 |
| E16 | 3 | C16 | 1 | +2 |
| E17 | 3 | C17 | 4 | -1 |
| E18 | 0 | C18 | 1 | -1 |
| E19 | 1 | C19 | 4 | -3 |
| E20 | 3 | C20 | 3 | +0 |
| E21 | 1 | C21 | 0 | +1 |
| E22 | 3 | C22 | 2 | +1 |
| E23 | 2 | C23 | 3 | -1 |
| E24 | 2 | C24 | 1 | +1 |
| E25 | 1 | C25 | 2 | -1 |
| E26 | 2 | C26 | 1 | +1 |
| E27 | 2 | C27 | 1 | +1 |
| E28 | 4 | C28 | 2 | +2 |
| E29 | 1 | C29 | 0 | +1 |
| E30 | 0 | C30 | 3 | -3 |
| E31 | 4 | C31 | 2 | +2 |
| E32 | 0 | C32 | 3 | -3 |
| E33 | 1 | C33 | 2 | -1 |
| E34 | 3 | C34 | 2 | +1 |
| E35 | 0 | C35 | 2 | -2 |
| E36 | 3 | C36 | 2 | +1 |
| E37 | 1 | C37 | 3 | -2 |
| E38 | 2 | C38 | 1 | +1 |
| E39 | 1 | C39 | 3 | -2 |
| E40 | 1 | C40 | 0 | +1 |

- Bảng cặp siêu thần cho thấy nhiều cặp đảo chiều so với sách bổ vì cục khác nhau.
- Hai cách định cục khác cục ở phần lớn thời điểm; không gộp điểm hai cách thành một.
- Nếu chỉ báo cáo cách cho số đẹp hơn sau mở nhãn, đó là chọn lọc kết quả.

## 8. Đọc theo Tượng pháp và đảng thế — giới hạn

- Đảng thế giúp mô tả vì sao một cấu hình được kỳ vọng hung: cửa, sao, thần, can cùng phe hay phản ý tứ.
- Nhưng kiểm định hỏi cấu hình đó có xuất hiện thường hơn ở sự kiện thật hay không.
- Mẫu này trả lời: không thường hơn ở mức vượt nền có ý nghĩa.
- Một vài bàn sự kiện điểm cao là ví dụ khớp, không phải tỷ lệ.
- Một vài bàn đối chứng điểm cao là phản ví dụ, phải giữ trong mẫu số.
- Biến thể cùng cấu hình khác kết quả được trình ở BANG_BIEN_THE.md; biến thể không cứu AUC tổng.
- Không dùng kết quả này để cảnh báo an toàn, điều tra, y tế hay quyết định rủi ro cho người thật.

## 9. Độ nhạy và cỡ mẫu

- Chênh sách bổ chỉ 2 điểm tổng; đổi điểm một vài bàn biên có thể đưa AUC qua lại quanh 0,5.
- Giờ sự kiện xấp xỉ và lệch một thời thần có thể đổi bàn; vì vậy kết quả mong manh.
- Muốn phát hiện AUC thật quanh 0,60 cần mẫu lớn hơn nhiều và rubric đóng băng từ đầu.
- Muốn khẳng định AUC 0,527 là tín hiệu thật cần lặp lại độc lập, không mở rộng diễn giải trên cùng dữ kiện.
- Đối chứng không ghi sự kiện không bảo đảm tuyệt đối không có sự cố nhỏ không được báo cáo.
- Sai lệch chọn sự kiện nổi tiếng vẫn còn: mẫu sự kiện không phải mọi thời điểm trong đời sống.

## 10. Câu kết luận chuẩn để trích

- Trên 40 sự kiện và 40 đối chứng đăng ký trước, sách bổ AUC 0,527, p hoán vị 0,456.
- Siêu thần xấp xỉ AUC 0,473, p hoán vị 0,656.
- Cả hai cách đều không phân biệt sự kiện với đối chứng vượt tỷ lệ nền có ý nghĩa.
- Mọi trích dẫn phải kèm ba nhãn: rubric cơ học đã chốt, đối chứng cùng nơi/giờ, siêu thần là xấp xỉ triển khai.
