# CA — J0122 Kỳ Môn nghiệm lý sự kiện có đối chứng, hai cách định cục

## Thiết kế và cách đọc
- Mẫu đăng ký trước: 40 sự kiện công khai có giờ và 40 đối chứng cùng nơi, cùng giờ địa phương, lệch 30–300 ngày theo seed 20261216; tổng 80 thời điểm, mỗi thời điểm lập hai bàn nên bảng có 160 hàng.
- Rubric chốt trước, giữ nguyên J0112: mỗi cung cửa Tử/Thương/Kinh hội Bạch Hổ/Đằng Xà/Huyền Vũ cộng 1; thiên bàn Canh ở cung cửa hung cộng 1; Thiên Bồng ở cung Tử/Thương cộng 1. Điểm là điểm hung cơ học, không phải kết luận toàn bàn.
- Hai cách: sách bổ lấy nguyên theo chi ngày và cục theo tiết khí hiện hành; siêu thần tiếp khí ở đây là bản xấp xỉ chu kỳ nguyên 15 ngày liên tục như đã đăng ký, không nhuận cục đầy đủ. Chênh cục giữa hai cách là biến thể phương pháp, không tự chọn cách khớp nhãn.
- Đảng thế trong file này đọc ở mức rubric: cửa hung là phe hung, thần Bạch Hổ/Đằng Xà/Huyền Vũ là đảng trợ hung, Canh và Thiên Bồng là tượng xung phá bổ sung; ý tứ chỉ được gán khi các đảng cùng tụ một cung, phản ý tứ là khi bàn sự kiện điểm thấp hoặc bàn đối chứng điểm cao.
- Nhận định mù theo ngưỡng mô tả: điểm từ 3 là hung cao, điểm 2 là chưa phân định, điểm 0–1 là hung thấp. Ngưỡng này chỉ để đọc ca, thống kê chính vẫn là AUC và hoán vị ở file tỷ lệ.
- Giờ sự kiện là giờ địa phương ghi trong THOI_DIEM.csv; một số mốc là giờ khởi phát, giờ va chạm, giờ nổ đầu hoặc giờ liên lạc cuối nên có xấp xỉ theo định nghĩa mốc. Đối chứng chỉ nghĩa là không ghi sự kiện loại đó tại thời điểm chọn, không chứng minh tuyệt đối không có biến cố nhỏ.

## Kiểm giờ mẫu bằng nguồn công khai
- Texas City disaster: nguồn lịch sử Texas và Wikipedia ghi vụ nổ đầu 16/04/1947 lúc 09:12, khớp giờ dùng; cháy bắt đầu sớm hơn nên mốc chọn là nổ, không phải cháy. https://www.tshaonline.org/handbook/entries/texas-city-disaster ; https://en.wikipedia.org/wiki/Texas_City_disaster
- Halifax Explosion: Wikipedia ghi 06/12/1917 lúc 09:04:35 AST, khớp 09:04 dùng; va chạm khoảng 08:45 là mốc khác. https://en.wikipedia.org/wiki/Halifax_Explosion
- Tianjin explosions: kiểm mẫu cho thấy cháy 22:51:46 và nổ đầu 23:34:06 ngày 12/08/2015; nếu THOI_DIEM.csv dùng quanh 23:34 thì khớp mốc nổ, nếu dùng 23:30 thì là làm tròn. https://en.wikipedia.org/wiki/2015_Tianjin_explosions ; https://www.mdpi.com/2071-1050/14/6/3429
- Costa Concordia disaster: nguồn ghi va đá 13/01/2012 lúc 21:45 giờ địa phương, một số bản ghi 21:42; chênh 3 phút không đổi thời thần trong đa số cách chia giờ, nhưng vẫn ghi là xấp xỉ. https://en.wikipedia.org/wiki/Costa_Concordia_Disaster
- Bốn mẫu trên chỉ kiểm tính hợp lý của cách chọn mốc; toàn bộ 40 giờ vẫn cần đọc cùng URL từng hàng trong THOI_DIEM.csv, đặc biệt sự kiện cũ, sự kiện nhiều giai đoạn và sự kiện mất liên lạc.

## Số tổng để neo bảng ca
- Sách bổ: sự kiện tổng 68, trung bình 1,70; đối chứng tổng 66, trung bình 1,65; chênh chỉ 0,05 điểm mỗi bàn.
- Siêu thần xấp xỉ: sự kiện tổng 63, trung bình 1,575; đối chứng tổng 66, trung bình 1,65; chiều ngược sách bổ.
- Phân bố sách bổ sự kiện: điểm 0 có 5, điểm 1 có 12, điểm 2 có 13, điểm 3 có 10, điểm 4 có 0. Đối chứng: 0 có 6, 1 có 14, 2 có 11, 3 có 6, 4 có 3.
- Phân bố siêu thần sự kiện: 0 có 5, 1 có 19, 2 có 6, 3 có 8, 4 có 2. Đối chứng: 0 có 6, 1 có 13, 2 có 12, 3 có 7, 4 có 2.
- Đọc đảng thế phải giữ cả ca ngược: sự kiện điểm 0 và đối chứng điểm 3–4 là phản ví dụ trực tiếp cho rubric, không được loại khỏi mẫu.

