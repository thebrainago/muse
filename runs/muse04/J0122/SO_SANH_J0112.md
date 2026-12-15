# SO_SANH_J0112 — J0122 so với J0112

## 0. Kết luận thẳng

**Mở rộng mẫu làm tín hiệu nhỉnh của J0112 biến mất; kết luận chung vẫn là không vượt tỷ lệ nền.**

| Đề | Mẫu | Cách | TB sự kiện | TB đối chứng | AUC | p hoán vị |
|---|---|---|---:|---:|---:|---:|
| J0112 | 20 + 20 | Sách bổ | 1,95 | 1,60 | 0,599 | 0,177 |
| J0112 | 20 + 20 | Siêu thần xấp xỉ | 1,30 | 1,40 | 0,480 | 0,664 |
| J0122 | 40 + 40 | Sách bổ | 1,70 | 1,65 | 0,527 | 0,456 |
| J0122 | 40 + 40 | Siêu thần xấp xỉ | 1,575 | 1,65 | 0,473 | 0,656 |

- J0112 sách bổ nhỉnh hướng nhưng chưa ý nghĩa (p = 0,177).
- J0122 với mẫu gấp đôi đưa AUC sách bổ từ 0,599 xuống 0,527, sát nền 0,5.
- Siêu thần ở cả hai đề đều quanh hoặc dưới nền.
- Đây là mẫu hình điển hình của nhiễu mẫu nhỏ: ước lượng ban đầu lạc quan, mở rộng thì co về nền.

## 1. Đăng ký trước của J0122

- Commit đăng ký trước: `d6abb10344924073942dfc428e3622d9e47a35ce`.
- Commit điểm trước: `1885093f1af72b783206a2f1ae28a87bbcc047ba`.
- SHA-256 DIEM_TRUOC.csv: `f8101d7cec35633aee2e57f7f637ad3657958a503939d3056def482129eaa713`.
- J0122 chốt rubric và ngưỡng trước đối chiếu, nên so sánh không bị sửa rubric theo kết quả J0112.
- Điểm J0112 giữ nguyên như đã nộp; không chấm lại J0112 bằng rubric mới để làm đẹp gộp mẫu.

## 2. Gộp phụ hai đề (chỉ tham khảo)

Gộp phụ chỉ cộng tổng điểm đã công bố, không thay thế kiểm định đăng ký trước của từng đề.

### 2.1 Sách bổ

- Sự kiện: J0112 tổng 39 điểm/20 bàn; J0122 tổng 68 điểm/40 bàn.
- Gộp sự kiện: (39 + 68)/60 = 107/60 = 1,783 điểm/bàn.
- Đối chứng: J0112 tổng 32 điểm/20 bàn; J0122 tổng 66 điểm/40 bàn.
- Gộp đối chứng: (32 + 66)/60 = 98/60 = 1,633 điểm/bàn.
- Chênh gộp sách bổ: +0,150 điểm/bàn, nhỏ hơn chênh J0112 (+0,35) và lớn hơn J0122 (+0,05).
- Chênh gộp bị kéo bởi mẫu nhỏ J0112; không báo cáo như bằng chứng độc lập mới.

### 2.2 Siêu thần tiếp khí (xấp xỉ)

- Sự kiện: J0112 tổng 26/20; J0122 tổng 63/40; gộp 89/60 = 1,483.
- Đối chứng: J0112 tổng 28/20; J0122 tổng 66/40; gộp 94/60 = 1,567.
- Chênh gộp siêu thần: −0,083 điểm/bàn, vẫn ngược hướng kỳ vọng.
- Hai đề nhất quán ở điểm siêu thần không phân biệt được sự kiện.

## 3. Vì sao AUC co về nền

- Mẫu J0112 chỉ 20 cặp; vài bàn điểm cao ở sự kiện và thấp ở đối chứng đủ nâng AUC lên 0,599.
- Khi thêm 40 cặp mới, phân bố điểm hai nhóm chồng lấp mạnh hơn.
- Sự kiện điểm 0 vẫn xuất hiện; đối chứng điểm 3–4 vẫn xuất hiện.
- Rubric đếm dấu hiệu hung phổ biến trong bàn Kỳ Môn, nên đối chứng cũng thường có dấu hiệu.
- Đảng thế đọc từng bàn dễ tạo cảm giác khớp, nhưng tần suất tổng không tách nhóm.
- Đây là lý do đề yêu cầu đối chứng và hoán vị thay vì chỉ sưu tầm ca khớp.

## 4. So sánh phân bố

