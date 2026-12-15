# J0122 — Bảng biến thể Kỳ Môn: cùng cấu hình, khác kết quả

## 1. Phạm vi và câu hỏi

Tài liệu xét 80 bàn J0122: 40 sự kiện thảm họa, tai nạn hoặc biến cố công khai có giờ,
và 40 đối chứng cùng nơi, cùng giờ địa phương, lệch 30–300 ngày, mỗi sự kiện một đối chứng.
Rubric hung giữ nguyên J0112, đăng ký trước khi mở nhãn, chấm mù theo mã xáo trộn.
Hai cách định cục chấm song song: sách bổ và siêu thần tiếp khí xấp xỉ.
Bảng biến thể dùng bàn sách bổ làm trục chính vì AUC của nó cao hơn;
siêu thần đối chiếu ở mục 6, không chọn lại cách định cục sau khi xem kết quả.
Câu hỏi không phải tìm cấu hình nghe hợp với thảm họa sau khi việc đã xảy ra.
Câu hỏi là cấu hình ấy có tập trung ở nhóm sự kiện và hiếm ở đối chứng hay không.
Nếu cùng đảng thế đứng ở cả hai phía với tần suất gần nhau, ý tứ vẫn đọc được,
nhưng cấu hình không phân biệt được kết quả. Đó là tiêu chuẩn cho mọi mục dưới đây.

## 2. Rubric hung đã đăng ký

- Cộng 1 cho mỗi cung có cửa Tử, Thương hoặc Kinh hội Bạch Hổ, Đằng Xà hoặc Huyền Vũ.
- Cộng 1 nếu thiên bàn Canh đứng ở cung có cửa hung.
- Cộng 1 nếu Thiên Bồng đứng ở cung Tử môn hoặc Thương môn.

Rubric không xét dụng thần theo loại sự việc, nhật can, thời can,
cung của người, xe, tàu hay nhà máy, sinh khắc, vượng suy, không vong hay mã tinh.
Điểm số vì vậy đo mật độ dấu hiệu hung trên toàn bàn, không đo quan hệ ứng sự cụ thể.
Kết luận chỉ áp dụng cho rubric cơ học này, không cho mọi cách luận Kỳ Môn.

## 3. Kết quả tổng

| Cách định cục | Trung bình sự kiện | Trung bình đối chứng | Chênh | AUC | p hoán vị |
|---|---:|---:|---:|---:|---:|
| Sách bổ | 1,70 | 1,65 | +0,05 | 0,527 | 0,456 |
| Siêu thần xấp xỉ | 1,575 | 1,65 | −0,075 | 0,473 | 0,665 |

Nền AUC là 0,5. Sách bổ cao hơn nền 0,027 với p bằng 0,456;
siêu thần xấp xỉ thấp hơn nền 0,027 với p bằng 0,665.
Không cách nào đạt điều kiện vượt nền đã đăng ký: AUC trên 0,5 và p nhỏ hơn 0,05.
Chênh trung bình sách bổ 0,05 điểm tương đương hai điểm cộng thêm rải trên 40 bàn.

Phân bố điểm sách bổ:

| Điểm | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Sự kiện | 5 | 12 | 13 | 10 | 0 |
| Đối chứng | 6 | 14 | 11 | 6 | 3 |

Hai phân bố chồng lấp gần hoàn toàn; cả ba bàn 4 điểm đều là đối chứng.
Ngưỡng từ 3 điểm: 10 sự kiện so với 9 đối chứng. Từ 2 điểm: 23 so với 20.
Từ 1 điểm: 35 so với 34. Không ngưỡng nào tách được hai nhóm,
kể cả chọn ngưỡng sau khi xem dữ liệu.
Theo từng cặp cùng nơi cùng giờ, sách bổ cho 18 cặp sự kiện cao hơn, 8 hòa, 14 thấp hơn;
siêu thần xấp xỉ cho 18 cao hơn, 5 hòa, 17 thấp hơn. Dấu chênh lệch không ổn định.