## Cặp 01 — Texas City disaster (Texas City, USA)
- Sự kiện 1947-04-16 09:12; đối chứng 1947-06-24 09:12 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +0; siêu thần = -2.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E01 B60 | sách bổ | 1947-04-16 09:12 | Thanh minh dương độn cục 7 ha | 乙丑/辛巳 | Thiên Nhậm/Sinh môn | 3 | 8:Thương môn+Đằng Xà; 9:Tử môn+Bạch Hổ; 2:Kinh môn+Huyền Vũ |
| E01 B60 | siêu thần xấp xỉ | 1947-04-16 09:12 | Thanh minh dương độn cục 4 thuong | 乙丑/辛巳 | Thiên Nhuế/Tử môn | 1 | 8:Bồng+Thương môn |
| C01 B08 | sách bổ | 1947-06-24 09:12 | Hạ chí âm độn cục 6 ha | 甲戌/己巳 | Thiên Tâm/Khai môn | 3 | 1:Tử môn+Huyền Vũ; 8:Kinh môn+Bạch Hổ; 8:Canh+Kinh môn |
| C01 B08 | siêu thần xấp xỉ | 1947-06-24 09:12 | Hạ chí âm độn cục 6 ha | 甲戌/己巳 | Thiên Tâm/Khai môn | 3 | 1:Tử môn+Huyền Vũ; 8:Kinh môn+Bạch Hổ; 8:Canh+Kinh môn |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 8:Thương môn+Đằng Xà; 9:Tử môn+Bạch Hổ; 2:Kinh môn+Huyền Vũ; đối chứng sách bổ: 1:Tử môn+Huyền Vũ; 8:Kinh môn+Bạch Hổ; 8:Canh+Kinh môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 02 — Halifax Explosion (Halifax, Canada)
- Sự kiện 1917-12-06 09:04; đối chứng 1918-08-17 09:04 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +0; siêu thần = +1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E02 B75 | sách bổ | 1917-12-06 09:04 | Tiểu tuyết âm độn cục 5 thuong | 壬午/乙巳 | Thiên Bồng/Hưu môn | 1 | 8:Canh+Thương môn |
| E02 B75 | siêu thần xấp xỉ | 1917-12-06 09:04 | Tiểu tuyết âm độn cục 5 thuong | 壬午/乙巳 | Thiên Bồng/Hưu môn | 1 | 8:Canh+Thương môn |
| C02 B23 | sách bổ | 1918-08-17 09:04 | Lập thu âm độn cục 5 trung | 丙申/癸巳 | Thiên Xung/Thương môn | 1 | 9:Canh+Tử môn |
| C02 B23 | siêu thần xấp xỉ | 1918-08-17 09:04 | Lập thu âm độn cục 2 thuong | 丙申/癸巳 | Thiên Anh/Cảnh môn | 0 | không đặc trưng rubric |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 8:Canh+Thương môn; đối chứng sách bổ: 9:Canh+Tử môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 03 — Oppau explosion (Ludwigshafen, Germany)
- Sự kiện 1921-09-21 07:32; đối chứng 1922-02-02 07:32 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +0; siêu thần = +1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E03 B59 | sách bổ | 1921-09-21 07:32 | Bạch lộ âm độn cục 3 trung | 丁亥/甲辰 | Thiên Nhậm/Sinh môn | 1 | 2:Tử môn+Bạch Hổ |
| E03 B59 | siêu thần xấp xỉ | 1921-09-21 07:32 | Bạch lộ âm độn cục 3 trung | 丁亥/甲辰 | Thiên Nhậm/Sinh môn | 1 | 2:Tử môn+Bạch Hổ |
| C03 B17 | sách bổ | 1922-02-02 07:32 | Đại hàn dương độn cục 6 ha | 辛丑/壬辰 | Thiên Nhậm/Sinh môn | 1 | 2:Tử môn+Huyền Vũ |
| C03 B17 | siêu thần xấp xỉ | 1922-02-02 07:32 | Đại hàn dương độn cục 9 trung | 辛丑/壬辰 | Thiên Nhuế/Tử môn | 0 | không đặc trưng rubric |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 2:Tử môn+Bạch Hổ; đối chứng sách bổ: 2:Tử môn+Huyền Vũ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 04 — Seveso disaster (Seveso, Italy)
- Sự kiện 1976-07-10 12:37; đối chứng 1977-05-06 12:37 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +1; siêu thần = +0.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E04 B28 | sách bổ | 1976-07-10 12:37 | Tiểu thử âm độn cục 2 trung | 癸亥/戊午 | Thiên Tâm/Khai môn | 3 | 8:Tử môn+Bạch Hổ; 3:Canh+Kinh môn; 7:Bồng+Thương môn |
| E04 B28 | siêu thần xấp xỉ | 1976-07-10 12:37 | Tiểu thử âm độn cục 8 thuong | 癸亥/戊午 | Thiên Xung/Thương môn | 1 | 7:Canh+Thương môn |
| C04 B40 | sách bổ | 1977-05-06 12:37 | Lập hạ dương độn cục 1 trung | 癸亥/戊午 | Thiên Tâm/Khai môn | 2 | 8:Tử môn+Đằng Xà; 8:Bồng+Tử môn |
| C04 B40 | siêu thần xấp xỉ | 1977-05-06 12:37 | Lập hạ dương độn cục 4 thuong | 癸亥/戊午 | Thiên Anh/Cảnh môn | 1 | 7:Canh+Thương môn |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 8:Tử môn+Bạch Hổ; 3:Canh+Kinh môn; 7:Bồng+Thương môn; đối chứng sách bổ: 8:Tử môn+Đằng Xà; 8:Bồng+Tử môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 05 — Three Mile Island accident (Pennsylvania, USA)
- Sự kiện 1979-03-28 04:00; đối chứng 1980-01-06 04:00 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +0; siêu thần = +0.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E05 B31 | sách bổ | 1979-03-28 04:00 | Xuân phân dương độn cục 3 thuong | 甲午/丙寅 | Thiên Xung/Thương môn | 1 | 9:Thương môn+Bạch Hổ |
| E05 B31 | siêu thần xấp xỉ | 1979-03-28 04:00 | Xuân phân dương độn cục 3 thuong | 甲午/丙寅 | Thiên Xung/Thương môn | 1 | 9:Thương môn+Bạch Hổ |
| C05 B50 | sách bổ | 1980-01-06 04:00 | Đông chí dương độn cục 7 trung | 戊寅/甲寅 | Thiên Xung/Thương môn | 1 | 7:Kinh môn+Bạch Hổ |
| C05 B50 | siêu thần xấp xỉ | 1980-01-06 04:00 | Đông chí dương độn cục 1 thuong | 戊寅/甲寅 | Thiên Tâm/Khai môn | 1 | 3:Canh+Thương môn |
- Đọc đảng thế: Hai cách đều hòa điểm; đảng thế hung không phân biệt được hai thời điểm trong cặp này. Đặc trưng sự kiện sách bổ: 9:Thương môn+Bạch Hổ; đối chứng sách bổ: 7:Kinh môn+Bạch Hổ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 06 — Kyshtym disaster (Mayak, Russia)
- Sự kiện 1957-09-29 16:20; đối chứng 1958-06-29 16:20 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -1; siêu thần = -1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E06 B57 | sách bổ | 1957-09-29 16:20 | Thu phân âm độn cục 4 ha | 甲辰/壬申 | Thiên Phụ/Đỗ môn | 1 | 7:Canh+Kinh môn |
| E06 B57 | siêu thần xấp xỉ | 1957-09-29 16:20 | Thu phân âm độn cục 4 ha | 甲辰/壬申 | Thiên Phụ/Đỗ môn | 1 | 7:Canh+Kinh môn |
| C06 B55 | sách bổ | 1958-06-29 16:20 | Hạ chí âm độn cục 6 ha | 丁丑/戊申 | Thiên Nhuế/Tử môn | 2 | 3:Kinh môn+Huyền Vũ; 7:Thương môn+Đằng Xà |
| C06 B55 | siêu thần xấp xỉ | 1958-06-29 16:20 | Hạ chí âm độn cục 6 ha | 丁丑/戊申 | Thiên Nhuế/Tử môn | 2 | 3:Kinh môn+Huyền Vũ; 7:Thương môn+Đằng Xà |
- Đọc đảng thế: Hai cách cùng cho đối chứng cao hơn sự kiện; đây là phản ý tứ của rubric, giữ nguyên làm ca ngược. Đặc trưng sự kiện sách bổ: 7:Canh+Kinh môn; đối chứng sách bổ: 3:Kinh môn+Huyền Vũ; 7:Thương môn+Đằng Xà.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 07 — Aberfan disaster (Aberfan, Wales)
- Sự kiện 1966-10-21 09:15; đối chứng 1967-02-09 09:15 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +0; siêu thần = -1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E07 B48 | sách bổ | 1966-10-21 09:15 | Hàn lộ âm độn cục 3 ha | 癸丑/丁巳 | Thiên Trụ/Kinh môn | 2 | 3:Tử môn+Huyền Vũ; 4:Kinh môn+Bạch Hổ |
| E07 B48 | siêu thần xấp xỉ | 1966-10-21 09:15 | Hàn lộ âm độn cục 9 trung | 癸丑/丁巳 | Thiên Phụ/Đỗ môn | 1 | 6:Bồng+Thương môn |
| C07 B03 | sách bổ | 1967-02-09 09:15 | Lập xuân dương độn cục 2 ha | 甲辰/己巳 | Thiên Nhuế/Tử môn | 2 | 4:Kinh môn+Đằng Xà; 6:Thương môn+Huyền Vũ |
| C07 B03 | siêu thần xấp xỉ | 1967-02-09 09:15 | Lập xuân dương độn cục 2 ha | 甲辰/己巳 | Thiên Nhuế/Tử môn | 2 | 4:Kinh môn+Đằng Xà; 6:Thương môn+Huyền Vũ |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 3:Tử môn+Huyền Vũ; 4:Kinh môn+Bạch Hổ; đối chứng sách bổ: 4:Kinh môn+Đằng Xà; 6:Thương môn+Huyền Vũ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 08 — Vajont dam disaster (Vajont, Italy)
- Sự kiện 1963-10-09 22:39; đối chứng 1964-03-15 22:39 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -1; siêu thần = +0.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E08 B53 | sách bổ | 1963-10-09 22:39 | Hàn lộ âm độn cục 6 thuong | 乙酉/丁亥 | Thiên Phụ/Đỗ môn | 2 | 4:Kinh môn+Đằng Xà; 6:Thương môn+Huyền Vũ |
| E08 B53 | siêu thần xấp xỉ | 1963-10-09 22:39 | Hàn lộ âm độn cục 9 trung | 乙酉/丁亥 | Thiên Trụ/Kinh môn | 1 | 3:Canh+Tử môn |
| C08 B25 | sách bổ | 1964-03-15 22:39 | Kinh trập dương độn cục 7 trung | 癸亥/癸亥 | Thiên Xung/Thương môn | 3 | 4:Thương môn+Đằng Xà; 7:Tử môn+Bạch Hổ; 6:Kinh môn+Huyền Vũ |
| C08 B25 | siêu thần xấp xỉ | 1964-03-15 22:39 | Kinh trập dương độn cục 1 thuong | 癸亥/癸亥 | Thiên Tâm/Khai môn | 1 | 4:Thương môn+Bạch Hổ |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 4:Kinh môn+Đằng Xà; 6:Thương môn+Huyền Vũ; đối chứng sách bổ: 4:Thương môn+Đằng Xà; 7:Tử môn+Bạch Hổ; 6:Kinh môn+Huyền Vũ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 09 — Sampoong Department Store collapse (Seoul, South Korea)
- Sự kiện 1995-06-29 17:57; đối chứng 1995-08-29 17:57 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -1; siêu thần = +2.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E09 B26 | sách bổ | 1995-06-29 17:57 | Hạ chí âm độn cục 9 thuong | 辛卯/丁酉 | Thiên Tâm/Khai môn | 0 | không đặc trưng rubric |
| E09 B26 | siêu thần xấp xỉ | 1995-06-29 17:57 | Hạ chí âm độn cục 6 ha | 辛卯/丁酉 | Thiên Xung/Thương môn | 3 | 3:Bồng+Tử môn; 4:Kinh môn+Đằng Xà; 6:Thương môn+Huyền Vũ |
| C09 B76 | sách bổ | 1995-08-29 17:57 | Xử thử âm độn cục 7 ha | 壬辰/己酉 | Thiên Xung/Thương môn | 1 | 2:Bồng+Thương môn |
| C09 B76 | siêu thần xấp xỉ | 1995-08-29 17:57 | Xử thử âm độn cục 7 ha | 壬辰/己酉 | Thiên Xung/Thương môn | 1 | 2:Bồng+Thương môn |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: không đặc trưng rubric; đối chứng sách bổ: 2:Bồng+Thương môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 10 — Hotel New World collapse (Singapore)
- Sự kiện 1986-03-15 11:25; đối chứng 1986-05-09 11:25 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +1; siêu thần = -1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E10 B52 | sách bổ | 1986-03-15 11:25 | Kinh trập dương độn cục 1 thuong | 戊午/戊午 | Thiên Tâm/Khai môn | 2 | 8:Tử môn+Đằng Xà; 8:Bồng+Tử môn |
| E10 B52 | siêu thần xấp xỉ | 1986-03-15 11:25 | Kinh trập dương độn cục 4 ha | 戊午/戊午 | Thiên Anh/Cảnh môn | 1 | 7:Canh+Thương môn |
| C10 B72 | sách bổ | 1986-05-09 11:25 | Lập hạ dương độn cục 7 ha | 癸丑/戊午 | Thiên Xung/Thương môn | 1 | 3:Kinh môn+Bạch Hổ |
| C10 B72 | siêu thần xấp xỉ | 1986-05-09 11:25 | Lập hạ dương độn cục 1 trung | 癸丑/戊午 | Thiên Tâm/Khai môn | 2 | 8:Tử môn+Đằng Xà; 8:Bồng+Tử môn |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 8:Tử môn+Đằng Xà; 8:Bồng+Tử môn; đối chứng sách bổ: 3:Kinh môn+Bạch Hổ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 11 — Lac-Megantic rail disaster (Lac-Megantic, Canada)
- Sự kiện 2013-07-06 01:14; đối chứng 2014-03-30 01:14 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -2; siêu thần = +0.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E11 B73 | sách bổ | 2013-07-06 01:14 | Hạ chí âm độn cục 9 thuong | 癸酉/癸丑 | Thiên Nhuế/Tử môn | 1 | 9:Canh+Tử môn |
| E11 B73 | siêu thần xấp xỉ | 2013-07-06 01:14 | Hạ chí âm độn cục 6 ha | 癸酉/癸丑 | Thiên Nhuế/Tử môn | 1 | 9:Tử môn+Bạch Hổ |
| C11 B79 | sách bổ | 2014-03-30 01:14 | Xuân phân dương độn cục 3 thuong | 庚子/丁丑 | Thiên Phụ/Đỗ môn | 3 | 1:Tử môn+Bạch Hổ; 8:Kinh môn+Huyền Vũ; 2:Thương môn+Đằng Xà |
| C11 B79 | siêu thần xấp xỉ | 2014-03-30 01:14 | Xuân phân dương độn cục 9 trung | 庚子/丁丑 | Thiên Bồng/Hưu môn | 1 | 1:Tử môn+Đằng Xà |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 9:Canh+Tử môn; đối chứng sách bổ: 1:Tử môn+Bạch Hổ; 8:Kinh môn+Huyền Vũ; 2:Thương môn+Đằng Xà.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 12 — Graniteville train crash (Graniteville, USA)
- Sự kiện 2005-01-06 02:39; đối chứng 2005-10-20 02:39 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +0; siêu thần = -1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E12 B69 | sách bổ | 2005-01-06 02:39 | Tiểu hàn dương độn cục 8 trung | 庚寅/丁丑 | Thiên Anh/Cảnh môn | 2 | 8:Kinh môn+Bạch Hổ; 8:Canh+Kinh môn |
| E12 B69 | siêu thần xấp xỉ | 2005-01-06 02:39 | Tiểu hàn dương độn cục 5 ha | 庚寅/丁丑 | Thiên Tâm/Khai môn | 1 | 8:Kinh môn+Bạch Hổ |
| C12 B49 | sách bổ | 2005-10-20 02:39 | Hàn lộ âm độn cục 3 ha | 丁丑/辛丑 | Thiên Anh/Cảnh môn | 2 | 4:Thương môn+Đằng Xà; 6:Kinh môn+Huyền Vũ |
| C12 B49 | siêu thần xấp xỉ | 2005-10-20 02:39 | Hàn lộ âm độn cục 3 ha | 丁丑/辛丑 | Thiên Anh/Cảnh môn | 2 | 4:Thương môn+Đằng Xà; 6:Kinh môn+Huyền Vũ |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 8:Kinh môn+Bạch Hổ; 8:Canh+Kinh môn; đối chứng sách bổ: 4:Thương môn+Đằng Xà; 6:Kinh môn+Huyền Vũ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 13 — Chatsworth train collision (Los Angeles, USA)
- Sự kiện 2008-09-12 16:22; đối chứng 2009-03-18 16:22 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +2; siêu thần = -1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E13 B01 | sách bổ | 2008-09-12 16:22 | Bạch lộ âm độn cục 9 thuong | 乙卯/甲申 | Thiên Trụ/Kinh môn | 3 | 3:Thương môn+Bạch Hổ; 2:Tử môn+Đằng Xà; 7:Canh+Kinh môn |
| E13 B01 | siêu thần xấp xỉ | 2008-09-12 16:22 | Bạch lộ âm độn cục 3 trung | 乙卯/甲申 | Thiên Bồng/Hưu môn | 0 | không đặc trưng rubric |
| C13 B58 | sách bổ | 2009-03-18 16:22 | Kinh trập dương độn cục 4 ha | 壬戌/戊申 | Thiên Nhậm/Sinh môn | 1 | 8:Canh+Tử môn |
| C13 B58 | siêu thần xấp xỉ | 2009-03-18 16:22 | Kinh trập dương độn cục 4 ha | 壬戌/戊申 | Thiên Nhậm/Sinh môn | 1 | 8:Canh+Tử môn |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 3:Thương môn+Bạch Hổ; 2:Tử môn+Đằng Xà; 7:Canh+Kinh môn; đối chứng sách bổ: 8:Canh+Tử môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 14 — Santiago de Compostela derailment (Santiago, Spain)
- Sự kiện 2013-07-24 20:41; đối chứng 2014-03-21 20:41 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +1; siêu thần = +2.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E14 B24 | sách bổ | 2013-07-24 20:41 | Đại thử âm độn cục 7 thuong | 辛卯/戊戌 | Thiên Phụ/Đỗ môn | 2 | 8:Tử môn+Huyền Vũ; 3:Kinh môn+Bạch Hổ |
| E14 B24 | siêu thần xấp xỉ | 2013-07-24 20:41 | Đại thử âm độn cục 4 ha | 辛卯/戊戌 | Thiên Bồng/Hưu môn | 2 | 3:Kinh môn+Đằng Xà; 7:Thương môn+Huyền Vũ |
| C14 B64 | sách bổ | 2014-03-21 20:41 | Xuân phân dương độn cục 3 thuong | 辛卯/戊戌 | Thiên Tâm/Khai môn | 1 | 7:Thương môn+Bạch Hổ |
| C14 B64 | siêu thần xấp xỉ | 2014-03-21 20:41 | Xuân phân dương độn cục 6 ha | 辛卯/戊戌 | Thiên Anh/Cảnh môn | 0 | không đặc trưng rubric |
- Đọc đảng thế: Hai cách cùng cho sự kiện cao hơn đối chứng; đảng hung tụ rõ hơn ở bàn sự kiện trong cặp này, nhưng một cặp không đủ kết luận vượt nền. Đặc trưng sự kiện sách bổ: 8:Tử môn+Huyền Vũ; 3:Kinh môn+Bạch Hổ; đối chứng sách bổ: 7:Thương môn+Bạch Hổ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 15 — Ladbroke Grove rail crash (London, UK)
- Sự kiện 1999-10-05 08:11; đối chứng 2000-04-12 08:11 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -1; siêu thần = +2.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E15 B51 | sách bổ | 1999-10-05 08:11 | Thu phân âm độn cục 1 trung | 庚寅/庚辰 | Thiên Anh/Cảnh môn | 2 | 1:Kinh môn+Đằng Xà; 9:Thương môn+Huyền Vũ |
| E15 B51 | siêu thần xấp xỉ | 1999-10-05 08:11 | Thu phân âm độn cục 4 ha | 庚寅/庚辰 | Thiên Xung/Thương môn | 3 | 1:Kinh môn+Huyền Vũ; 1:Canh+Kinh môn; 9:Thương môn+Đằng Xà |
| C15 B07 | sách bổ | 2000-04-12 08:11 | Thanh minh dương độn cục 4 thuong | 庚子/庚辰 | Thiên Nhuế/Tử môn | 3 | 1:Thương môn+Đằng Xà; 4:Tử môn+Bạch Hổ; 9:Kinh môn+Huyền Vũ |
| C15 B07 | siêu thần xấp xỉ | 2000-04-12 08:11 | Thanh minh dương độn cục 1 trung | 庚子/庚辰 | Thiên Nhuế/Tử môn | 1 | 4:Tử môn+Đằng Xà |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 1:Kinh môn+Đằng Xà; 9:Thương môn+Huyền Vũ; đối chứng sách bổ: 1:Thương môn+Đằng Xà; 4:Tử môn+Bạch Hổ; 9:Kinh môn+Huyền Vũ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 16 — Southall rail crash (London, UK)
- Sự kiện 1997-09-19 13:18; đối chứng 1997-11-04 13:18 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +3; siêu thần = +2.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E16 B33 | sách bổ | 1997-09-19 13:18 | Bạch lộ âm độn cục 9 thuong | 甲子/辛未 | Thiên Anh/Cảnh môn | 3 | 4:Thương môn+Bạch Hổ; 4:Bồng+Thương môn; 7:Tử môn+Đằng Xà |
| E16 B33 | siêu thần xấp xỉ | 1997-09-19 13:18 | Bạch lộ âm độn cục 9 thuong | 甲子/辛未 | Thiên Anh/Cảnh môn | 3 | 4:Thương môn+Bạch Hổ; 4:Bồng+Thương môn; 7:Tử môn+Đằng Xà |
| C16 B34 | sách bổ | 1997-11-04 13:18 | Sương giáng âm độn cục 2 ha | 庚戌/癸未 | Thiên Bồng/Hưu môn | 0 | không đặc trưng rubric |
| C16 B34 | siêu thần xấp xỉ | 1997-11-04 13:18 | Sương giáng âm độn cục 5 thuong | 庚戌/癸未 | Thiên Phụ/Đỗ môn | 1 | 8:Bồng+Thương môn |
- Đọc đảng thế: Hai cách cùng cho sự kiện cao hơn đối chứng; đảng hung tụ rõ hơn ở bàn sự kiện trong cặp này, nhưng một cặp không đủ kết luận vượt nền. Đặc trưng sự kiện sách bổ: 4:Thương môn+Bạch Hổ; 4:Bồng+Thương môn; 7:Tử môn+Đằng Xà; đối chứng sách bổ: không đặc trưng rubric.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 17 — Clapham Junction rail crash (London, UK)
- Sự kiện 1988-12-12 08:10; đối chứng 1989-08-19 08:10 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +2; siêu thần = -1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E17 B46 | sách bổ | 1988-12-12 08:10 | Đại tuyết âm độn cục 1 ha | 辛丑/壬辰 | Thiên Nhậm/Sinh môn | 2 | 3:Thương môn+Huyền Vũ; 7:Kinh môn+Đằng Xà |
| E17 B46 | siêu thần xấp xỉ | 1988-12-12 08:10 | Đại tuyết âm độn cục 7 trung | 辛丑/壬辰 | Thiên Nhuế/Tử môn | 3 | 2:Tử môn+Huyền Vũ; 2:Bồng+Tử môn; 7:Kinh môn+Bạch Hổ |
| C17 B41 | sách bổ | 1989-08-19 08:10 | Lập thu âm độn cục 5 trung | 辛亥/壬辰 | Thiên Xung/Thương môn | 0 | không đặc trưng rubric |
| C17 B41 | siêu thần xấp xỉ | 1989-08-19 08:10 | Lập thu âm độn cục 2 thuong | 辛亥/壬辰 | Thiên Anh/Cảnh môn | 4 | 3:Thương môn+Bạch Hổ; 3:Bồng+Thương môn; 2:Tử môn+Đằng Xà; 7:Canh+Kinh môn |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 3:Thương môn+Huyền Vũ; 7:Kinh môn+Đằng Xà; đối chứng sách bổ: không đặc trưng rubric.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 18 — Moorgate tube crash (London, UK)
- Sự kiện 1975-02-28 08:46; đối chứng 1975-11-08 08:46 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +1; siêu thần = -1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E18 B62 | sách bổ | 1975-02-28 08:46 | Vũ thủy dương độn cục 6 trung | 乙巳/庚辰 | Thiên Trụ/Kinh môn | 2 | 4:Bồng+Tử môn; 9:Canh+Kinh môn |
| E18 B62 | siêu thần xấp xỉ | 1975-02-28 08:46 | Vũ thủy dương độn cục 3 ha | 乙巳/庚辰 | Thiên Phụ/Đỗ môn | 0 | không đặc trưng rubric |
| C18 B18 | sách bổ | 1975-11-08 08:46 | Sương giáng âm độn cục 5 thuong | 戊午/丙辰 | Thiên Anh/Cảnh môn | 1 | 9:Canh+Kinh môn |
| C18 B18 | siêu thần xấp xỉ | 1975-11-08 08:46 | Sương giáng âm độn cục 2 ha | 戊午/丙辰 | Thiên Tâm/Khai môn | 1 | 1:Canh+Thương môn |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 4:Bồng+Tử môn; 9:Canh+Kinh môn; đối chứng sách bổ: 9:Canh+Kinh môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 19 — Ufa train disaster (Ufa, Russia)
- Sự kiện 1989-06-04 01:15; đối chứng 1989-09-12 01:15 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -2; siêu thần = -3.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E19 B61 | sách bổ | 1989-06-04 01:15 | Tiểu mãn dương độn cục 8 ha | 乙未/丁丑 | Thiên Anh/Cảnh môn | 2 | 8:Kinh môn+Bạch Hổ; 8:Canh+Kinh môn |
| E19 B61 | siêu thần xấp xỉ | 1989-06-04 01:15 | Tiểu mãn dương độn cục 5 thuong | 乙未/丁丑 | Thiên Tâm/Khai môn | 1 | 8:Kinh môn+Bạch Hổ |
| C19 B78 | sách bổ | 1989-09-12 01:15 | Bạch lộ âm độn cục 3 trung | 乙亥/丁丑 | Thiên Nhuế/Tử môn | 4 | 3:Tử môn+Huyền Vũ; 3:Canh+Tử môn; 3:Bồng+Tử môn; 4:Kinh môn+Bạch Hổ |
| C19 B78 | siêu thần xấp xỉ | 1989-09-12 01:15 | Bạch lộ âm độn cục 6 ha | 乙亥/丁丑 | Thiên Nhuế/Tử môn | 4 | 3:Canh+Tử môn; 4:Kinh môn+Đằng Xà; 6:Thương môn+Huyền Vũ; 6:Bồng+Thương môn |
- Đọc đảng thế: Hai cách cùng cho đối chứng cao hơn sự kiện; đây là phản ý tứ của rubric, giữ nguyên làm ca ngược. Đặc trưng sự kiện sách bổ: 8:Kinh môn+Bạch Hổ; 8:Canh+Kinh môn; đối chứng sách bổ: 3:Tử môn+Huyền Vũ; 3:Canh+Tử môn; 3:Bồng+Tử môn; 4:Kinh môn+Bạch Hổ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 20 — Bologna station bombing (Bologna, Italy)
- Sự kiện 1980-08-02 10:25; đối chứng 1981-02-24 10:25 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +2; siêu thần = +0.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E20 B38 | sách bổ | 1980-08-02 10:25 | Đại thử âm độn cục 4 ha | 丁未/乙巳 | Thiên Anh/Cảnh môn | 3 | 8:Thương môn+Bạch Hổ; 8:Bồng+Thương môn; 9:Tử môn+Đằng Xà |
| E20 B38 | siêu thần xấp xỉ | 1980-08-02 10:25 | Đại thử âm độn cục 4 ha | 丁未/乙巳 | Thiên Anh/Cảnh môn | 3 | 8:Thương môn+Bạch Hổ; 8:Bồng+Thương môn; 9:Tử môn+Đằng Xà |
| C20 B47 | sách bổ | 1981-02-24 10:25 | Vũ thủy dương độn cục 9 thuong | 癸酉/丁巳 | Thiên Nhuế/Tử môn | 1 | 1:Tử môn+Đằng Xà |
| C20 B47 | siêu thần xấp xỉ | 1981-02-24 10:25 | Vũ thủy dương độn cục 3 ha | 癸酉/丁巳 | Thiên Nhậm/Sinh môn | 3 | 1:Tử môn+Bạch Hổ; 8:Kinh môn+Huyền Vũ; 2:Thương môn+Đằng Xà |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 8:Thương môn+Bạch Hổ; 8:Bồng+Thương môn; 9:Tử môn+Đằng Xà; đối chứng sách bổ: 1:Tử môn+Đằng Xà.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 21 — Lockerbie bombing (Lockerbie, Scotland)
- Sự kiện 1988-12-21 19:03; đối chứng 1989-03-28 19:03 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +0; siêu thần = +1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E21 B30 | sách bổ | 1988-12-21 19:03 | Đại tuyết âm độn cục 1 ha | 庚戌/丙戌 | Thiên Nhậm/Sinh môn | 0 | không đặc trưng rubric |
| E21 B30 | siêu thần xấp xỉ | 1988-12-21 19:03 | Đại tuyết âm độn cục 4 thuong | 庚戌/丙戌 | Thiên Nhuế/Tử môn | 1 | 4:Tử môn+Bạch Hổ |
| C21 B37 | sách bổ | 1989-03-28 19:03 | Xuân phân dương độn cục 9 trung | 丁亥/庚戌 | Thiên Phụ/Đỗ môn | 0 | không đặc trưng rubric |
| C21 B37 | siêu thần xấp xỉ | 1989-03-28 19:03 | Xuân phân dương độn cục 9 trung | 丁亥/庚戌 | Thiên Phụ/Đỗ môn | 0 | không đặc trưng rubric |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: không đặc trưng rubric; đối chứng sách bổ: không đặc trưng rubric.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 22 — Air India Flight 182 (Atlantic Ocean)
- Sự kiện 1985-06-23 07:14; đối chứng 1985-10-06 07:14 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +2; siêu thần = +1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E22 B11 | sách bổ | 1985-06-23 07:14 | Hạ chí âm độn cục 3 trung | 癸巳/丙辰 | Thiên Trụ/Kinh môn | 2 | 1:Thương môn+Huyền Vũ; 9:Kinh môn+Đằng Xà |
| E22 B11 | siêu thần xấp xỉ | 1985-06-23 07:14 | Hạ chí âm độn cục 9 thuong | 癸巳/丙辰 | Thiên Phụ/Đỗ môn | 3 | 1:Thương môn+Huyền Vũ; 1:Canh+Thương môn; 9:Kinh môn+Đằng Xà |
| C22 B56 | sách bổ | 1985-10-06 07:14 | Thu phân âm độn cục 1 trung | 戊寅/丙辰 | Thiên Nhuế/Tử môn | 0 | không đặc trưng rubric |
| C22 B56 | siêu thần xấp xỉ | 1985-10-06 07:14 | Thu phân âm độn cục 7 thuong | 戊寅/丙辰 | Thiên Nhuế/Tử môn | 2 | 1:Thương môn+Bạch Hổ; 4:Tử môn+Đằng Xà |
- Đọc đảng thế: Hai cách cùng cho sự kiện cao hơn đối chứng; đảng hung tụ rõ hơn ở bàn sự kiện trong cặp này, nhưng một cặp không đủ kết luận vượt nền. Đặc trưng sự kiện sách bổ: 1:Thương môn+Huyền Vũ; 9:Kinh môn+Đằng Xà; đối chứng sách bổ: không đặc trưng rubric.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 23 — Korean Air Lines Flight 007 (Sakhalin, Russia)
- Sự kiện 1983-09-01 03:26; đối chứng 1984-05-12 03:26 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -2; siêu thần = -1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E23 B09 | sách bổ | 1983-09-01 03:26 | Xử thử âm độn cục 7 ha | 壬辰/壬寅 | Thiên Phụ/Đỗ môn | 2 | 2:Tử môn+Huyền Vũ; 7:Kinh môn+Bạch Hổ |
| E23 B09 | siêu thần xấp xỉ | 1983-09-01 03:26 | Xử thử âm độn cục 7 ha | 壬辰/壬寅 | Thiên Phụ/Đỗ môn | 2 | 2:Tử môn+Huyền Vũ; 7:Kinh môn+Bạch Hổ |
| C23 B74 | sách bổ | 1984-05-12 03:26 | Lập hạ dương độn cục 4 thuong | 丙午/庚寅 | Thiên Tâm/Khai môn | 4 | 1:Thương môn+Đằng Xà; 1:Bồng+Thương môn; 4:Tử môn+Bạch Hổ; 9:Kinh môn+Huyền Vũ |
| C23 B74 | siêu thần xấp xỉ | 1984-05-12 03:26 | Lập hạ dương độn cục 7 ha | 丙午/庚寅 | Thiên Anh/Cảnh môn | 3 | 1:Thương môn+Bạch Hổ; 1:Bồng+Thương môn; 9:Canh+Kinh môn |
- Đọc đảng thế: Hai cách cùng cho đối chứng cao hơn sự kiện; đây là phản ý tứ của rubric, giữ nguyên làm ca ngược. Đặc trưng sự kiện sách bổ: 2:Tử môn+Huyền Vũ; 7:Kinh môn+Bạch Hổ; đối chứng sách bổ: 1:Thương môn+Đằng Xà; 1:Bồng+Thương môn; 4:Tử môn+Bạch Hổ; 9:Kinh môn+Huyền Vũ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 24 — United Airlines Flight 232 (Sioux City, USA)
- Sự kiện 1989-07-19 16:00; đối chứng 1990-04-23 16:00 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +1; siêu thần = +1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E24 B21 | sách bổ | 1989-07-19 16:00 | Tiểu thử âm độn cục 5 ha | 庚辰/甲申 | Thiên Xung/Thương môn | 3 | 3:Canh+Thương môn; 2:Tử môn+Huyền Vũ; 7:Kinh môn+Bạch Hổ |
| E24 B21 | siêu thần xấp xỉ | 1989-07-19 16:00 | Tiểu thử âm độn cục 8 thuong | 庚辰/甲申 | Thiên Tâm/Khai môn | 2 | 3:Thương môn+Huyền Vũ; 7:Kinh môn+Đằng Xà |
| C24 B77 | sách bổ | 1990-04-23 16:00 | Cốc vũ dương độn cục 5 thuong | 戊午/庚申 | Thiên Bồng/Hưu môn | 2 | 4:Tử môn+Huyền Vũ; 9:Canh+Kinh môn |
| C24 B77 | siêu thần xấp xỉ | 1990-04-23 16:00 | Cốc vũ dương độn cục 8 ha | 戊午/庚申 | Thiên Phụ/Đỗ môn | 1 | 9:Kinh môn+Bạch Hổ |
- Đọc đảng thế: Hai cách cùng cho sự kiện cao hơn đối chứng; đảng hung tụ rõ hơn ở bàn sự kiện trong cặp này, nhưng một cặp không đủ kết luận vượt nền. Đặc trưng sự kiện sách bổ: 3:Canh+Thương môn; 2:Tử môn+Huyền Vũ; 7:Kinh môn+Bạch Hổ; đối chứng sách bổ: 4:Tử môn+Huyền Vũ; 9:Canh+Kinh môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 25 — Japan Air Lines Flight 123 (Gunma, Japan)
- Sự kiện 1985-08-12 18:56; đối chứng 1985-12-18 18:56 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -1; siêu thần = -1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E25 B04 | sách bổ | 1985-08-12 18:56 | Lập thu âm độn cục 8 ha | 癸未/辛酉 | Thiên Xung/Thương môn | 1 | 4:Bồng+Thương môn |
| E25 B04 | siêu thần xấp xỉ | 1985-08-12 18:56 | Lập thu âm độn cục 5 trung | 癸未/辛酉 | Thiên Anh/Cảnh môn | 1 | 4:Canh+Thương môn |
| C25 B65 | sách bổ | 1985-12-18 18:56 | Đại tuyết âm độn cục 4 thuong | 辛卯/丁酉 | Thiên Bồng/Hưu môn | 2 | 3:Tử môn+Bạch Hổ; 4:Canh+Kinh môn |
| C25 B65 | siêu thần xấp xỉ | 1985-12-18 18:56 | Đại tuyết âm độn cục 1 ha | 辛卯/丁酉 | Thiên Trụ/Kinh môn | 2 | 3:Tử môn+Đằng Xà; 6:Thương môn+Bạch Hổ |
- Đọc đảng thế: Hai cách cùng cho đối chứng cao hơn sự kiện; đây là phản ý tứ của rubric, giữ nguyên làm ca ngược. Đặc trưng sự kiện sách bổ: 4:Bồng+Thương môn; đối chứng sách bổ: 3:Tử môn+Bạch Hổ; 4:Canh+Kinh môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 26 — Turkish Airlines Flight 981 (Ermenonville, France)
- Sự kiện 1974-03-03 12:32; đối chứng 1974-11-01 12:32 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +0; siêu thần = +1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E26 B29 | sách bổ | 1974-03-03 12:32 | Vũ thủy dương độn cục 9 thuong | 癸卯/戊午 | Thiên Nhuế/Tử môn | 1 | 8:Tử môn+Huyền Vũ |
| E26 B29 | siêu thần xấp xỉ | 1974-03-03 12:32 | Vũ thủy dương độn cục 3 ha | 癸卯/戊午 | Thiên Nhậm/Sinh môn | 2 | 8:Bồng+Tử môn; 7:Thương môn+Bạch Hổ |
| C26 B20 | sách bổ | 1974-11-01 12:32 | Sương giáng âm độn cục 5 thuong | 丙午/甲午 | Thiên Nhuế/Tử môn | 1 | 3:Canh+Thương môn |
| C26 B20 | siêu thần xấp xỉ | 1974-11-01 12:32 | Sương giáng âm độn cục 2 ha | 丙午/甲午 | Thiên Nhậm/Sinh môn | 1 | 2:Tử môn+Bạch Hổ |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 8:Tử môn+Huyền Vũ; đối chứng sách bổ: 3:Canh+Thương môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 27 — American Airlines Flight 191 (Chicago, USA)
- Sự kiện 1979-05-25 15:04; đối chứng 1979-07-21 15:04 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +1; siêu thần = +1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E27 B35 | sách bổ | 1979-05-25 15:04 | Tiểu mãn dương độn cục 8 ha | 壬辰/戊申 | Thiên Xung/Thương môn | 2 | 3:Kinh môn+Đằng Xà; 7:Thương môn+Huyền Vũ |
| E27 B35 | siêu thần xấp xỉ | 1979-05-25 15:04 | Tiểu mãn dương độn cục 8 ha | 壬辰/戊申 | Thiên Xung/Thương môn | 2 | 3:Kinh môn+Đằng Xà; 7:Thương môn+Huyền Vũ |
| C27 B16 | sách bổ | 1979-07-21 15:04 | Tiểu thử âm độn cục 5 ha | 己丑/壬申 | Thiên Nhuế/Tử môn | 1 | 2:Canh+Tử môn |
| C27 B16 | siêu thần xấp xỉ | 1979-07-21 15:04 | Tiểu thử âm độn cục 5 ha | 己丑/壬申 | Thiên Nhuế/Tử môn | 1 | 2:Canh+Tử môn |
- Đọc đảng thế: Hai cách cùng cho sự kiện cao hơn đối chứng; đảng hung tụ rõ hơn ở bàn sự kiện trong cặp này, nhưng một cặp không đủ kết luận vượt nền. Đặc trưng sự kiện sách bổ: 3:Kinh môn+Đằng Xà; 7:Thương môn+Huyền Vũ; đối chứng sách bổ: 2:Canh+Tử môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 28 — PSA Flight 182 (San Diego, USA)
- Sự kiện 1978-09-25 09:01; đối chứng 1978-12-20 09:01 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -3; siêu thần = +2.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E28 B71 | sách bổ | 1978-09-25 09:01 | Thu phân âm độn cục 1 trung | 庚寅/辛巳 | Thiên Anh/Cảnh môn | 1 | 4:Canh+Thương môn |
| E28 B71 | siêu thần xấp xỉ | 1978-09-25 09:01 | Thu phân âm độn cục 4 ha | 庚寅/辛巳 | Thiên Xung/Thương môn | 4 | 4:Thương môn+Huyền Vũ; 4:Canh+Thương môn; 7:Bồng+Tử môn; 6:Kinh môn+Đằng Xà |
| C28 B02 | sách bổ | 1978-12-20 09:01 | Đại tuyết âm độn cục 1 ha | 丙辰/癸巳 | Thiên Nhậm/Sinh môn | 4 | 8:Thương môn+Bạch Hổ; 9:Tử môn+Đằng Xà; 9:Bồng+Tử môn; 2:Canh+Kinh môn |
| C28 B02 | siêu thần xấp xỉ | 1978-12-20 09:01 | Đại tuyết âm độn cục 7 trung | 丙辰/癸巳 | Thiên Nhuế/Tử môn | 2 | 8:Thương môn+Bạch Hổ; 9:Tử môn+Đằng Xà |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 4:Canh+Thương môn; đối chứng sách bổ: 8:Thương môn+Bạch Hổ; 9:Tử môn+Đằng Xà; 9:Bồng+Tử môn; 2:Canh+Kinh môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 29 — Air France Flight 447 (Atlantic Ocean)
- Sự kiện 2009-06-01 02:14; đối chứng 2009-08-23 02:14 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +1; siêu thần = +1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E29 B70 | sách bổ | 2009-06-01 02:14 | Tiểu mãn dương độn cục 8 ha | 丁丑/辛丑 | Thiên Nhuế/Tử môn | 1 | 8:Thương môn+Bạch Hổ |
| E29 B70 | siêu thần xấp xỉ | 2009-06-01 02:14 | Tiểu mãn dương độn cục 8 ha | 丁丑/辛丑 | Thiên Nhuế/Tử môn | 1 | 8:Thương môn+Bạch Hổ |
| C29 B66 | sách bổ | 2009-08-23 02:14 | Lập thu âm độn cục 2 thuong | 庚子/丁丑 | Thiên Bồng/Hưu môn | 0 | không đặc trưng rubric |
| C29 B66 | siêu thần xấp xỉ | 2009-08-23 02:14 | Lập thu âm độn cục 5 trung | 庚子/丁丑 | Thiên Phụ/Đỗ môn | 0 | không đặc trưng rubric |
- Đọc đảng thế: Hai cách cùng cho sự kiện cao hơn đối chứng; đảng hung tụ rõ hơn ở bàn sự kiện trong cặp này, nhưng một cặp không đủ kết luận vượt nền. Đặc trưng sự kiện sách bổ: 8:Thương môn+Bạch Hổ; đối chứng sách bổ: không đặc trưng rubric.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 30 — Germanwings Flight 9525 (French Alps)
- Sự kiện 2015-03-24 10:41; đối chứng 2015-12-17 10:41 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -3; siêu thần = -3.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E30 B32 | sách bổ | 2015-03-24 10:41 | Xuân phân dương độn cục 9 trung | 己亥/己巳 | Thiên Anh/Cảnh môn | 0 | không đặc trưng rubric |
| E30 B32 | siêu thần xấp xỉ | 2015-03-24 10:41 | Xuân phân dương độn cục 9 trung | 己亥/己巳 | Thiên Anh/Cảnh môn | 0 | không đặc trưng rubric |
| C30 B63 | sách bổ | 2015-12-17 10:41 | Đại tuyết âm độn cục 4 thuong | 丁卯/乙巳 | Thiên Anh/Cảnh môn | 3 | 8:Thương môn+Bạch Hổ; 8:Bồng+Thương môn; 9:Tử môn+Đằng Xà |
| C30 B63 | siêu thần xấp xỉ | 2015-12-17 10:41 | Đại tuyết âm độn cục 4 thuong | 丁卯/乙巳 | Thiên Anh/Cảnh môn | 3 | 8:Thương môn+Bạch Hổ; 8:Bồng+Thương môn; 9:Tử môn+Đằng Xà |
- Đọc đảng thế: Hai cách cùng cho đối chứng cao hơn sự kiện; đây là phản ý tứ của rubric, giữ nguyên làm ca ngược. Đặc trưng sự kiện sách bổ: không đặc trưng rubric; đối chứng sách bổ: 8:Thương môn+Bạch Hổ; 8:Bồng+Thương môn; 9:Tử môn+Đằng Xà.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 31 — Ethiopian Airlines Flight 302 (Bishoftu, Ethiopia)
- Sự kiện 2019-03-10 08:44; đối chứng 2019-08-04 08:44 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +1; siêu thần = +2.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E31 B67 | sách bổ | 2019-03-10 08:44 | Kinh trập dương độn cục 1 thuong | 丙午/壬辰 | Thiên Xung/Thương môn | 3 | 3:Thương môn+Huyền Vũ; 2:Canh+Tử môn; 7:Kinh môn+Đằng Xà |
| E31 B67 | siêu thần xấp xỉ | 2019-03-10 08:44 | Kinh trập dương độn cục 4 ha | 丙午/壬辰 | Thiên Tâm/Khai môn | 4 | 3:Thương môn+Đằng Xà; 3:Bồng+Thương môn; 2:Tử môn+Bạch Hổ; 7:Kinh môn+Huyền Vũ |
| C31 B27 | sách bổ | 2019-08-04 08:44 | Đại thử âm độn cục 7 thuong | 癸酉/丙辰 | Thiên Nhuế/Tử môn | 2 | 1:Thương môn+Bạch Hổ; 4:Tử môn+Đằng Xà |
| C31 B27 | siêu thần xấp xỉ | 2019-08-04 08:44 | Đại thử âm độn cục 4 ha | 癸酉/丙辰 | Thiên Nhậm/Sinh môn | 2 | 4:Tử môn+Bạch Hổ; 4:Canh+Tử môn |
- Đọc đảng thế: Hai cách cùng cho sự kiện cao hơn đối chứng; đảng hung tụ rõ hơn ở bàn sự kiện trong cặp này, nhưng một cặp không đủ kết luận vượt nền. Đặc trưng sự kiện sách bổ: 3:Thương môn+Huyền Vũ; 2:Canh+Tử môn; 7:Kinh môn+Đằng Xà; đối chứng sách bổ: 1:Thương môn+Bạch Hổ; 4:Tử môn+Đằng Xà.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 32 — Lion Air Flight 610 (Java Sea)
- Sự kiện 2018-10-29 06:31; đối chứng 2019-03-18 06:31 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -3; siêu thần = -3.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E32 B42 | sách bổ | 2018-10-29 06:31 | Sương giáng âm độn cục 5 thuong | 甲午/丁卯 | Thiên Nhuế/Tử môn | 0 | không đặc trưng rubric |
| E32 B42 | siêu thần xấp xỉ | 2018-10-29 06:31 | Sương giáng âm độn cục 5 thuong | 甲午/丁卯 | Thiên Nhuế/Tử môn | 0 | không đặc trưng rubric |
| C32 B10 | sách bổ | 2019-03-18 06:31 | Kinh trập dương độn cục 7 trung | 甲寅/丁卯 | Thiên Trụ/Kinh môn | 3 | 1:Tử môn+Huyền Vũ; 8:Canh+Kinh môn; 2:Bồng+Thương môn |
| C32 B10 | siêu thần xấp xỉ | 2019-03-18 06:31 | Kinh trập dương độn cục 7 trung | 甲寅/丁卯 | Thiên Trụ/Kinh môn | 3 | 1:Tử môn+Huyền Vũ; 8:Canh+Kinh môn; 2:Bồng+Thương môn |
- Đọc đảng thế: Hai cách cùng cho đối chứng cao hơn sự kiện; đây là phản ý tứ của rubric, giữ nguyên làm ca ngược. Đặc trưng sự kiện sách bổ: không đặc trưng rubric; đối chứng sách bổ: 1:Tử môn+Huyền Vũ; 8:Canh+Kinh môn; 2:Bồng+Thương môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 33 — Costa Concordia disaster (Giglio, Italy)
- Sự kiện 2012-01-13 21:45; đối chứng 2012-11-03 21:45 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +2; siêu thần = -1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E33 B12 | sách bổ | 2012-01-13 21:45 | Tiểu hàn dương độn cục 2 thuong | 癸酉/癸亥 | Thiên Trụ/Kinh môn | 3 | 4:Thương môn+Huyền Vũ; 4:Canh+Thương môn; 6:Kinh môn+Đằng Xà |
| E33 B12 | siêu thần xấp xỉ | 2012-01-13 21:45 | Tiểu hàn dương độn cục 5 ha | 癸酉/癸亥 | Thiên Bồng/Hưu môn | 1 | 7:Canh+Tử môn |
| C33 B44 | sách bổ | 2012-11-03 21:45 | Sương giáng âm độn cục 2 ha | 戊辰/癸亥 | Thiên Tâm/Khai môn | 1 | 9:Canh+Tử môn |
| C33 B44 | siêu thần xấp xỉ | 2012-11-03 21:45 | Sương giáng âm độn cục 8 trung | 戊辰/癸亥 | Thiên Xung/Thương môn | 2 | 8:Thương môn+Đằng Xà; 2:Kinh môn+Huyền Vũ |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 4:Thương môn+Huyền Vũ; 4:Canh+Thương môn; 6:Kinh môn+Đằng Xà; đối chứng sách bổ: 9:Canh+Tử môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 34 — Herald of Free Enterprise (Zeebrugge, Belgium)
- Sự kiện 1987-03-06 19:28; đối chứng 1987-10-18 19:28 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +1; siêu thần = +1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E34 B22 | sách bổ | 1987-03-06 19:28 | Kinh trập dương độn cục 7 trung | 甲寅/甲戌 | Thiên Nhậm/Sinh môn | 3 | 3:Thương môn+Đằng Xà; 2:Tử môn+Bạch Hổ; 7:Kinh môn+Huyền Vũ |
| E34 B22 | siêu thần xấp xỉ | 1987-03-06 19:28 | Kinh trập dương độn cục 7 trung | 甲寅/甲戌 | Thiên Nhậm/Sinh môn | 3 | 3:Thương môn+Đằng Xà; 2:Tử môn+Bạch Hổ; 7:Kinh môn+Huyền Vũ |
| C34 B05 | sách bổ | 1987-10-18 19:28 | Hàn lộ âm độn cục 6 thuong | 庚子/丙戌 | Thiên Phụ/Đỗ môn | 2 | 1:Thương môn+Đằng Xà; 9:Kinh môn+Huyền Vũ |
| C34 B05 | siêu thần xấp xỉ | 1987-10-18 19:28 | Hàn lộ âm độn cục 9 trung | 庚子/丙戌 | Thiên Trụ/Kinh môn | 2 | 1:Thương môn+Huyền Vũ; 9:Kinh môn+Đằng Xà |
- Đọc đảng thế: Hai cách cùng cho sự kiện cao hơn đối chứng; đảng hung tụ rõ hơn ở bàn sự kiện trong cặp này, nhưng một cặp không đủ kết luận vượt nền. Đặc trưng sự kiện sách bổ: 3:Thương môn+Đằng Xà; 2:Tử môn+Bạch Hổ; 7:Kinh môn+Huyền Vũ; đối chứng sách bổ: 1:Thương môn+Đằng Xà; 9:Kinh môn+Huyền Vũ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 35 — Estonia ferry disaster (Baltic Sea)
- Sự kiện 1994-09-28 01:50; đối chứng 1994-12-19 01:50 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -2; siêu thần = -2.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E35 B19 | sách bổ | 1994-09-28 01:50 | Thu phân âm độn cục 1 trung | 丁巳/辛丑 | Thiên Trụ/Kinh môn | 0 | không đặc trưng rubric |
| E35 B19 | siêu thần xấp xỉ | 1994-09-28 01:50 | Thu phân âm độn cục 1 trung | 丁巳/辛丑 | Thiên Trụ/Kinh môn | 0 | không đặc trưng rubric |
| C35 B68 | sách bổ | 1994-12-19 01:50 | Đại tuyết âm độn cục 4 thuong | 己卯/乙丑 | Thiên Phụ/Đỗ môn | 2 | 8:Thương môn+Bạch Hổ; 9:Tử môn+Đằng Xà |
| C35 B68 | siêu thần xấp xỉ | 1994-12-19 01:50 | Đại tuyết âm độn cục 4 thuong | 己卯/乙丑 | Thiên Phụ/Đỗ môn | 2 | 8:Thương môn+Bạch Hổ; 9:Tử môn+Đằng Xà |
- Đọc đảng thế: Hai cách cùng cho đối chứng cao hơn sự kiện; đây là phản ý tứ của rubric, giữ nguyên làm ca ngược. Đặc trưng sự kiện sách bổ: không đặc trưng rubric; đối chứng sách bổ: 8:Thương môn+Bạch Hổ; 9:Tử môn+Đằng Xà.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 36 — Dona Paz disaster (Tablas Strait, Philippines)
- Sự kiện 1987-12-20 22:30; đối chứng 1988-07-22 22:30 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +2; siêu thần = +1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E36 B39 | sách bổ | 1987-12-20 22:30 | Đại tuyết âm độn cục 4 thuong | 癸卯/癸亥 | Thiên Nhậm/Sinh môn | 3 | 9:Tử môn+Huyền Vũ; 2:Kinh môn+Bạch Hổ; 2:Canh+Kinh môn |
| E36 B39 | siêu thần xấp xỉ | 1987-12-20 22:30 | Đại tuyết âm độn cục 1 ha | 癸卯/癸亥 | Thiên Nhuế/Tử môn | 3 | 8:Thương môn+Bạch Hổ; 8:Canh+Thương môn; 9:Tử môn+Đằng Xà |
| C36 B36 | sách bổ | 1988-07-22 22:30 | Tiểu thử âm độn cục 2 trung | 戊寅/癸亥 | Thiên Tâm/Khai môn | 1 | 9:Canh+Tử môn |
| C36 B36 | siêu thần xấp xỉ | 1988-07-22 22:30 | Tiểu thử âm độn cục 8 thuong | 戊寅/癸亥 | Thiên Xung/Thương môn | 2 | 8:Thương môn+Đằng Xà; 2:Kinh môn+Huyền Vũ |
- Đọc đảng thế: Hai cách cùng cho sự kiện cao hơn đối chứng; đảng hung tụ rõ hơn ở bàn sự kiện trong cặp này, nhưng một cặp không đủ kết luận vượt nền. Đặc trưng sự kiện sách bổ: 9:Tử môn+Huyền Vũ; 2:Kinh môn+Bạch Hổ; 2:Canh+Kinh môn; đối chứng sách bổ: 9:Canh+Tử môn.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 37 — Kursk submarine disaster (Barents Sea)
- Sự kiện 2000-08-12 11:28; đối chứng 2000-10-02 11:28 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +1; siêu thần = -2.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E37 B13 | sách bổ | 2000-08-12 11:28 | Lập thu âm độn cục 5 trung | 壬寅/丙午 | Thiên Bồng/Hưu môn | 1 | 1:Canh+Thương môn |
| E37 B13 | siêu thần xấp xỉ | 2000-08-12 11:28 | Lập thu âm độn cục 5 trung | 壬寅/丙午 | Thiên Bồng/Hưu môn | 1 | 1:Canh+Thương môn |
| C37 B54 | sách bổ | 2000-10-02 11:28 | Thu phân âm độn cục 1 trung | 癸巳/戊午 | Thiên Nhuế/Tử môn | 0 | không đặc trưng rubric |
| C37 B54 | siêu thần xấp xỉ | 2000-10-02 11:28 | Thu phân âm độn cục 7 thuong | 癸巳/戊午 | Thiên Nhuế/Tử môn | 3 | 8:Tử môn+Huyền Vũ; 8:Bồng+Tử môn; 3:Kinh môn+Bạch Hổ |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 1:Canh+Thương môn; đối chứng sách bổ: không đặc trưng rubric.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 38 — West Fertilizer Company explosion (West, Texas, USA)
- Sự kiện 2013-04-17 19:50; đối chứng 2013-06-08 19:50 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = +1; siêu thần = +1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E38 B14 | sách bổ | 2013-04-17 19:50 | Thanh minh dương độn cục 7 ha | 癸丑/壬戌 | Thiên Xung/Thương môn | 2 | 3:Thương môn+Huyền Vũ; 7:Kinh môn+Đằng Xà |
| E38 B14 | siêu thần xấp xỉ | 2013-04-17 19:50 | Thanh minh dương độn cục 1 trung | 癸丑/壬戌 | Thiên Tâm/Khai môn | 2 | 3:Thương môn+Huyền Vũ; 7:Kinh môn+Đằng Xà |
| C38 B43 | sách bổ | 2013-06-08 19:50 | Mang chủng dương độn cục 3 trung | 乙巳/丙戌 | Thiên Nhuế/Tử môn | 1 | 9:Thương môn+Bạch Hổ |
| C38 B43 | siêu thần xấp xỉ | 2013-06-08 19:50 | Mang chủng dương độn cục 9 ha | 乙巳/丙戌 | Thiên Nhuế/Tử môn | 1 | 6:Tử môn+Đằng Xà |
- Đọc đảng thế: Hai cách cùng cho sự kiện cao hơn đối chứng; đảng hung tụ rõ hơn ở bàn sự kiện trong cặp này, nhưng một cặp không đủ kết luận vượt nền. Đặc trưng sự kiện sách bổ: 3:Thương môn+Huyền Vũ; 7:Kinh môn+Đằng Xà; đối chứng sách bổ: 9:Thương môn+Bạch Hổ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 39 — Tianjin explosions (Tianjin, China)
- Sự kiện 2015-08-12 23:30; đối chứng 2015-10-07 23:30 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -1; siêu thần = -2.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E39 B15 | sách bổ | 2015-08-12 23:30 | Lập thu âm độn cục 5 trung | 庚申/戊子 | Thiên Xung/Thương môn | 1 | 8:Tử môn+Bạch Hổ |
| E39 B15 | siêu thần xấp xỉ | 2015-08-12 23:30 | Lập thu âm độn cục 8 ha | 庚申/戊子 | Thiên Tâm/Khai môn | 1 | 8:Canh+Tử môn |
| C39 B45 | sách bổ | 2015-10-07 23:30 | Thu phân âm độn cục 4 ha | 丙辰/庚子 | Thiên Bồng/Hưu môn | 2 | 1:Kinh môn+Huyền Vũ; 9:Thương môn+Đằng Xà |
| C39 B45 | siêu thần xấp xỉ | 2015-10-07 23:30 | Thu phân âm độn cục 1 trung | 丙辰/庚子 | Thiên Trụ/Kinh môn | 3 | 1:Kinh môn+Đằng Xà; 9:Thương môn+Huyền Vũ; 9:Canh+Thương môn |
- Đọc đảng thế: Hai cách cùng cho đối chứng cao hơn sự kiện; đây là phản ý tứ của rubric, giữ nguyên làm ca ngược. Đặc trưng sự kiện sách bổ: 8:Tử môn+Bạch Hổ; đối chứng sách bổ: 1:Kinh môn+Huyền Vũ; 9:Thương môn+Đằng Xà.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Cặp 40 — Stava dam collapse (Stava, Italy)
- Sự kiện 1985-07-19 12:22; đối chứng 1986-03-30 12:22 cùng nơi cùng giờ địa phương. Chênh sách bổ sự kiện trừ đối chứng = -1; siêu thần = +1.
| Mã | Cách | Thời điểm | Tiết khí/độn/cục/nguyên | Can chi ngày/giờ | Trực phù/trực sử | Điểm | Đặc trưng rubric |
|---|---|---|---|---|---|---:|---|
| E40 B80 | sách bổ | 1985-07-19 12:22 | Tiểu thử âm độn cục 5 ha | 己未/庚午 | Thiên Nhuế/Tử môn | 1 | 6:Canh+Tử môn |
| E40 B80 | siêu thần xấp xỉ | 1985-07-19 12:22 | Tiểu thử âm độn cục 5 ha | 己未/庚午 | Thiên Nhuế/Tử môn | 1 | 6:Canh+Tử môn |
| C40 B06 | sách bổ | 1986-03-30 12:22 | Xuân phân dương độn cục 3 thuong | 癸酉/戊午 | Thiên Nhậm/Sinh môn | 2 | 8:Bồng+Tử môn; 7:Thương môn+Bạch Hổ |
| C40 B06 | siêu thần xấp xỉ | 1986-03-30 12:22 | Xuân phân dương độn cục 6 ha | 癸酉/戊午 | Thiên Nhuế/Tử môn | 0 | không đặc trưng rubric |
- Đọc đảng thế: Hai cách lệch chiều hoặc một cách hòa; biến thể định cục làm đổi kết luận cặp, không được chọn cách khớp nhãn sau khi mở nhãn. Đặc trưng sự kiện sách bổ: 6:Canh+Tử môn; đối chứng sách bổ: 8:Bồng+Tử môn; 7:Thương môn+Bạch Hổ.
- Biến thể cùng cấu hình: điểm chỉ đếm số cung tụ đảng hung; cùng cửa hung có thể là sự kiện, đối chứng, thuận một cách và ngược cách kia, nên phải đọc cùng cặp đối chứng và hai cách định cục, không đọc một bàn lẻ.