| Đề/cách | Sự kiện điểm 0 | Đối chứng điểm 0 | Sự kiện ≥3 | Đối chứng ≥3 |
|---|---:|---:|---:|---:|
| J0122 sách bổ | 5/40 | 6/40 | 10/40 | 9/40 |
| J0122 siêu thần | 5/40 | 6/40 | 10/40 | 9/40 |

- Ở J0122, đuôi điểm cao gần như bằng nhau giữa hai nhóm ở cả hai cách.
- Khác biệt nằm chủ yếu ở điểm 1–2, vùng chồng lấp nhất.
- Một rubric phân biệt tốt phải làm đuôi hung giàu sự kiện rõ rệt; điều đó không xảy ra.

## 5. Hai cách định cục qua hai đề

- J0112: hai cách khác cục 26/40 thời điểm.
- J0122: hai cách vẫn khác cục ở phần lớn thời điểm, nên điểm hai cách không thay thế nhau.
- Sách bổ luôn nhỉnh hơn siêu thần về AUC trong hai đề, nhưng cả hai đều không ý nghĩa.
- Không kết luận sách bổ đúng và siêu thần sai; chênh giữa hai cách cũng chưa được kiểm như giả thuyết chính.
- Siêu thần triển khai là xấp xỉ đã ghi; kết luận giới hạn ở triển khai đó.
- Muốn so hai trường phái công bằng cần đăng ký cách lập cục đầy đủ, gồm nhuận cục, trước khi chấm.

## 6. Ngưỡng qua hai đề

- J0112 ngưỡng sách bổ ≥2 bắt 70% sự kiện, báo động giả 45%, nhóm báo chứa 60,9% sự kiện.
- J0122 ngưỡng ≥2 bắt 57,5% sự kiện, báo động giả 50%, nhóm báo chứa 53,5% sự kiện.
- Hiệu năng ngưỡng co về nền cùng chiều với AUC.
- Ngưỡng chọn hậu nghiệm ở J0112 không giữ được hiệu năng ở J0122.
- Đây là bằng chứng thực nghiệm trong kho rằng tối ưu ngưỡng trên mẫu nhỏ gây lạc quan.

## 7. Bảng cặp J0122 sách bổ để đối chiếu J0112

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

- J0122 sách bổ: sự kiện thắng cặp 18, hòa 8, thua 14.
- Tỷ lệ thắng cặp chỉ nhỉnh nhẹ; không giống một quy luật phân biệt ổn định.
- Đặt cạnh J0112, ưu thế cặp không nhân lên theo cỡ mẫu.

## 8. Điều gì sẽ thay đổi kết luận

- Mẫu mới độc lập, đăng ký trước, AUC vượt nền với p hoán vị nhỏ và khoảng tin cậy không chứa 0,5.
- Rubric đóng băng trước, không sửa sau khi thấy ca sai.
- Đối chứng lấy từ cùng phân bố thời điểm/nơi chốn, tránh chọn đối chứng quá yên bình.
- Giờ sự kiện kiểm từ nguồn gốc, phân tích độ nhạy ±1 thời thần báo cáo đầy đủ.
- Hai cách định cục triển khai đầy đủ và so sánh bằng kiểm định cặp đã đăng ký.
- Lặp lại ở loại sự kiện khác nhau mà không chọn loại cho kết quả đẹp nhất.

## 9. Giới hạn so sánh

- J0112 và J0122 khác tập sự kiện; gộp phụ không phải một thí nghiệm duy nhất đăng ký từ đầu.
- Rubric cơ học chỉ là một cách lượng hóa Tượng pháp; luận sư người có thể dùng đảng thế tinh vi hơn.
- Nhưng luận tinh vi hơn cũng phải đăng ký trước và chấm mù mới kiểm được.
- Kết quả âm tính này bác bỏ rubric cụ thể trên mẫu cụ thể, không bác bỏ mọi cách luận Kỳ Môn.
- Đồng thời, kết quả âm tính cấm dùng các ca khớp chọn lọc trong kho làm bằng chứng hiệu lực.

## 10. Câu kết luận chuẩn

- J0112 sách bổ AUC 0,599, p = 0,177: nhỉnh hướng, chưa ý nghĩa.
- J0122 sách bổ AUC 0,527, p = 0,456: ở nền.
- Gộp phụ sách bổ TB sự kiện 1,783 so đối chứng 1,633; chênh nhỏ, không phải kiểm định độc lập.
- Siêu thần xấp xỉ ở cả hai đề quanh/dưới nền.
- **Kết luận chung: chưa có bằng chứng rubric Kỳ Môn đã chốt phân biệt sự kiện với đối chứng vượt tỷ lệ nền.**