## 4. Tần suất từng đặc trưng, sách bổ

| Đặc trưng có mặt trên bàn | Sự kiện /40 | Đối chứng /40 | Chênh |
|---|---:|---:|---:|
| Tử môn hội thần ác | 19 | 22 | −3 |
| Thương môn hội thần ác | 21 | 19 | +2 |
| Kinh môn hội thần ác | 21 | 18 | +3 |
| Canh ở cung cửa hung | 15 | 13 | +2 |
| Thiên Bồng ở cung Tử hoặc Thương | 6 | 8 | −2 |

Số Bồng đếm trực tiếp từ trường đặc trưng của rows.json (Bồng cộng Tử hoặc Thương).
Không đặc trưng nào chênh quá 3 bàn trên 40; hai đặc trưng nghiêng về đối chứng,
ba đặc trưng nghiêng về sự kiện, nên cộng gộp chúng triệt tiêu lẫn nhau.
Đó là cơ chế số học trực tiếp làm AUC dừng ở 0,527.

## 5. Vì sao đảng thế hung luôn có mặt

Trên mọi bàn, ba cửa Tử, Thương, Kinh đều có mặt, và ba thần ác cũng đều có mặt.
Rubric chỉ hỏi chúng có trùng cung hay không.
Xem vị trí tương đối như hoán vị trên 8 cung ngoài, số cặp cửa hung gặp thần ác
kỳ vọng là 3 nhân 3 chia 8, tức 1,125. Canh vào cung cửa hung với xác suất nền 3/8;
Bồng vào cung Tử hoặc Thương với xác suất nền 2/8. Tổng kỳ vọng xấp xỉ 1,75.
Trung bình quan sát 1,70 và 1,65 nằm sát mức kỳ vọng cơ học đó.
Đảng thế hung là hệ quả thường trực của cách xoay cửa, thần, sao, can trên bàn,
không phải dấu hiệu hiếm chỉ xuất hiện khi có biến cố.
Muốn phân biệt biến cố cần neo ứng sự chọn đúng cung liên quan,
điều rubric cơ học cố ý không làm để giữ tính đăng ký trước.
Sáu cấu hình sau đều xuất hiện ở ít nhất bốn bàn, gồm cả sự kiện lẫn đối chứng.
Tên ca đối chứng ghi theo sự kiện gốc được ghép cặp; thời điểm là ngày đã lệch.

## Cấu hình 1 — Tử môn hội Bạch Hổ

Tần suất sách bổ: 5 sự kiện và 5 đối chứng trên 40 bàn mỗi nhóm.

Đảng thế và ý tứ: Tử môn chủ kết thúc, bế tắc, mất mát, cái chết; Bạch Hổ chủ máu, thương tích, tang sự. Hai ý tứ chồng nhau thành đảng thế nặng nhất của rubric, dễ gắn với thảm họa nhất.

| Mã | Kết quả | Ca gốc | Thời điểm | Cục sách bổ | Trực phù / trực sử | Đặc trưng tính điểm | Điểm |
|---|---|---|---|---|---|---|---|
| E01 | Sự kiện | Texas City disaster | 1947-04-16 09:12 | dương độn cục 7 | Thiên Nhậm / Sinh môn | cung 8: Thương+Đằng Xà; cung 9: Tử+Bạch Hổ; cung 2: Kinh+Huyền Vũ | 3 |
| E03 | Sự kiện | Oppau explosion | 1921-09-21 07:32 | âm độn cục 3 | Thiên Nhậm / Sinh môn | cung 2: Tử+Bạch Hổ | 1 |
| E04 | Sự kiện | Seveso disaster | 1976-07-10 12:37 | âm độn cục 2 | Thiên Tâm / Khai môn | cung 8: Tử+Bạch Hổ; cung 3: Canh+Kinh; cung 7: Bồng+Thương | 3 |
| C08 | Đối chứng | Vajont dam disaster | 1964-03-15 22:39 | dương độn cục 7 | Thiên Xung / Thương môn | cung 4: Thương+Đằng Xà; cung 7: Tử+Bạch Hổ; cung 6: Kinh+Huyền Vũ | 3 |
| C11 | Đối chứng | Lac-Megantic rail disaster | 2014-03-30 01:14 | dương độn cục 3 | Thiên Phụ / Đỗ môn | cung 1: Tử+Bạch Hổ; cung 8: Kinh+Huyền Vũ; cung 2: Thương+Đằng Xà | 3 |
| C15 | Đối chứng | Ladbroke Grove rail crash | 2000-04-12 08:11 | dương độn cục 4 | Thiên Nhuế / Tử môn | cung 1: Thương+Đằng Xà; cung 4: Tử+Bạch Hổ; cung 9: Kinh+Huyền Vũ | 3 |