## Đọc ngang 40 cặp
- Cặp thuận cả hai cách, cặp ngược cả hai cách và cặp lệch cách phải đếm riêng ở file chấm điểm; bảng ca này giữ đủ để kiểm tra không chọn lọc.
- Cùng một cấu hình cửa hung hội thần hung xuất hiện ở cả sự kiện và đối chứng; khác biệt nằm ở số cung tụ đảng và bối cảnh thời điểm, không nằm ở sự hiện diện đơn lẻ của một cửa hung.
- Canh trên cửa hung và Thiên Bồng trên Tử/Thương là tượng bổ sung; khi chúng xuất hiện ở đối chứng điểm cao, đó là bằng chứng rubric báo động giả, không phải lỗi ghi nhãn tự động.
- Trực phù/trực sử đổi theo cục nên hai cách định cục không chỉ đổi một cung: toàn bộ đảng thế thiên bàn, cửa và thần có thể xoay khác, giải thích các cặp lệch chiều.
- Kết luận ca học: mẫu mở rộng không cho thấy đảng hung cơ học tách sự kiện khỏi đối chứng một cách ổn định; số AUC, hoán vị và ngưỡng cắt nằm ở TY_LE.md, file này không tự nâng một số cặp thuận thành quy luật.

## Giới hạn ca
- Giờ sự kiện cũ có thể lệch múi giờ lịch sử, giờ mùa hè và định nghĩa mốc; lệch qua ranh thời thần sẽ đổi bàn.
- Đối chứng cùng nơi cùng giờ nhưng khác mùa, khác ngày tuần và khác bối cảnh vận hành; nó kiểm phân biệt thời điểm, không kiểm mọi nguyên nhân sự kiện.
- Rubric chỉ đếm ba họ đặc trưng đã đăng ký; các lớp Kỳ Môn khác như dụng thần theo loại việc, không vong, mộ, phản ngâm, phục ngâm không nằm trong điểm này.
- Siêu thần là xấp xỉ đã đăng ký, nên kết quả của nó không bác bỏ mọi trường phái siêu thần tiếp khí đầy đủ; nó chỉ bác bỏ bản triển khai này trong mẫu này.
- Không dùng bảng ca để dự báo tai nạn cho người hoặc địa điểm thật; giá trị của file là kiểm định phương pháp và lưu ca ngược.