Vì sao cùng cấu hình mà khác kết quả:
Tần suất bằng nhau tuyệt đối: 5 so với 5.
Texas City, Oppau, Seveso có cấu hình này khi biến cố xảy ra; đối chứng của Vajont,
Lac-Megantic và Ladbroke Grove cũng có vào giờ không ghi nhận biến cố tương ứng.
Cặp Tử cộng Bạch Hổ chỉ ghi một trùng cung do xoay bàn; rubric không hỏi cung Tử
có liên quan tới nhà máy, đập hay đoàn tàu hay không. Thiếu neo ứng sự, đảng thế nặng
vẫn là đảng thế nền.
Phán quyết cấu hình: không phân biệt được sự kiện với đối chứng.

## Cấu hình 2 — Thương môn hội Bạch Hổ

Tần suất sách bổ: 5 sự kiện và 7 đối chứng trên 40 bàn mỗi nhóm.

Đảng thế và ý tứ: Thương môn chủ thương tích, va chạm, tranh đấu; Bạch Hổ cộng ý máu và bạo lực. Đảng thế hợp ý tứ với tai nạn giao thông, loại sự kiện chiếm phần lớn mẫu.

| Mã | Kết quả | Ca gốc | Thời điểm | Cục sách bổ | Trực phù / trực sử | Đặc trưng tính điểm | Điểm |
|---|---|---|---|---|---|---|---|
| E05 | Sự kiện | Three Mile Island accident | 1979-03-28 04:00 | dương độn cục 3 | Thiên Xung / Thương môn | cung 9: Thương+Bạch Hổ | 1 |
| E13 | Sự kiện | Chatsworth train collision | 2008-09-12 16:22 | âm độn cục 9 | Thiên Trụ / Kinh môn | cung 3: Thương+Bạch Hổ; cung 2: Tử+Đằng Xà; cung 7: Canh+Kinh | 3 |
| E16 | Sự kiện | Southall rail crash | 1997-09-19 13:18 | âm độn cục 9 | Thiên Anh / Cảnh môn | cung 4: Thương+Bạch Hổ; cung 4: Bồng+Thương; cung 7: Tử+Đằng Xà | 3 |
| C14 | Đối chứng | Santiago de Compostela derailment | 2014-03-21 20:41 | dương độn cục 3 | Thiên Tâm / Khai môn | cung 7: Thương+Bạch Hổ | 1 |
| C28 | Đối chứng | PSA Flight 182 | 1978-12-20 09:01 | âm độn cục 1 | Thiên Nhậm / Sinh môn | cung 8: Thương+Bạch Hổ; cung 9: Tử+Đằng Xà; cung 9: Bồng+Tử; cung 2: Canh+Kinh | 4 |
| C30 | Đối chứng | Germanwings Flight 9525 | 2015-12-17 10:41 | âm độn cục 4 | Thiên Anh / Cảnh môn | cung 8: Thương+Bạch Hổ; cung 8: Bồng+Thương; cung 9: Tử+Đằng Xà | 3 |

Vì sao cùng cấu hình mà khác kết quả:
Cấu hình nghiêng về đối chứng: 5 so với 7.
Chatsworth và Southall là va chạm tàu có Thương hội Bạch Hổ; đối chứng của Santiago,
PSA 182 và Germanwings cũng có, kể cả bàn đối chứng 4 điểm của PSA 182.
Chỉ đọc ca sự kiện thì ý tứ khớp chặt; đặt đối chứng cạnh bên, độ khớp lộ ra là
chọn lọc hậu nghiệm, vì cửa Thương và thần Bạch Hổ luôn có mặt trên mọi bàn.
Phán quyết cấu hình: không phân biệt được sự kiện với đối chứng.

## Cấu hình 3 — Kinh môn hội Huyền Vũ

Tần suất sách bổ: 2 sự kiện và 8 đối chứng trên 40 bàn mỗi nhóm.

Đảng thế và ý tứ: Kinh môn chủ kinh sợ, báo động, tin dữ; Huyền Vũ chủ ám muội, ẩn giấu, việc mờ ám. Đảng thế gợi báo động trong hoàn cảnh không rõ ràng, dễ kể thành chuyện sau biến cố.

| Mã | Kết quả | Ca gốc | Thời điểm | Cục sách bổ | Trực phù / trực sử | Đặc trưng tính điểm | Điểm |
|---|---|---|---|---|---|---|---|
| E01 | Sự kiện | Texas City disaster | 1947-04-16 09:12 | dương độn cục 7 | Thiên Nhậm / Sinh môn | cung 8: Thương+Đằng Xà; cung 9: Tử+Bạch Hổ; cung 2: Kinh+Huyền Vũ | 3 |
| E34 | Sự kiện | Herald of Free Enterprise | 1987-03-06 19:28 | dương độn cục 7 | Thiên Nhậm / Sinh môn | cung 3: Thương+Đằng Xà; cung 2: Tử+Bạch Hổ; cung 7: Kinh+Huyền Vũ | 3 |
| C06 | Đối chứng | Kyshtym disaster | 1958-06-29 16:20 | âm độn cục 6 | Thiên Nhuế / Tử môn | cung 3: Kinh+Huyền Vũ; cung 7: Thương+Đằng Xà | 2 |
| C08 | Đối chứng | Vajont dam disaster | 1964-03-15 22:39 | dương độn cục 7 | Thiên Xung / Thương môn | cung 4: Thương+Đằng Xà; cung 7: Tử+Bạch Hổ; cung 6: Kinh+Huyền Vũ | 3 |
| C11 | Đối chứng | Lac-Megantic rail disaster | 2014-03-30 01:14 | dương độn cục 3 | Thiên Phụ / Đỗ môn | cung 1: Tử+Bạch Hổ; cung 8: Kinh+Huyền Vũ; cung 2: Thương+Đằng Xà | 3 |
| C15 | Đối chứng | Ladbroke Grove rail crash | 2000-04-12 08:11 | dương độn cục 4 | Thiên Nhuế / Tử môn | cung 1: Thương+Đằng Xà; cung 4: Tử+Bạch Hổ; cung 9: Kinh+Huyền Vũ | 3 |

Vì sao cùng cấu hình mà khác kết quả:
Đây là cặp cửa thần lệch ngược rõ nhất: 2 sự kiện so với 8 đối chứng.
Texas City và Herald of Free Enterprise là hai ca sự kiện; bốn đối chứng trích dẫn
mang cùng cấu hình mà không có biến cố. Lệch ngược này bù các cặp lệch thuận khác.
Trong 9 cặp cửa hung thần ác luôn có cặp lệch thuận và cặp lệch ngược do dao động mẫu;
chỉ rubric đăng ký trước mới tránh được việc chọn cặp đẹp nhất sau khi mở nhãn.
Phán quyết cấu hình: không phân biệt được sự kiện với đối chứng.

## Cấu hình 4 — Canh ở cung cửa hung

Tần suất sách bổ: 15 sự kiện và 13 đối chứng trên 40 bàn mỗi nhóm.