## Phụ lục đếm cặp và đặc trưng
- Chiều cặp sách bổ/siêu thần: thuận cả hai 10 cặp; ngược cả hai 8 cặp; sách bổ thuận siêu thần ngược 6; sách bổ ngược siêu thần thuận 4; hòa một cách 11; hòa cả hai 1. Tổng 40 cặp.
- Sách bổ đặc trưng sự kiện nổi: Kinh môn hội Đằng Xà 8, Thương môn hội Huyền Vũ 8, Canh trên Kinh môn 7, Kinh môn hội Bạch Hổ 7; đối chứng nổi: Kinh môn hội Huyền Vũ 8, Thương môn hội Đằng Xà 8, Thương môn hội Bạch Hổ 7.
- Siêu thần đặc trưng sự kiện nổi: Canh trên Thương môn 8, Kinh môn hội Đằng Xà 7, Thương môn hội Huyền Vũ 7; đối chứng nổi: Tử môn hội Đằng Xà 10, Thương môn hội Bạch Hổ 8, Bồng trên Thương môn 7.
- Không đặc trưng đơn lẻ nào chỉ xuất hiện ở sự kiện; mọi họ đặc trưng đều có ở đối chứng, nên Tượng pháp một tượng không đủ phân biệt, đảng thế phải xét tụ tán và vẫn chưa vượt nền trong mẫu này.
- Ca điểm cao ở đối chứng và ca điểm 0 ở sự kiện là phần dữ liệu quyết định giới hạn rubric; loại chúng sẽ làm tỷ lệ đẹp giả tạo và phá đăng ký trước.