Đảng thế và ý tứ: Canh là kim khắc, chủ trở ngại, phá hoại, kẻ địch; đứng vào cung Tử, Thương hoặc Kinh thì cửa hung thêm lực khắc. Ý tứ thường đọc như dấu hiệu bất lợi chủ động.

| Mã | Kết quả | Ca gốc | Thời điểm | Cục sách bổ | Trực phù / trực sử | Đặc trưng tính điểm | Điểm |
|---|---|---|---|---|---|---|---|
| E02 | Sự kiện | Halifax Explosion | 1917-12-06 09:04 | âm độn cục 5 | Thiên Bồng / Hưu môn | cung 8: Canh+Thương | 1 |
| E04 | Sự kiện | Seveso disaster | 1976-07-10 12:37 | âm độn cục 2 | Thiên Tâm / Khai môn | cung 8: Tử+Bạch Hổ; cung 3: Canh+Kinh; cung 7: Bồng+Thương | 3 |
| E06 | Sự kiện | Kyshtym disaster | 1957-09-29 16:20 | âm độn cục 4 | Thiên Phụ / Đỗ môn | cung 7: Canh+Kinh | 1 |
| C01 | Đối chứng | Texas City disaster | 1947-06-24 09:12 | âm độn cục 6 | Thiên Tâm / Khai môn | cung 1: Tử+Huyền Vũ; cung 8: Kinh+Bạch Hổ; cung 8: Canh+Kinh | 3 |
| C02 | Đối chứng | Halifax Explosion | 1918-08-17 09:04 | âm độn cục 5 | Thiên Xung / Thương môn | cung 9: Canh+Tử | 1 |
| C13 | Đối chứng | Chatsworth train collision | 2009-03-18 16:22 | dương độn cục 4 | Thiên Nhậm / Sinh môn | cung 8: Canh+Tử | 1 |

Vì sao cùng cấu hình mà khác kết quả:
Tần suất 15 so với 13, chênh hai bàn trên 40.
Halifax, Seveso, Kyshtym có Canh ở cửa hung khi biến cố xảy ra; đối chứng của
Texas City, Halifax và Chatsworth cũng vậy. Canh thiên bàn luôn đứng ở một cung,
ba trong tám cung ngoài mang cửa hung nên xác suất nền đã là 3/8.
Quan sát hai phía đều quanh nền tổ hợp; chênh hai bàn không nói Canh chọn giờ biến cố.
Phán quyết cấu hình: không phân biệt được sự kiện với đối chứng.

## Cấu hình 5 — Thiên Bồng ở cung Tử hoặc Thương

Tần suất sách bổ: 6 sự kiện và 8 đối chứng trên 40 bàn mỗi nhóm.

Đảng thế và ý tứ: Thiên Bồng là sao thủy, chủ hiểm trở, trộm cắp, việc ngầm; vào cung Tử hoặc Thương thì ý hiểm ngầm chồng lên cửa chết hoặc cửa thương, gợi tai họa từ chỗ khuất.

| Mã | Kết quả | Ca gốc | Thời điểm | Cục sách bổ | Trực phù / trực sử | Đặc trưng tính điểm | Điểm |
|---|---|---|---|---|---|---|---|
| E04 | Sự kiện | Seveso disaster | 1976-07-10 12:37 | âm độn cục 2 | Thiên Tâm / Khai môn | cung 8: Tử+Bạch Hổ; cung 3: Canh+Kinh; cung 7: Bồng+Thương | 3 |
| E10 | Sự kiện | Hotel New World collapse | 1986-03-15 11:25 | dương độn cục 1 | Thiên Tâm / Khai môn | cung 8: Tử+Đằng Xà; cung 8: Bồng+Tử | 2 |
| E16 | Sự kiện | Southall rail crash | 1997-09-19 13:18 | âm độn cục 9 | Thiên Anh / Cảnh môn | cung 4: Thương+Bạch Hổ; cung 4: Bồng+Thương; cung 7: Tử+Đằng Xà | 3 |
| C04 | Đối chứng | Seveso disaster | 1977-05-06 12:37 | dương độn cục 1 | Thiên Tâm / Khai môn | cung 8: Tử+Đằng Xà; cung 8: Bồng+Tử | 2 |
| C09 | Đối chứng | Sampoong Department Store collapse | 1995-08-29 17:57 | âm độn cục 7 | Thiên Xung / Thương môn | cung 2: Bồng+Thương | 1 |
| C19 | Đối chứng | Ufa train disaster | 1989-09-12 01:15 | âm độn cục 3 | Thiên Nhuế / Tử môn | cung 3: Tử+Huyền Vũ; cung 3: Canh+Tử; cung 3: Bồng+Tử; cung 4: Kinh+Bạch Hổ | 4 |

Vì sao cùng cấu hình mà khác kết quả:
Tần suất nghiêng về đối chứng: 6 so với 8.
Seveso, Hotel New World, Southall có Bồng ở cửa hung; đối chứng của Seveso, Sampoong
và Ufa cũng có, trong đó đối chứng Ufa đạt 4 điểm, cao nhất mẫu.
Cặp Seveso đáng chú ý: sự kiện và đối chứng của nó cùng có Tử hội Đằng Xà và Bồng
ở cung Tử. Cùng đảng thế, hai kết quả, ngay trong một cặp ghép.
Phán quyết cấu hình: không phân biệt được sự kiện với đối chứng.

## Cấu hình 6 — Trực sử là cửa hung

Tần suất sách bổ: 18 sự kiện và 18 đối chứng trên 40 bàn mỗi nhóm.

Đảng thế và ý tứ: Trực sử là cửa của thời điểm; khi nó là Tử, Thương hoặc Kinh, giờ ấy mang đảng thế hung ở vị trí chủ đạo. Đây là cấu hình neo vào giờ rõ nhất trong bảng.

| Mã | Kết quả | Ca gốc | Thời điểm | Cục sách bổ | Trực phù / trực sử | Đặc trưng tính điểm | Điểm |
|---|---|---|---|---|---|---|---|
| E05 | Sự kiện | Three Mile Island accident | 1979-03-28 04:00 | dương độn cục 3 | Thiên Xung / Thương môn | cung 9: Thương+Bạch Hổ | 1 |
| E07 | Sự kiện | Aberfan disaster | 1966-10-21 09:15 | âm độn cục 3 | Thiên Trụ / Kinh môn | cung 3: Tử+Huyền Vũ; cung 4: Kinh+Bạch Hổ | 2 |
| E11 | Sự kiện | Lac-Megantic rail disaster | 2013-07-06 01:14 | âm độn cục 9 | Thiên Nhuế / Tử môn | cung 9: Canh+Tử | 1 |
| C02 | Đối chứng | Halifax Explosion | 1918-08-17 09:04 | âm độn cục 5 | Thiên Xung / Thương môn | cung 9: Canh+Tử | 1 |
| C05 | Đối chứng | Three Mile Island accident | 1980-01-06 04:00 | dương độn cục 7 | Thiên Xung / Thương môn | cung 7: Kinh+Bạch Hổ | 1 |
| C06 | Đối chứng | Kyshtym disaster | 1958-06-29 16:20 | âm độn cục 6 | Thiên Nhuế / Tử môn | cung 3: Kinh+Huyền Vũ; cung 7: Thương+Đằng Xà | 2 |

Vì sao cùng cấu hình mà khác kết quả:
Tần suất bằng nhau tuyệt đối: 18 so với 18.
Three Mile Island, Aberfan, Lac-Megantic có trực sử cửa hung; đối chứng của Halifax,
Three Mile Island và Kyshtym cũng vậy. Ba trong tám cửa là cửa hung nên trực sử hung
xuất hiện ở gần nửa số giờ; 18 trên 40 ở cả hai nhóm khớp mức nền đó.
Ngay cấu hình neo vào giờ cũng không tách biến cố khỏi giờ thường.
Phán quyết cấu hình: không phân biệt được sự kiện với đối chứng.