## Chỉ mục cặp rút gọn
| Cặp | Sự kiện | Điểm sách bổ E/C | Điểm siêu thần E/C | Chiều |
|---|---|---|---|---|
| 01 | Texas City disaster | 3/3 | 1/3 | lệch/hòa một cách |
| 02 | Halifax Explosion | 1/1 | 1/0 | lệch/hòa một cách |
| 03 | Oppau explosion | 1/1 | 1/0 | lệch/hòa một cách |
| 04 | Seveso disaster | 3/2 | 1/1 | lệch/hòa một cách |
| 05 | Three Mile Island accident | 1/1 | 1/1 | hòa cả hai |
| 06 | Kyshtym disaster | 1/2 | 1/2 | ngược cả hai |
| 07 | Aberfan disaster | 2/2 | 1/2 | lệch/hòa một cách |
| 08 | Vajont dam disaster | 2/3 | 1/1 | lệch/hòa một cách |
| 09 | Sampoong Department Store collapse | 0/1 | 3/1 | lệch/hòa một cách |
| 10 | Hotel New World collapse | 2/1 | 1/2 | lệch/hòa một cách |
| 11 | Lac-Megantic rail disaster | 1/3 | 1/1 | lệch/hòa một cách |
| 12 | Graniteville train crash | 2/2 | 1/2 | lệch/hòa một cách |
| 13 | Chatsworth train collision | 3/1 | 0/1 | lệch/hòa một cách |
| 14 | Santiago de Compostela derailment | 2/1 | 2/0 | thuận cả hai |
| 15 | Ladbroke Grove rail crash | 2/3 | 3/1 | lệch/hòa một cách |
| 16 | Southall rail crash | 3/0 | 3/1 | thuận cả hai |
| 17 | Clapham Junction rail crash | 2/0 | 3/4 | lệch/hòa một cách |
| 18 | Moorgate tube crash | 2/1 | 0/1 | lệch/hòa một cách |
| 19 | Ufa train disaster | 2/4 | 1/4 | ngược cả hai |
| 20 | Bologna station bombing | 3/1 | 3/3 | lệch/hòa một cách |
| 21 | Lockerbie bombing | 0/0 | 1/0 | lệch/hòa một cách |
| 22 | Air India Flight 182 | 2/0 | 3/2 | thuận cả hai |
| 23 | Korean Air Lines Flight 007 | 2/4 | 2/3 | ngược cả hai |
| 24 | United Airlines Flight 232 | 3/2 | 2/1 | thuận cả hai |
| 25 | Japan Air Lines Flight 123 | 1/2 | 1/2 | ngược cả hai |
| 26 | Turkish Airlines Flight 981 | 1/1 | 2/1 | lệch/hòa một cách |
| 27 | American Airlines Flight 191 | 2/1 | 2/1 | thuận cả hai |
| 28 | PSA Flight 182 | 1/4 | 4/2 | lệch/hòa một cách |
| 29 | Air France Flight 447 | 1/0 | 1/0 | thuận cả hai |
| 30 | Germanwings Flight 9525 | 0/3 | 0/3 | ngược cả hai |
| 31 | Ethiopian Airlines Flight 302 | 3/2 | 4/2 | thuận cả hai |
| 32 | Lion Air Flight 610 | 0/3 | 0/3 | ngược cả hai |
| 33 | Costa Concordia disaster | 3/1 | 1/2 | lệch/hòa một cách |
| 34 | Herald of Free Enterprise | 3/2 | 3/2 | thuận cả hai |
| 35 | Estonia ferry disaster | 0/2 | 0/2 | ngược cả hai |
| 36 | Dona Paz disaster | 3/1 | 3/2 | thuận cả hai |
| 37 | Kursk submarine disaster | 1/0 | 1/3 | lệch/hòa một cách |
| 38 | West Fertilizer Company explosion | 2/1 | 2/1 | thuận cả hai |
| 39 | Tianjin explosions | 1/2 | 1/3 | ngược cả hai |
| 40 | Stava dam collapse | 1/2 | 1/0 | lệch/hòa một cách |