## Cấu hình 7 — Hai cực điểm số đảo ngược

Năm sự kiện đạt 0 điểm sách bổ, không thành phần rubric nào kích hoạt:

| Mã | Kết quả | Ca gốc | Thời điểm | Cục sách bổ | Trực phù / trực sử | Đặc trưng tính điểm | Điểm |
|---|---|---|---|---|---|---|---|
| E09 | Sự kiện | Sampoong Department Store collapse | 1995-06-29 17:57 | âm độn cục 9 | Thiên Tâm / Khai môn | không | 0 |
| E21 | Sự kiện | Lockerbie bombing | 1988-12-21 19:03 | âm độn cục 1 | Thiên Nhậm / Sinh môn | không | 0 |
| E30 | Sự kiện | Germanwings Flight 9525 | 2015-03-24 10:41 | dương độn cục 9 | Thiên Anh / Cảnh môn | không | 0 |
| E32 | Sự kiện | Lion Air Flight 610 | 2018-10-29 06:31 | âm độn cục 5 | Thiên Nhuế / Tử môn | không | 0 |
| E35 | Sự kiện | Estonia ferry disaster | 1994-09-28 01:50 | âm độn cục 1 | Thiên Trụ / Kinh môn | không | 0 |

Sampoong sập nhà, Lockerbie nổ máy bay, Germanwings đâm núi, Lion Air 610 rơi biển
và Estonia chìm phà đều là biến cố lớn, nhưng bàn sách bổ của chúng không có cửa hung
hội thần ác, không Canh ở cửa hung, không Bồng ở cung Tử hay Thương.
Ý tứ hung vắng mặt hoàn toàn ở đúng những thời điểm cần nó nhất.

Ở cực ngược lại, 9 đối chứng đạt từ 3 điểm trở lên:

| Mã | Kết quả | Ca gốc | Thời điểm | Cục sách bổ | Trực phù / trực sử | Đặc trưng tính điểm | Điểm |
|---|---|---|---|---|---|---|---|
| C01 | Đối chứng | Texas City disaster | 1947-06-24 09:12 | âm độn cục 6 | Thiên Tâm / Khai môn | cung 1: Tử+Huyền Vũ; cung 8: Kinh+Bạch Hổ; cung 8: Canh+Kinh | 3 |
| C08 | Đối chứng | Vajont dam disaster | 1964-03-15 22:39 | dương độn cục 7 | Thiên Xung / Thương môn | cung 4: Thương+Đằng Xà; cung 7: Tử+Bạch Hổ; cung 6: Kinh+Huyền Vũ | 3 |
| C11 | Đối chứng | Lac-Megantic rail disaster | 2014-03-30 01:14 | dương độn cục 3 | Thiên Phụ / Đỗ môn | cung 1: Tử+Bạch Hổ; cung 8: Kinh+Huyền Vũ; cung 2: Thương+Đằng Xà | 3 |
| C15 | Đối chứng | Ladbroke Grove rail crash | 2000-04-12 08:11 | dương độn cục 4 | Thiên Nhuế / Tử môn | cung 1: Thương+Đằng Xà; cung 4: Tử+Bạch Hổ; cung 9: Kinh+Huyền Vũ | 3 |
| C19 | Đối chứng | Ufa train disaster | 1989-09-12 01:15 | âm độn cục 3 | Thiên Nhuế / Tử môn | cung 3: Tử+Huyền Vũ; cung 3: Canh+Tử; cung 3: Bồng+Tử; cung 4: Kinh+Bạch Hổ | 4 |
| C23 | Đối chứng | Korean Air Lines Flight 007 | 1984-05-12 03:26 | dương độn cục 4 | Thiên Tâm / Khai môn | cung 1: Thương+Đằng Xà; cung 1: Bồng+Thương; cung 4: Tử+Bạch Hổ; cung 9: Kinh+Huyền Vũ | 4 |
| C28 | Đối chứng | PSA Flight 182 | 1978-12-20 09:01 | âm độn cục 1 | Thiên Nhậm / Sinh môn | cung 8: Thương+Bạch Hổ; cung 9: Tử+Đằng Xà; cung 9: Bồng+Tử; cung 2: Canh+Kinh | 4 |
| C30 | Đối chứng | Germanwings Flight 9525 | 2015-12-17 10:41 | âm độn cục 4 | Thiên Anh / Cảnh môn | cung 8: Thương+Bạch Hổ; cung 8: Bồng+Thương; cung 9: Tử+Đằng Xà | 3 |
| C32 | Đối chứng | Lion Air Flight 610 | 2019-03-18 06:31 | dương độn cục 7 | Thiên Trụ / Kinh môn | cung 1: Tử+Huyền Vũ; cung 8: Canh+Kinh; cung 2: Bồng+Thương | 3 |

Ba bàn 4 điểm của toàn mẫu đều là đối chứng: của Ufa, Korean Air Lines 007 và PSA 182.
Đảng thế hung đậm nhất mẫu xuất hiện vào giờ thường, còn năm biến cố thật mang bàn
trống dấu hiệu theo rubric. Hai cực đảo ngược là hình ảnh thu nhỏ của AUC 0,527:
thang điểm có mặt ở cả hai phía nhưng không xếp đúng phía.
Không cách đọc lại ý tứ nào sửa được điều đó mà không phá đăng ký trước,
vì mọi cách đọc lại đều phải giải thích cả hai cực cùng lúc.

## 6. Đối chiếu hai cách định cục

Sách bổ và siêu thần xấp xỉ cho cục khác nhau ở 54 trên 80 bàn;
điểm hung khác nhau ở 39 trên 80 bàn.
Đổi cách định cục làm AUC đi từ 0,527 xuống 0,473, đổi dấu chênh lệch so với nền,
nhưng cả hai đều sát 0,5. Nếu đảng thế hung bám theo thời điểm biến cố,
ít nhất một cách đã đăng ký phải tách khỏi nền rõ ràng; thay vào đó hai cách
đối xứng quanh nền. Điểm số nhạy với quy ước định cục hơn là với nhãn kết quả.
Chọn sách bổ vì cao hơn là chọn sau kết quả, và ngay cả thế p bằng 0,456.
Siêu thần ở đây là xấp xỉ chu kỳ nguyên 15 ngày, không phải nhuận cục đầy đủ,
nên kết quả của nó không phán quyết về trường phái siêu thần chính thống.

## 7. Kết luận

Sáu cấu hình thành phần và một cấu hình tổng hợp cho cùng mẫu hình:
đảng thế đọc được thành ý tứ hung nhưng xuất hiện ở cả hai nhóm với tần suất
gần bằng nhau, bằng nhau, hoặc lệch ngược. Tử hội Bạch Hổ 5 so với 5;
trực sử cửa hung 18 so với 18; Kinh hội Huyền Vũ 2 so với 8;
năm biến cố lớn đạt 0 điểm, chín giờ thường đạt từ 3 điểm trở lên.
Theo tiêu chuẩn đã đăng ký, rubric hung J0112 trên 40 sự kiện và 40 đối chứng J0122
không vượt nền ngẫu nhiên ở cả hai cách định cục:
sách bổ AUC 0,527, p bằng 0,456; siêu thần xấp xỉ AUC 0,473, p bằng 0,665.
Kết luận này về một rubric và một mẫu cụ thể; nó không chứng minh mọi cách luận
Kỳ Môn đều vô hiệu, vì rubric không dùng dụng thần hay neo ứng sự.
Nó cũng không cho phép cứu kết quả bằng chọn lại cấu hình, ngưỡng hay cách định cục
sau khi mở nhãn. Muốn thử đảng thế khác phải đăng ký trước và dùng mẫu mới.
