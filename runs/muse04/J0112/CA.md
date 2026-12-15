# CA — J0112 Kỳ Môn nghiệm lý sự kiện có đối chứng

## 1. Thiết kế và trình tự mù

- Mẫu: 20 thời điểm sự kiện thảm họa công khai (E01–E20) và 20 thời điểm đối chứng (C01–C20) cùng nơi, cùng giờ địa phương, lệch ngẫu nhiên 30–300 ngày (seed cố định trong mã dựng bàn); đối chứng nghĩa là không ghi nhận sự kiện tương tự tại đúng thời điểm đó, không phải khẳng định tuyệt đối không có việc gì xảy ra.
- Mỗi thời điểm dựng hai bàn song song: sách bổ (拆补法, nguyên theo chi ngày) và siêu thần xấp xỉ (超神接气 rút gọn, nguyên theo chu kỳ 15 ngày liên tục neo tùy ý; xem RUBRIC.md). Tổng 40 thời điểm x 2 cách = 80 hàng bàn.
- Chấm mù mã: hung score tính cơ học từ bàn theo rubric cố định trước khi mở nhãn nhóm; nhận định trước mở nhãn suy thẳng từ score theo ngưỡng ghi ở mục 2, không sửa sau khi biết nhãn.
- Giờ sự kiện là giờ địa phương ghi trong THOI_DIEM.csv, đã kiểm đối chiếu nguồn công khai (Wikipedia và nguồn dẫn trong đó); các mốc là thời điểm bắt đầu/khởi phát được chọn trước, một số chỉ xấp xỉ (Piper Alpha khoảng 22:00 BST, Columbia khoảng 09:00 giờ Texas, Hillsborough 15:06 là lúc trận đấu dừng, MH370 01:21 là liên lạc cuối, Rana Plaza 08:57 là lúc sập hoàn toàn trong khi hộp thông tin ghi 08:45). Kỳ Môn giờ chỉ đổi theo canh giờ hai tiếng nên sai lệch vài phút thường không đổi bàn, trừ khi sát ranh canh.
- Không dùng kết quả này để dự báo an toàn cho người/việc thật; đây là nghiệm lý hồi tố có đối chứng, kết luận vượt nền hay không nằm ở file tỷ lệ/hoán vị của đề.

## 2. Ngưỡng nhận định trước mở nhãn

- Score từ 3 trở lên: nhận định hung cao, xếp dự đoán thuộc nhóm sự kiện.
- Score bằng 2: hung vừa, chưa phân định, không tính là đoán đúng phía nào trong đọc định tính.
- Score 0–1: hung thấp, xếp dự đoán thuộc nhóm đối chứng.
- Ngưỡng này cố định cho cả hai cách định cục; không chọn ngưỡng riêng theo cách sau khi thấy phân bố.

- Sách bổ, nhóm sự kiện: n=20, tổng score=39, trung bình=1.95, phân bố {0: 3, 1: 3, 2: 8, 3: 4, 4: 2}.
- Sách bổ, nhóm đối chứng: n=20, tổng score=32, trung bình=1.60, phân bố {0: 1, 1: 10, 2: 5, 3: 4}.
- Siêu thần xấp xỉ, nhóm sự kiện: n=20, tổng score=26, trung bình=1.30, phân bố {0: 6, 1: 5, 2: 7, 3: 1, 4: 1}.
- Siêu thần xấp xỉ, nhóm đối chứng: n=20, tổng score=28, trung bình=1.40, phân bố {0: 6, 1: 5, 2: 5, 3: 3, 4: 1}.
- Hai cách cho cục khác nhau ở 26/40 thời điểm; 14/40 thời điểm trùng cục nên hai bàn giống nhau về score.

## 3. Bảng 40 bàn x 2 cách định cục

| Mã | Nhóm | Ngày giờ địa phương | Nơi | Cách | Tiết khí | Cục | Nguyên | Ngày/giờ can chi | Trực phù | Trực sử | Score | Đặc trưng hung | Nhận định trước mở nhãn |
|---|---|---|---|---|---|---|---|---|---|---|---:|---|---|
| E01 | sự kiện | 1984-12-03 00:30 | Bhopal, India | sách bổ | Tiểu tuyết | âm độn 2 cục | hạ nguyên | 辛未/戊子 | 天英 | 景门 | 2 | 8:死门+白虎; 8:蓬+死门 | hung vừa (chưa phân định) |
| E01 | sự kiện | 1984-12-03 00:30 | Bhopal, India | siêu thần xấp xỉ | Tiểu tuyết | âm độn 8 cục | trung nguyên | 辛未/戊子 | 天心 | 开门 | 1 | 8:庚+死门 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C01 | đối chứng | 1985-02-10 00:30 | Bhopal, India | sách bổ | Lập xuân | dương độn 2 cục | hạ nguyên | 庚辰/丙子 | 天冲 | 伤门 | 1 | 1:惊门+白虎 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C01 | đối chứng | 1985-02-10 00:30 | Bhopal, India | siêu thần xấp xỉ | Lập xuân | dương độn 8 cục | thượng nguyên | 庚辰/丙子 | 天英 | 景门 | 2 | 1:惊门+螣蛇; 9:伤门+玄武 | hung vừa (chưa phân định) |
| E02 | sự kiện | 1986-04-26 01:23 | Pripyat, Ukraine | sách bổ | Cốc vũ | dương độn 5 cục | thượng nguyên | 庚子/丁丑 | 天心 | 开门 | 1 | 8:惊门+白虎 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E02 | sự kiện | 1986-04-26 01:23 | Pripyat, Ukraine | siêu thần xấp xỉ | Cốc vũ | dương độn 2 cục | trung nguyên | 庚子/丁丑 | 天冲 | 伤门 | 1 | 2:伤门+白虎 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C02 | đối chứng | 1987-01-05 01:23 | Pripyat, Ukraine | sách bổ | Đông chí | dương độn 7 cục | trung nguyên | 甲寅/乙丑 | 天柱 | 惊门 | 1 | 4:伤门+白虎 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C02 | đối chứng | 1987-01-05 01:23 | Pripyat, Ukraine | siêu thần xấp xỉ | Đông chí | dương độn 7 cục | trung nguyên | 甲寅/乙丑 | 天柱 | 惊门 | 1 | 4:伤门+白虎 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E03 | sự kiện | 1986-01-28 11:39 | Cape Canaveral, USA | sách bổ | Đại hàn | dương độn 9 cục | trung nguyên | 壬申/丙午 | 天辅 | 杜门 | 2 | 1:庚+惊门; 6:死门+螣蛇 | hung vừa (chưa phân định) |
| E03 | sự kiện | 1986-01-28 11:39 | Cape Canaveral, USA | siêu thần xấp xỉ | Đại hàn | dương độn 9 cục | trung nguyên | 壬申/丙午 | 天辅 | 杜门 | 2 | 1:庚+惊门; 6:死门+螣蛇 | hung vừa (chưa phân định) |
| C03 | đối chứng | 1986-06-11 11:39 | Cape Canaveral, USA | sách bổ | Mang chủng | dương độn 9 cục | hạ nguyên | 丙戌/甲午 | 天冲 | 伤门 | 2 | 2:庚+死门; 7:惊门+白虎 | hung vừa (chưa phân định) |
| C03 | đối chứng | 1986-06-11 11:39 | Cape Canaveral, USA | siêu thần xấp xỉ | Mang chủng | dương độn 3 cục | trung nguyên | 丙戌/甲午 | 天心 | 开门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E04 | sự kiện | 2003-02-01 09:00 | Texas, USA | sách bổ | Đại hàn | dương độn 9 cục | trung nguyên | 乙巳/辛巳 | 天蓬 | 休门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E04 | sự kiện | 2003-02-01 09:00 | Texas, USA | siêu thần xấp xỉ | Đại hàn | dương độn 6 cục | hạ nguyên | 乙巳/辛巳 | 天柱 | 惊门 | 2 | 8:伤门+玄武; 2:惊门+螣蛇 | hung vừa (chưa phân định) |
| C04 | đối chứng | 2003-11-28 09:00 | Texas, USA | sách bổ | Tiểu tuyết | âm độn 8 cục | trung nguyên | 乙巳/辛巳 | 天柱 | 惊门 | 1 | 7:庚+死门 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C04 | đối chứng | 2003-11-28 09:00 | Texas, USA | siêu thần xấp xỉ | Tiểu tuyết | âm độn 2 cục | hạ nguyên | 乙巳/辛巳 | 天蓬 | 休门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E05 | sự kiện | 1912-04-14 23:40 | North Atlantic | sách bổ | Thanh minh | dương độn 1 cục | trung nguyên | 庚申/戊子 | 天冲 | 伤门 | 2 | 8:死门+螣蛇; 7:蓬+伤门 | hung vừa (chưa phân định) |
| E05 | sự kiện | 1912-04-14 23:40 | North Atlantic | siêu thần xấp xỉ | Thanh minh | dương độn 7 cục | hạ nguyên | 庚申/戊子 | 天英 | 景门 | 2 | 3:惊门+白虎; 7:庚+伤门 | hung vừa (chưa phân định) |
| C05 | đối chứng | 1913-01-23 23:40 | North Atlantic | sách bổ | Đại hàn | dương độn 6 cục | hạ nguyên | 甲辰/丙子 | 天柱 | 惊门 | 3 | 1:惊门+玄武; 9:伤门+螣蛇; 6:死门+白虎 | hung cao (dự đoán thuộc nhóm sự kiện) |
| C05 | đối chứng | 1913-01-23 23:40 | North Atlantic | siêu thần xấp xỉ | Đại hàn | dương độn 6 cục | hạ nguyên | 甲辰/丙子 | 天柱 | 惊门 | 3 | 1:惊门+玄武; 9:伤门+螣蛇; 6:死门+白虎 | hung cao (dự đoán thuộc nhóm sự kiện) |
| E06 | sự kiện | 1937-05-06 19:25 | Lakehurst, USA | sách bổ | Lập hạ | dương độn 1 cục | trung nguyên | 癸巳/壬戌 | 天心 | 开门 | 2 | 3:伤门+玄武; 7:惊门+螣蛇 | hung vừa (chưa phân định) |
| E06 | sự kiện | 1937-05-06 19:25 | Lakehurst, USA | siêu thần xấp xỉ | Lập hạ | dương độn 4 cục | thượng nguyên | 癸巳/壬戌 | 天英 | 景门 | 4 | 3:伤门+螣蛇; 2:死门+白虎; 2:蓬+死门; 7:惊门+玄武 | hung cao (dự đoán thuộc nhóm sự kiện) |
| C06 | đối chứng | 1938-02-03 19:25 | Lakehurst, USA | sách bổ | Đại hàn | dương độn 9 cục | trung nguyên | 丙寅/戊戌 | 天冲 | 伤门 | 1 | 8:死门+玄武 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C06 | đối chứng | 1938-02-03 19:25 | Lakehurst, USA | siêu thần xấp xỉ | Đại hàn | dương độn 3 cục | thượng nguyên | 丙寅/戊戌 | 天心 | 开门 | 1 | 7:伤门+白虎 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E07 | sự kiện | 1977-03-27 17:06 | Tenerife, Spain | sách bổ | Xuân phân | dương độn 6 cục | hạ nguyên | 癸未/辛酉 | 天芮 | 死门 | 2 | 8:伤门+玄武; 2:惊门+螣蛇 | hung vừa (chưa phân định) |
| E07 | sự kiện | 1977-03-27 17:06 | Tenerife, Spain | siêu thần xấp xỉ | Xuân phân | dương độn 9 cục | trung nguyên | 癸未/辛酉 | 天芮 | 死门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C07 | đối chứng | 1977-07-16 17:06 | Tenerife, Spain | sách bổ | Tiểu thử | âm độn 5 cục | hạ nguyên | 甲戌/癸酉 | 天芮 | 死门 | 1 | 8:庚+伤门 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C07 | đối chứng | 1977-07-16 17:06 | Tenerife, Spain | siêu thần xấp xỉ | Tiểu thử | âm độn 5 cục | hạ nguyên | 甲戌/癸酉 | 天芮 | 死门 | 1 | 8:庚+伤门 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E08 | sự kiện | 2014-04-16 08:52 | Jindo, South Korea | sách bổ | Thanh minh | dương độn 1 cục | trung nguyên | 丁巳/甲辰 | 天芮 | 死门 | 3 | 3:伤门+玄武; 3:庚+伤门; 7:惊门+螣蛇 | hung cao (dự đoán thuộc nhóm sự kiện) |
| E08 | sự kiện | 2014-04-16 08:52 | Jindo, South Korea | siêu thần xấp xỉ | Thanh minh | dương độn 1 cục | trung nguyên | 丁巳/甲辰 | 天芮 | 死门 | 3 | 3:伤门+玄武; 3:庚+伤门; 7:惊门+螣蛇 | hung cao (dự đoán thuộc nhóm sự kiện) |
| C08 | đối chứng | 2014-09-21 08:52 | Jindo, South Korea | sách bổ | Bạch lộ | âm độn 6 cục | hạ nguyên | 乙未/庚辰 | 天芮 | 死门 | 1 | 6:死门+白虎 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C08 | đối chứng | 2014-09-21 08:52 | Jindo, South Korea | siêu thần xấp xỉ | Bạch lộ | âm độn 9 cục | thượng nguyên | 乙未/庚辰 | 天任 | 生门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E09 | sự kiện | 2013-04-24 08:57 | Savar, Bangladesh | sách bổ | Cốc vũ | dương độn 2 cục | trung nguyên | 庚申/庚辰 | 天冲 | 伤门 | 3 | 1:伤门+玄武; 9:惊门+螣蛇; 9:庚+惊门 | hung cao (dự đoán thuộc nhóm sự kiện) |
| E09 | sự kiện | 2013-04-24 08:57 | Savar, Bangladesh | siêu thần xấp xỉ | Cốc vũ | dương độn 8 cục | hạ nguyên | 庚申/庚辰 | 天英 | 景门 | 2 | 9:惊门+白虎; 9:庚+惊门 | hung vừa (chưa phân định) |
| C09 | đối chứng | 2013-06-24 08:57 | Savar, Bangladesh | sách bổ | Hạ chí | âm độn 9 cục | thượng nguyên | 辛酉/壬辰 | 天柱 | 惊门 | 1 | 2:庚+死门 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C09 | đối chứng | 2013-06-24 08:57 | Savar, Bangladesh | siêu thần xấp xỉ | Hạ chí | âm độn 6 cục | hạ nguyên | 辛酉/壬辰 | 天辅 | 杜门 | 2 | 3:蓬+伤门; 2:庚+死门 | hung vừa (chưa phân định) |
| E10 | sự kiện | 2017-06-14 00:54 | London, UK | sách bổ | Mang chủng | dương độn 3 cục | trung nguyên | 壬申/庚子 | 天心 | 开门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E10 | sự kiện | 2017-06-14 00:54 | London, UK | siêu thần xấp xỉ | Mang chủng | dương độn 3 cục | trung nguyên | 壬申/庚子 | 天心 | 开门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C10 | đối chứng | 2017-08-08 00:54 | London, UK | sách bổ | Lập thu | âm độn 2 cục | thượng nguyên | 丁卯/庚子 | 天任 | 生门 | 3 | 1:惊门+白虎; 6:死门+玄武; 6:庚+死门 | hung cao (dự đoán thuộc nhóm sự kiện) |
| C10 | đối chứng | 2017-08-08 00:54 | London, UK | siêu thần xấp xỉ | Lập thu | âm độn 2 cục | thượng nguyên | 丁卯/庚子 | 天任 | 生门 | 3 | 1:惊门+白虎; 6:死门+玄武; 6:庚+死门 | hung cao (dự đoán thuộc nhóm sự kiện) |
| E11 | sự kiện | 2020-08-04 18:08 | Beirut, Lebanon | sách bổ | Đại thử | âm độn 7 cục | thượng nguyên | 己卯/癸酉 | 天柱 | 惊门 | 2 | 8:伤门+白虎; 9:死门+螣蛇 | hung vừa (chưa phân định) |
| E11 | sự kiện | 2020-08-04 18:08 | Beirut, Lebanon | siêu thần xấp xỉ | Đại thử | âm độn 7 cục | thượng nguyên | 己卯/癸酉 | 天柱 | 惊门 | 2 | 8:伤门+白虎; 9:死门+螣蛇 | hung vừa (chưa phân định) |
| C11 | đối chứng | 2021-04-28 18:08 | Beirut, Lebanon | sách bổ | Cốc vũ | dương độn 5 cục | thượng nguyên | 丙午/丁酉 | 天任 | 生门 | 1 | 8:惊门+白虎 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C11 | đối chứng | 2021-04-28 18:08 | Beirut, Lebanon | siêu thần xấp xỉ | Cốc vũ | dương độn 8 cục | hạ nguyên | 丙午/丁酉 | 天芮 | 死门 | 3 | 1:庚+死门; 1:蓬+死门; 8:惊门+白虎 | hung cao (dự đoán thuộc nhóm sự kiện) |
| E12 | sự kiện | 2010-04-20 21:45 | Gulf of Mexico | sách bổ | Cốc vũ | dương độn 5 cục | thượng nguyên | 庚子/丁亥 | 天柱 | 惊门 | 2 | 8:惊门+白虎; 2:庚+伤门 | hung vừa (chưa phân định) |
| E12 | sự kiện | 2010-04-20 21:45 | Gulf of Mexico | siêu thần xấp xỉ | Cốc vũ | dương độn 2 cục | trung nguyên | 庚子/丁亥 | 天辅 | 杜门 | 2 | 8:庚+惊门; 2:伤门+白虎 | hung vừa (chưa phân định) |
| C12 | đối chứng | 2011-02-01 21:45 | Gulf of Mexico | sách bổ | Đại hàn | dương độn 9 cục | trung nguyên | 丁亥/辛亥 | 天辅 | 杜门 | 1 | 9:庚+死门 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C12 | đối chứng | 2011-02-01 21:45 | Gulf of Mexico | siêu thần xấp xỉ | Đại hàn | dương độn 9 cục | trung nguyên | 丁亥/辛亥 | 天辅 | 杜门 | 1 | 9:庚+死门 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E13 | sự kiện | 1988-07-06 22:00 | North Sea | sách bổ | Hạ chí | âm độn 6 cục | hạ nguyên | 壬戌/辛亥 | 天芮 | 死门 | 1 | 7:死门+白虎 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E13 | sự kiện | 1988-07-06 22:00 | North Sea | siêu thần xấp xỉ | Hạ chí | âm độn 6 cục | hạ nguyên | 壬戌/辛亥 | 天芮 | 死门 | 1 | 7:死门+白虎 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C13 | đối chứng | 1989-01-09 22:00 | North Sea | sách bổ | Tiểu hàn | dương độn 8 cục | trung nguyên | 己巳/乙亥 | 天英 | 景门 | 2 | 4:伤门+玄武; 6:惊门+螣蛇 | hung vừa (chưa phân định) |
| C13 | đối chứng | 1989-01-09 22:00 | North Sea | siêu thần xấp xỉ | Tiểu hàn | dương độn 8 cục | trung nguyên | 己巳/乙亥 | 天英 | 景门 | 2 | 4:伤门+玄武; 6:惊门+螣蛇 | hung vừa (chưa phân định) |
| E14 | sự kiện | 1987-11-18 19:30 | London, UK | sách bổ | Lập đông | âm độn 3 cục | hạ nguyên | 辛未/戊戌 | 天英 | 景门 | 4 | 8:死门+螣蛇; 7:伤门+白虎; 7:庚+伤门; 7:蓬+伤门 | hung cao (dự đoán thuộc nhóm sự kiện) |
| E14 | sự kiện | 1987-11-18 19:30 | London, UK | siêu thần xấp xỉ | Lập đông | âm độn 9 cục | trung nguyên | 辛未/戊戌 | 天心 | 开门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C14 | đối chứng | 1988-07-15 19:30 | London, UK | sách bổ | Tiểu thử | âm độn 5 cục | hạ nguyên | 辛未/戊戌 | 天芮 | 死门 | 2 | 8:死门+白虎; 3:庚+惊门 | hung vừa (chưa phân định) |
| C14 | đối chứng | 1988-07-15 19:30 | London, UK | siêu thần xấp xỉ | Tiểu thử | âm độn 2 cục | trung nguyên | 辛未/戊戌 | 天任 | 生门 | 1 | 8:死门+白虎 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E15 | sự kiện | 1985-05-11 15:40 | Bradford, UK | sách bổ | Lập hạ | dương độn 7 cục | hạ nguyên | 庚戌/甲申 | 天英 | 景门 | 1 | 2:死门+螣蛇 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E15 | sự kiện | 1985-05-11 15:40 | Bradford, UK | siêu thần xấp xỉ | Lập hạ | dương độn 4 cục | thượng nguyên | 庚戌/甲申 | 天心 | 开门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C15 | đối chứng | 1985-11-17 15:40 | Bradford, UK | sách bổ | Lập đông | âm độn 9 cục | trung nguyên | 庚申/甲申 | 天柱 | 惊门 | 3 | 3:伤门+白虎; 2:死门+螣蛇; 7:庚+惊门 | hung cao (dự đoán thuộc nhóm sự kiện) |
| C15 | đối chứng | 1985-11-17 15:40 | Bradford, UK | siêu thần xấp xỉ | Lập đông | âm độn 3 cục | hạ nguyên | 庚申/甲申 | 天蓬 | 休门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E16 | sự kiện | 1989-04-15 15:06 | Sheffield, UK | sách bổ | Thanh minh | dương độn 1 cục | trung nguyên | 乙巳/甲申 | 天冲 | 伤门 | 2 | 3:庚+伤门; 7:惊门+白虎 | hung vừa (chưa phân định) |
| E16 | sự kiện | 1989-04-15 15:06 | Sheffield, UK | siêu thần xấp xỉ | Thanh minh | dương độn 7 cục | hạ nguyên | 乙巳/甲申 | 天英 | 景门 | 1 | 2:死门+螣蛇 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C16 | đối chứng | 1989-05-31 15:06 | Sheffield, UK | sách bổ | Tiểu mãn | dương độn 5 cục | thượng nguyên | 辛卯/丙申 | 天任 | 生门 | 2 | 6:死门+玄武; 6:庚+死门 | hung vừa (chưa phân định) |
| C16 | đối chứng | 1989-05-31 15:06 | Sheffield, UK | siêu thần xấp xỉ | Tiểu mãn | dương độn 8 cục | hạ nguyên | 辛卯/丙申 | 天芮 | 死门 | 2 | 1:惊门+螣蛇; 9:伤门+玄武 | hung vừa (chưa phân định) |
| E17 | sự kiện | 1998-06-03 10:59 | Eschede, Germany | sách bổ | Tiểu mãn | dương độn 2 cục | trung nguyên | 辛巳/癸巳 | 天辅 | 杜门 | 4 | 4:伤门+玄武; 4:蓬+伤门; 7:庚+死门; 6:惊门+螣蛇 | hung cao (dự đoán thuộc nhóm sự kiện) |
| E17 | sự kiện | 1998-06-03 10:59 | Eschede, Germany | siêu thần xấp xỉ | Tiểu mãn | dương độn 5 cục | thượng nguyên | 辛巳/癸巳 | 天柱 | 惊门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C17 | đối chứng | 1999-02-08 10:59 | Eschede, Germany | sách bổ | Lập xuân | dương độn 8 cục | thượng nguyên | 辛卯/癸巳 | 天蓬 | 休门 | 3 | 4:庚+伤门; 4:蓬+伤门; 6:惊门+白虎 | hung cao (dự đoán thuộc nhóm sự kiện) |
| C17 | đối chứng | 1999-02-08 10:59 | Eschede, Germany | siêu thần xấp xỉ | Lập xuân | dương độn 2 cục | hạ nguyên | 辛卯/癸巳 | 天辅 | 杜门 | 4 | 4:伤门+玄武; 4:蓬+伤门; 7:庚+死门; 6:惊门+螣蛇 | hung cao (dự đoán thuộc nhóm sự kiện) |
| E18 | sự kiện | 2000-11-11 09:02 | Kaprun, Austria | sách bổ | Lập đông | âm độn 6 cục | thượng nguyên | 癸酉/丁巳 | 天蓬 | 休门 | 3 | 4:惊门+螣蛇; 6:伤门+玄武; 6:庚+伤门 | hung cao (dự đoán thuộc nhóm sự kiện) |
| E18 | sự kiện | 2000-11-11 09:02 | Kaprun, Austria | siêu thần xấp xỉ | Lập đông | âm độn 3 cục | hạ nguyên | 癸酉/丁巳 | 天柱 | 惊门 | 2 | 3:死门+玄武; 4:惊门+白虎 | hung vừa (chưa phân định) |
| C18 | đối chứng | 2001-07-22 09:02 | Kaprun, Austria | sách bổ | Tiểu thử | âm độn 5 cục | hạ nguyên | 丙戌/癸巳 | 天冲 | 伤门 | 1 | 9:庚+死门 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C18 | đối chứng | 2001-07-22 09:02 | Kaprun, Austria | siêu thần xấp xỉ | Tiểu thử | âm độn 2 cục | trung nguyên | 丙戌/癸巳 | 天英 | 景门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E19 | sự kiện | 2003-02-18 09:53 | Daegu, South Korea | sách bổ | Lập xuân | dương độn 2 cục | hạ nguyên | 壬戌/乙巳 | 天心 | 开门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E19 | sự kiện | 2003-02-18 09:53 | Daegu, South Korea | siêu thần xấp xỉ | Lập xuân | dương độn 2 cục | hạ nguyên | 壬戌/乙巳 | 天心 | 开门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C19 | đối chứng | 2003-05-29 09:53 | Daegu, South Korea | sách bổ | Tiểu mãn | dương độn 2 cục | trung nguyên | 壬寅/乙巳 | 天心 | 开门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C19 | đối chứng | 2003-05-29 09:53 | Daegu, South Korea | siêu thần xấp xỉ | Tiểu mãn | dương độn 2 cục | trung nguyên | 壬寅/乙巳 | 天心 | 开门 | 0 | không có | hung thấp (dự đoán thuộc nhóm đối chứng) |
| E20 | sự kiện | 2014-03-08 01:21 | South China Sea | sách bổ | Kinh trập | dương độn 7 cục | trung nguyên | 戊寅/癸丑 | 天芮 | 死门 | 3 | 4:伤门+螣蛇; 7:死门+白虎; 6:惊门+玄武 | hung cao (dự đoán thuộc nhóm sự kiện) |
| E20 | sự kiện | 2014-03-08 01:21 | South China Sea | siêu thần xấp xỉ | Kinh trập | dương độn 1 cục | thượng nguyên | 戊寅/癸丑 | 天芮 | 死门 | 1 | 4:伤门+白虎 | hung thấp (dự đoán thuộc nhóm đối chứng) |
| C20 | đối chứng | 2014-09-30 01:21 | South China Sea | sách bổ | Thu phân | âm độn 4 cục | hạ nguyên | 甲辰/乙丑 | 天辅 | 杜门 | 2 | 8:伤门+白虎; 9:死门+螣蛇 | hung vừa (chưa phân định) |
| C20 | đối chứng | 2014-09-30 01:21 | South China Sea | siêu thần xấp xỉ | Thu phân | âm độn 4 cục | hạ nguyên | 甲辰/乙丑 | 天辅 | 杜门 | 2 | 8:伤门+白虎; 9:死门+螣蛇 | hung vừa (chưa phân định) |

## 4. Đọc từng cặp sự kiện — đối chứng

Mỗi cặp gồm một sự kiện và đối chứng cùng nơi cùng giờ lệch ngày; đọc đảng thế ở đây chỉ là đọc cụm cửa hung, thần hung, can Canh, sao Thiên Bồng có tụ hay tản, không thêm yếu tố ngoài rubric để cứu kết luận.

### Cặp 01: Bhopal gas leak
- Sự kiện 1984-12-03 00:30 tại Bhopal, India, mức thiệt hại ghi rat lon; đối chứng 1985-02-10 cùng giờ cùng nơi.
- Sách bổ: sự kiện âm độn 2 cục, trực phù 天英, trực sử 景门, score 2 (8:死门+白虎; 8:蓬+死门); đối chứng dương độn 2 cục, trực phù 天冲, trực sử 伤门, score 1 (1:惊门+白虎).
- Siêu thần xấp xỉ: sự kiện âm độn 8 cục, score 1; đối chứng dương độn 8 cục, score 2.
- Chênh cặp sách bổ +1, siêu thần xấp xỉ -1; hai cách cho chiều ngược nhau, cặp này là điểm bất đồng định cục.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 02: Chernobyl explosion
- Sự kiện 1986-04-26 01:23 tại Pripyat, Ukraine, mức thiệt hại ghi rat lon; đối chứng 1987-01-05 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 5 cục, trực phù 天心, trực sử 开门, score 1 (8:惊门+白虎); đối chứng dương độn 7 cục, trực phù 天柱, trực sử 惊门, score 1 (4:伤门+白虎).
- Siêu thần xấp xỉ: sự kiện dương độn 2 cục, score 1; đối chứng dương độn 7 cục, score 1.
- Chênh cặp sách bổ +0, siêu thần xấp xỉ +0; cả hai cách đều không tách được cặp này theo chiều kỳ vọng.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 03: Challenger disaster
- Sự kiện 1986-01-28 11:39 tại Cape Canaveral, USA, mức thiệt hại ghi lon; đối chứng 1986-06-11 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 9 cục, trực phù 天辅, trực sử 杜门, score 2 (1:庚+惊门; 6:死门+螣蛇); đối chứng dương độn 9 cục, trực phù 天冲, trực sử 伤门, score 2 (2:庚+死门; 7:惊门+白虎).
- Siêu thần xấp xỉ: sự kiện dương độn 9 cục, score 2; đối chứng dương độn 3 cục, score 0.
- Chênh cặp sách bổ +0, siêu thần xấp xỉ +2; hai cách cho chiều ngược nhau, cặp này là điểm bất đồng định cục.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 04: Columbia disaster
- Sự kiện 2003-02-01 09:00 tại Texas, USA, mức thiệt hại ghi lon; đối chứng 2003-11-28 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 9 cục, trực phù 天蓬, trực sử 休门, score 0 (không đặc trưng); đối chứng âm độn 8 cục, trực phù 天柱, trực sử 惊门, score 1 (7:庚+死门).
- Siêu thần xấp xỉ: sự kiện dương độn 6 cục, score 2; đối chứng âm độn 2 cục, score 0.
- Chênh cặp sách bổ -1, siêu thần xấp xỉ +2; hai cách cho chiều ngược nhau, cặp này là điểm bất đồng định cục.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 05: Titanic collision
- Sự kiện 1912-04-14 23:40 tại North Atlantic, mức thiệt hại ghi rat lon; đối chứng 1913-01-23 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 1 cục, trực phù 天冲, trực sử 伤门, score 2 (8:死门+螣蛇; 7:蓬+伤门); đối chứng dương độn 6 cục, trực phù 天柱, trực sử 惊门, score 3 (1:惊门+玄武; 9:伤门+螣蛇; 6:死门+白虎).
- Siêu thần xấp xỉ: sự kiện dương độn 7 cục, score 2; đối chứng dương độn 6 cục, score 3.
- Chênh cặp sách bổ -1, siêu thần xấp xỉ -1; cả hai cách đều không tách được cặp này theo chiều kỳ vọng.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 06: Hindenburg disaster
- Sự kiện 1937-05-06 19:25 tại Lakehurst, USA, mức thiệt hại ghi lon; đối chứng 1938-02-03 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 1 cục, trực phù 天心, trực sử 开门, score 2 (3:伤门+玄武; 7:惊门+螣蛇); đối chứng dương độn 9 cục, trực phù 天冲, trực sử 伤门, score 1 (8:死门+玄武).
- Siêu thần xấp xỉ: sự kiện dương độn 4 cục, score 4; đối chứng dương độn 3 cục, score 1.
- Chênh cặp sách bổ +1, siêu thần xấp xỉ +3; cả hai cách đều đặt sự kiện hung hơn đối chứng.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 07: Tenerife airport disaster
- Sự kiện 1977-03-27 17:06 tại Tenerife, Spain, mức thiệt hại ghi rat lon; đối chứng 1977-07-16 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 6 cục, trực phù 天芮, trực sử 死门, score 2 (8:伤门+玄武; 2:惊门+螣蛇); đối chứng âm độn 5 cục, trực phù 天芮, trực sử 死门, score 1 (8:庚+伤门).
- Siêu thần xấp xỉ: sự kiện dương độn 9 cục, score 0; đối chứng âm độn 5 cục, score 1.
- Chênh cặp sách bổ +1, siêu thần xấp xỉ -1; hai cách cho chiều ngược nhau, cặp này là điểm bất đồng định cục.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 08: Sewol sinking
- Sự kiện 2014-04-16 08:52 tại Jindo, South Korea, mức thiệt hại ghi rat lon; đối chứng 2014-09-21 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 1 cục, trực phù 天芮, trực sử 死门, score 3 (3:伤门+玄武; 3:庚+伤门; 7:惊门+螣蛇); đối chứng âm độn 6 cục, trực phù 天芮, trực sử 死门, score 1 (6:死门+白虎).
- Siêu thần xấp xỉ: sự kiện dương độn 1 cục, score 3; đối chứng âm độn 9 cục, score 0.
- Chênh cặp sách bổ +2, siêu thần xấp xỉ +3; cả hai cách đều đặt sự kiện hung hơn đối chứng.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 09: Rana Plaza collapse
- Sự kiện 2013-04-24 08:57 tại Savar, Bangladesh, mức thiệt hại ghi rat lon; đối chứng 2013-06-24 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 2 cục, trực phù 天冲, trực sử 伤门, score 3 (1:伤门+玄武; 9:惊门+螣蛇; 9:庚+惊门); đối chứng âm độn 9 cục, trực phù 天柱, trực sử 惊门, score 1 (2:庚+死门).
- Siêu thần xấp xỉ: sự kiện dương độn 8 cục, score 2; đối chứng âm độn 6 cục, score 2.
- Chênh cặp sách bổ +2, siêu thần xấp xỉ +0; hai cách cho chiều ngược nhau, cặp này là điểm bất đồng định cục.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 10: Grenfell Tower fire
- Sự kiện 2017-06-14 00:54 tại London, UK, mức thiệt hại ghi lon; đối chứng 2017-08-08 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 3 cục, trực phù 天心, trực sử 开门, score 0 (không đặc trưng); đối chứng âm độn 2 cục, trực phù 天任, trực sử 生门, score 3 (1:惊门+白虎; 6:死门+玄武; 6:庚+死门).
- Siêu thần xấp xỉ: sự kiện dương độn 3 cục, score 0; đối chứng âm độn 2 cục, score 3.
- Chênh cặp sách bổ -3, siêu thần xấp xỉ -3; cả hai cách đều không tách được cặp này theo chiều kỳ vọng.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 11: Beirut explosion
- Sự kiện 2020-08-04 18:08 tại Beirut, Lebanon, mức thiệt hại ghi rat lon; đối chứng 2021-04-28 cùng giờ cùng nơi.
- Sách bổ: sự kiện âm độn 7 cục, trực phù 天柱, trực sử 惊门, score 2 (8:伤门+白虎; 9:死门+螣蛇); đối chứng dương độn 5 cục, trực phù 天任, trực sử 生门, score 1 (8:惊门+白虎).
- Siêu thần xấp xỉ: sự kiện âm độn 7 cục, score 2; đối chứng dương độn 8 cục, score 3.
- Chênh cặp sách bổ +1, siêu thần xấp xỉ -1; hai cách cho chiều ngược nhau, cặp này là điểm bất đồng định cục.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 12: Deepwater Horizon explosion
- Sự kiện 2010-04-20 21:45 tại Gulf of Mexico, mức thiệt hại ghi lon; đối chứng 2011-02-01 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 5 cục, trực phù 天柱, trực sử 惊门, score 2 (8:惊门+白虎; 2:庚+伤门); đối chứng dương độn 9 cục, trực phù 天辅, trực sử 杜门, score 1 (9:庚+死门).
- Siêu thần xấp xỉ: sự kiện dương độn 2 cục, score 2; đối chứng dương độn 9 cục, score 1.
- Chênh cặp sách bổ +1, siêu thần xấp xỉ +1; cả hai cách đều đặt sự kiện hung hơn đối chứng.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 13: Piper Alpha explosion
- Sự kiện 1988-07-06 22:00 tại North Sea, mức thiệt hại ghi lon; đối chứng 1989-01-09 cùng giờ cùng nơi.
- Sách bổ: sự kiện âm độn 6 cục, trực phù 天芮, trực sử 死门, score 1 (7:死门+白虎); đối chứng dương độn 8 cục, trực phù 天英, trực sử 景门, score 2 (4:伤门+玄武; 6:惊门+螣蛇).
- Siêu thần xấp xỉ: sự kiện âm độn 6 cục, score 1; đối chứng dương độn 8 cục, score 2.
- Chênh cặp sách bổ -1, siêu thần xấp xỉ -1; cả hai cách đều không tách được cặp này theo chiều kỳ vọng.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 14: King's Cross fire
- Sự kiện 1987-11-18 19:30 tại London, UK, mức thiệt hại ghi lon; đối chứng 1988-07-15 cùng giờ cùng nơi.
- Sách bổ: sự kiện âm độn 3 cục, trực phù 天英, trực sử 景门, score 4 (8:死门+螣蛇; 7:伤门+白虎; 7:庚+伤门; 7:蓬+伤门); đối chứng âm độn 5 cục, trực phù 天芮, trực sử 死门, score 2 (8:死门+白虎; 3:庚+惊门).
- Siêu thần xấp xỉ: sự kiện âm độn 9 cục, score 0; đối chứng âm độn 2 cục, score 1.
- Chênh cặp sách bổ +2, siêu thần xấp xỉ -1; hai cách cho chiều ngược nhau, cặp này là điểm bất đồng định cục.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 15: Bradford City fire
- Sự kiện 1985-05-11 15:40 tại Bradford, UK, mức thiệt hại ghi lon; đối chứng 1985-11-17 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 7 cục, trực phù 天英, trực sử 景门, score 1 (2:死门+螣蛇); đối chứng âm độn 9 cục, trực phù 天柱, trực sử 惊门, score 3 (3:伤门+白虎; 2:死门+螣蛇; 7:庚+惊门).
- Siêu thần xấp xỉ: sự kiện dương độn 4 cục, score 0; đối chứng âm độn 3 cục, score 0.
- Chênh cặp sách bổ -2, siêu thần xấp xỉ +0; cả hai cách đều không tách được cặp này theo chiều kỳ vọng.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 16: Hillsborough disaster
- Sự kiện 1989-04-15 15:06 tại Sheffield, UK, mức thiệt hại ghi lon; đối chứng 1989-05-31 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 1 cục, trực phù 天冲, trực sử 伤门, score 2 (3:庚+伤门; 7:惊门+白虎); đối chứng dương độn 5 cục, trực phù 天任, trực sử 生门, score 2 (6:死门+玄武; 6:庚+死门).
- Siêu thần xấp xỉ: sự kiện dương độn 7 cục, score 1; đối chứng dương độn 8 cục, score 2.
- Chênh cặp sách bổ +0, siêu thần xấp xỉ -1; cả hai cách đều không tách được cặp này theo chiều kỳ vọng.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 17: Eschede train disaster
- Sự kiện 1998-06-03 10:59 tại Eschede, Germany, mức thiệt hại ghi lon; đối chứng 1999-02-08 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 2 cục, trực phù 天辅, trực sử 杜门, score 4 (4:伤门+玄武; 4:蓬+伤门; 7:庚+死门; 6:惊门+螣蛇); đối chứng dương độn 8 cục, trực phù 天蓬, trực sử 休门, score 3 (4:庚+伤门; 4:蓬+伤门; 6:惊门+白虎).
- Siêu thần xấp xỉ: sự kiện dương độn 5 cục, score 0; đối chứng dương độn 2 cục, score 4.
- Chênh cặp sách bổ +1, siêu thần xấp xỉ -4; hai cách cho chiều ngược nhau, cặp này là điểm bất đồng định cục.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 18: Kaprun fire
- Sự kiện 2000-11-11 09:02 tại Kaprun, Austria, mức thiệt hại ghi lon; đối chứng 2001-07-22 cùng giờ cùng nơi.
- Sách bổ: sự kiện âm độn 6 cục, trực phù 天蓬, trực sử 休门, score 3 (4:惊门+螣蛇; 6:伤门+玄武; 6:庚+伤门); đối chứng âm độn 5 cục, trực phù 天冲, trực sử 伤门, score 1 (9:庚+死门).
- Siêu thần xấp xỉ: sự kiện âm độn 3 cục, score 2; đối chứng âm độn 2 cục, score 0.
- Chênh cặp sách bổ +2, siêu thần xấp xỉ +2; cả hai cách đều đặt sự kiện hung hơn đối chứng.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 19: Daegu subway fire
- Sự kiện 2003-02-18 09:53 tại Daegu, South Korea, mức thiệt hại ghi lon; đối chứng 2003-05-29 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 2 cục, trực phù 天心, trực sử 开门, score 0 (không đặc trưng); đối chứng dương độn 2 cục, trực phù 天心, trực sử 开门, score 0 (không đặc trưng).
- Siêu thần xấp xỉ: sự kiện dương độn 2 cục, score 0; đối chứng dương độn 2 cục, score 0.
- Chênh cặp sách bổ +0, siêu thần xấp xỉ +0; cả hai cách đều không tách được cặp này theo chiều kỳ vọng.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

### Cặp 20: MH370 disappearance
- Sự kiện 2014-03-08 01:21 tại South China Sea, mức thiệt hại ghi lon; đối chứng 2014-09-30 cùng giờ cùng nơi.
- Sách bổ: sự kiện dương độn 7 cục, trực phù 天芮, trực sử 死门, score 3 (4:伤门+螣蛇; 7:死门+白虎; 6:惊门+玄武); đối chứng âm độn 4 cục, trực phù 天辅, trực sử 杜门, score 2 (8:伤门+白虎; 9:死门+螣蛇).
- Siêu thần xấp xỉ: sự kiện dương độn 1 cục, score 1; đối chứng âm độn 4 cục, score 2.
- Chênh cặp sách bổ +1, siêu thần xấp xỉ -1; hai cách cho chiều ngược nhau, cặp này là điểm bất đồng định cục.
- Đảng thế/ý tứ: chỉ kết luận theo cụm đặc trưng đã chấm; nếu score thấp ở sự kiện hoặc cao ở đối chứng thì ghi là ca ngược, không đổi dụng thần hay thêm cách cục sau khi mở nhãn.

## 5. Ca ngược và giới hạn đọc ca

- Sách bổ: sự kiện score 0–1 gồm E02(1), E04(0), E10(0), E13(1), E15(1), E19(0); đối chứng score từ 3 gồm C05(3), C10(3), C15(3), C17(3).
- Siêu thần xấp xỉ: sự kiện score 0–1 gồm E01(1), E02(1), E07(0), E10(0), E13(1), E14(0), E15(0), E16(1), E17(0), E19(0), E20(1); đối chứng score từ 3 gồm C05(3), C10(3), C11(3), C17(4).
- Đối chứng lệch ngày ngẫu nhiên vẫn có thể trùng tiết khí/canh giờ tương tự; đây là đối chứng thời điểm, không phải mẫu dân số mọi giờ an toàn.
- Sự kiện được chọn vì nổi tiếng và có giờ công khai, thiên về thảm họa kỹ thuật/cháy/nổ; không đại diện mọi loại việc Kỳ Môn thường luận.
- Giờ địa phương dùng thẳng để lấy can chi giờ, chưa hiệu chỉnh kinh độ/giờ mặt trời thật; nơi ngoài Trung Quốc làm tiền đề giờ càng xấp xỉ, ghi thẳng là giới hạn của thiết kế.
- Siêu thần ở đây là bản xấp xỉ rút gọn, không phải siêu thần tiếp khí đầy đủ với phù đầu Giáp Tý và tích ngày chờ khí; kết quả của nó không bác bỏ hay xác nhận phái siêu thần chuẩn.

## 6. Đọc từng bàn theo đảng thế (80 bàn)

Đọc máy theo rubric: đảng thế hung là cụm cửa hung (Tử/Thương/Kinh) hội thần hung (Bạch Hổ/Đằng Xà/Huyền Vũ), can thiên bàn Canh, sao Thiên Bồng; ý tứ của bàn thảm họa kỳ vọng cụm này tụ, phản ý tứ là cụm tản hoặc cửa cát trực sử che. Phần này không chấm thêm điểm ngoài score.

### E01 sách bổ — score 2
- Cục âm độn 2, ha nguyên, ngày 辛未 giờ 戊子, trực phù 天英, trực sử 景门; đặc trưng: 8:死门+白虎; 8:蓬+死门.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E01 siêu thần xấp xỉ — score 1
- Cục âm độn 8, trung nguyên, ngày 辛未 giờ 戊子, trực phù 天心, trực sử 开门; đặc trưng: 8:庚+死门.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C01 sách bổ — score 1
- Cục dương độn 2, ha nguyên, ngày 庚辰 giờ 丙子, trực phù 天冲, trực sử 伤门; đặc trưng: 1:惊门+白虎.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C01 siêu thần xấp xỉ — score 2
- Cục dương độn 8, thuong nguyên, ngày 庚辰 giờ 丙子, trực phù 天英, trực sử 景门; đặc trưng: 1:惊门+螣蛇; 9:伤门+玄武.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E02 sách bổ — score 1
- Cục dương độn 5, thuong nguyên, ngày 庚子 giờ 丁丑, trực phù 天心, trực sử 开门; đặc trưng: 8:惊门+白虎.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E02 siêu thần xấp xỉ — score 1
- Cục dương độn 2, trung nguyên, ngày 庚子 giờ 丁丑, trực phù 天冲, trực sử 伤门; đặc trưng: 2:伤门+白虎.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C02 sách bổ — score 1
- Cục dương độn 7, trung nguyên, ngày 甲寅 giờ 乙丑, trực phù 天柱, trực sử 惊门; đặc trưng: 4:伤门+白虎.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C02 siêu thần xấp xỉ — score 1
- Cục dương độn 7, trung nguyên, ngày 甲寅 giờ 乙丑, trực phù 天柱, trực sử 惊门; đặc trưng: 4:伤门+白虎.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E03 sách bổ — score 2
- Cục dương độn 9, trung nguyên, ngày 壬申 giờ 丙午, trực phù 天辅, trực sử 杜门; đặc trưng: 1:庚+惊门; 6:死门+螣蛇.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E03 siêu thần xấp xỉ — score 2
- Cục dương độn 9, trung nguyên, ngày 壬申 giờ 丙午, trực phù 天辅, trực sử 杜门; đặc trưng: 1:庚+惊门; 6:死门+螣蛇.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C03 sách bổ — score 2
- Cục dương độn 9, ha nguyên, ngày 丙戌 giờ 甲午, trực phù 天冲, trực sử 伤门; đặc trưng: 2:庚+死门; 7:惊门+白虎.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C03 siêu thần xấp xỉ — score 0
- Cục dương độn 3, trung nguyên, ngày 丙戌 giờ 甲午, trực phù 天心, trực sử 开门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E04 sách bổ — score 0
- Cục dương độn 9, trung nguyên, ngày 乙巳 giờ 辛巳, trực phù 天蓬, trực sử 休门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E04 siêu thần xấp xỉ — score 2
- Cục dương độn 6, ha nguyên, ngày 乙巳 giờ 辛巳, trực phù 天柱, trực sử 惊门; đặc trưng: 8:伤门+玄武; 2:惊门+螣蛇.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C04 sách bổ — score 1
- Cục âm độn 8, trung nguyên, ngày 乙巳 giờ 辛巳, trực phù 天柱, trực sử 惊门; đặc trưng: 7:庚+死门.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C04 siêu thần xấp xỉ — score 0
- Cục âm độn 2, ha nguyên, ngày 乙巳 giờ 辛巳, trực phù 天蓬, trực sử 休门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E05 sách bổ — score 2
- Cục dương độn 1, trung nguyên, ngày 庚申 giờ 戊子, trực phù 天冲, trực sử 伤门; đặc trưng: 8:死门+螣蛇; 7:蓬+伤门.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E05 siêu thần xấp xỉ — score 2
- Cục dương độn 7, ha nguyên, ngày 庚申 giờ 戊子, trực phù 天英, trực sử 景门; đặc trưng: 3:惊门+白虎; 7:庚+伤门.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C05 sách bổ — score 3
- Cục dương độn 6, ha nguyên, ngày 甲辰 giờ 丙子, trực phù 天柱, trực sử 惊门; đặc trưng: 1:惊门+玄武; 9:伤门+螣蛇; 6:死门+白虎.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C05 siêu thần xấp xỉ — score 3
- Cục dương độn 6, ha nguyên, ngày 甲辰 giờ 丙子, trực phù 天柱, trực sử 惊门; đặc trưng: 1:惊门+玄武; 9:伤门+螣蛇; 6:死门+白虎.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E06 sách bổ — score 2
- Cục dương độn 1, trung nguyên, ngày 癸巳 giờ 壬戌, trực phù 天心, trực sử 开门; đặc trưng: 3:伤门+玄武; 7:惊门+螣蛇.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E06 siêu thần xấp xỉ — score 4
- Cục dương độn 4, thuong nguyên, ngày 癸巳 giờ 壬戌, trực phù 天英, trực sử 景门; đặc trưng: 3:伤门+螣蛇; 2:死门+白虎; 2:蓬+死门; 7:惊门+玄武.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C06 sách bổ — score 1
- Cục dương độn 9, trung nguyên, ngày 丙寅 giờ 戊戌, trực phù 天冲, trực sử 伤门; đặc trưng: 8:死门+玄武.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C06 siêu thần xấp xỉ — score 1
- Cục dương độn 3, thuong nguyên, ngày 丙寅 giờ 戊戌, trực phù 天心, trực sử 开门; đặc trưng: 7:伤门+白虎.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E07 sách bổ — score 2
- Cục dương độn 6, ha nguyên, ngày 癸未 giờ 辛酉, trực phù 天芮, trực sử 死门; đặc trưng: 8:伤门+玄武; 2:惊门+螣蛇.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E07 siêu thần xấp xỉ — score 0
- Cục dương độn 9, trung nguyên, ngày 癸未 giờ 辛酉, trực phù 天芮, trực sử 死门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C07 sách bổ — score 1
- Cục âm độn 5, ha nguyên, ngày 甲戌 giờ 癸酉, trực phù 天芮, trực sử 死门; đặc trưng: 8:庚+伤门.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C07 siêu thần xấp xỉ — score 1
- Cục âm độn 5, ha nguyên, ngày 甲戌 giờ 癸酉, trực phù 天芮, trực sử 死门; đặc trưng: 8:庚+伤门.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E08 sách bổ — score 3
- Cục dương độn 1, trung nguyên, ngày 丁巳 giờ 甲辰, trực phù 天芮, trực sử 死门; đặc trưng: 3:伤门+玄武; 3:庚+伤门; 7:惊门+螣蛇.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E08 siêu thần xấp xỉ — score 3
- Cục dương độn 1, trung nguyên, ngày 丁巳 giờ 甲辰, trực phù 天芮, trực sử 死门; đặc trưng: 3:伤门+玄武; 3:庚+伤门; 7:惊门+螣蛇.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C08 sách bổ — score 1
- Cục âm độn 6, ha nguyên, ngày 乙未 giờ 庚辰, trực phù 天芮, trực sử 死门; đặc trưng: 6:死门+白虎.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C08 siêu thần xấp xỉ — score 0
- Cục âm độn 9, thuong nguyên, ngày 乙未 giờ 庚辰, trực phù 天任, trực sử 生门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E09 sách bổ — score 3
- Cục dương độn 2, trung nguyên, ngày 庚申 giờ 庚辰, trực phù 天冲, trực sử 伤门; đặc trưng: 1:伤门+玄武; 9:惊门+螣蛇; 9:庚+惊门.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E09 siêu thần xấp xỉ — score 2
- Cục dương độn 8, ha nguyên, ngày 庚申 giờ 庚辰, trực phù 天英, trực sử 景门; đặc trưng: 9:惊门+白虎; 9:庚+惊门.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C09 sách bổ — score 1
- Cục âm độn 9, thuong nguyên, ngày 辛酉 giờ 壬辰, trực phù 天柱, trực sử 惊门; đặc trưng: 2:庚+死门.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C09 siêu thần xấp xỉ — score 2
- Cục âm độn 6, ha nguyên, ngày 辛酉 giờ 壬辰, trực phù 天辅, trực sử 杜门; đặc trưng: 3:蓬+伤门; 2:庚+死门.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E10 sách bổ — score 0
- Cục dương độn 3, trung nguyên, ngày 壬申 giờ 庚子, trực phù 天心, trực sử 开门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E10 siêu thần xấp xỉ — score 0
- Cục dương độn 3, trung nguyên, ngày 壬申 giờ 庚子, trực phù 天心, trực sử 开门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C10 sách bổ — score 3
- Cục âm độn 2, thuong nguyên, ngày 丁卯 giờ 庚子, trực phù 天任, trực sử 生门; đặc trưng: 1:惊门+白虎; 6:死门+玄武; 6:庚+死门.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C10 siêu thần xấp xỉ — score 3
- Cục âm độn 2, thuong nguyên, ngày 丁卯 giờ 庚子, trực phù 天任, trực sử 生门; đặc trưng: 1:惊门+白虎; 6:死门+玄武; 6:庚+死门.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E11 sách bổ — score 2
- Cục âm độn 7, thuong nguyên, ngày 己卯 giờ 癸酉, trực phù 天柱, trực sử 惊门; đặc trưng: 8:伤门+白虎; 9:死门+螣蛇.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E11 siêu thần xấp xỉ — score 2
- Cục âm độn 7, thuong nguyên, ngày 己卯 giờ 癸酉, trực phù 天柱, trực sử 惊门; đặc trưng: 8:伤门+白虎; 9:死门+螣蛇.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C11 sách bổ — score 1
- Cục dương độn 5, thuong nguyên, ngày 丙午 giờ 丁酉, trực phù 天任, trực sử 生门; đặc trưng: 8:惊门+白虎.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C11 siêu thần xấp xỉ — score 3
- Cục dương độn 8, ha nguyên, ngày 丙午 giờ 丁酉, trực phù 天芮, trực sử 死门; đặc trưng: 1:庚+死门; 1:蓬+死门; 8:惊门+白虎.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E12 sách bổ — score 2
- Cục dương độn 5, thuong nguyên, ngày 庚子 giờ 丁亥, trực phù 天柱, trực sử 惊门; đặc trưng: 8:惊门+白虎; 2:庚+伤门.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E12 siêu thần xấp xỉ — score 2
- Cục dương độn 2, trung nguyên, ngày 庚子 giờ 丁亥, trực phù 天辅, trực sử 杜门; đặc trưng: 8:庚+惊门; 2:伤门+白虎.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C12 sách bổ — score 1
- Cục dương độn 9, trung nguyên, ngày 丁亥 giờ 辛亥, trực phù 天辅, trực sử 杜门; đặc trưng: 9:庚+死门.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C12 siêu thần xấp xỉ — score 1
- Cục dương độn 9, trung nguyên, ngày 丁亥 giờ 辛亥, trực phù 天辅, trực sử 杜门; đặc trưng: 9:庚+死门.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E13 sách bổ — score 1
- Cục âm độn 6, ha nguyên, ngày 壬戌 giờ 辛亥, trực phù 天芮, trực sử 死门; đặc trưng: 7:死门+白虎.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E13 siêu thần xấp xỉ — score 1
- Cục âm độn 6, ha nguyên, ngày 壬戌 giờ 辛亥, trực phù 天芮, trực sử 死门; đặc trưng: 7:死门+白虎.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C13 sách bổ — score 2
- Cục dương độn 8, trung nguyên, ngày 己巳 giờ 乙亥, trực phù 天英, trực sử 景门; đặc trưng: 4:伤门+玄武; 6:惊门+螣蛇.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C13 siêu thần xấp xỉ — score 2
- Cục dương độn 8, trung nguyên, ngày 己巳 giờ 乙亥, trực phù 天英, trực sử 景门; đặc trưng: 4:伤门+玄武; 6:惊门+螣蛇.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E14 sách bổ — score 4
- Cục âm độn 3, ha nguyên, ngày 辛未 giờ 戊戌, trực phù 天英, trực sử 景门; đặc trưng: 8:死门+螣蛇; 7:伤门+白虎; 7:庚+伤门; 7:蓬+伤门.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E14 siêu thần xấp xỉ — score 0
- Cục âm độn 9, trung nguyên, ngày 辛未 giờ 戊戌, trực phù 天心, trực sử 开门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C14 sách bổ — score 2
- Cục âm độn 5, ha nguyên, ngày 辛未 giờ 戊戌, trực phù 天芮, trực sử 死门; đặc trưng: 8:死门+白虎; 3:庚+惊门.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C14 siêu thần xấp xỉ — score 1
- Cục âm độn 2, trung nguyên, ngày 辛未 giờ 戊戌, trực phù 天任, trực sử 生门; đặc trưng: 8:死门+白虎.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E15 sách bổ — score 1
- Cục dương độn 7, ha nguyên, ngày 庚戌 giờ 甲申, trực phù 天英, trực sử 景门; đặc trưng: 2:死门+螣蛇.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E15 siêu thần xấp xỉ — score 0
- Cục dương độn 4, thuong nguyên, ngày 庚戌 giờ 甲申, trực phù 天心, trực sử 开门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C15 sách bổ — score 3
- Cục âm độn 9, trung nguyên, ngày 庚申 giờ 甲申, trực phù 天柱, trực sử 惊门; đặc trưng: 3:伤门+白虎; 2:死门+螣蛇; 7:庚+惊门.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C15 siêu thần xấp xỉ — score 0
- Cục âm độn 3, ha nguyên, ngày 庚申 giờ 甲申, trực phù 天蓬, trực sử 休门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E16 sách bổ — score 2
- Cục dương độn 1, trung nguyên, ngày 乙巳 giờ 甲申, trực phù 天冲, trực sử 伤门; đặc trưng: 3:庚+伤门; 7:惊门+白虎.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E16 siêu thần xấp xỉ — score 1
- Cục dương độn 7, ha nguyên, ngày 乙巳 giờ 甲申, trực phù 天英, trực sử 景门; đặc trưng: 2:死门+螣蛇.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C16 sách bổ — score 2
- Cục dương độn 5, thuong nguyên, ngày 辛卯 giờ 丙申, trực phù 天任, trực sử 生门; đặc trưng: 6:死门+玄武; 6:庚+死门.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C16 siêu thần xấp xỉ — score 2
- Cục dương độn 8, ha nguyên, ngày 辛卯 giờ 丙申, trực phù 天芮, trực sử 死门; đặc trưng: 1:惊门+螣蛇; 9:伤门+玄武.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E17 sách bổ — score 4
- Cục dương độn 2, trung nguyên, ngày 辛巳 giờ 癸巳, trực phù 天辅, trực sử 杜门; đặc trưng: 4:伤门+玄武; 4:蓬+伤门; 7:庚+死门; 6:惊门+螣蛇.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E17 siêu thần xấp xỉ — score 0
- Cục dương độn 5, thuong nguyên, ngày 辛巳 giờ 癸巳, trực phù 天柱, trực sử 惊门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C17 sách bổ — score 3
- Cục dương độn 8, thuong nguyên, ngày 辛卯 giờ 癸巳, trực phù 天蓬, trực sử 休门; đặc trưng: 4:庚+伤门; 4:蓬+伤门; 6:惊门+白虎.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C17 siêu thần xấp xỉ — score 4
- Cục dương độn 2, ha nguyên, ngày 辛卯 giờ 癸巳, trực phù 天辅, trực sử 杜门; đặc trưng: 4:伤门+玄武; 4:蓬+伤门; 7:庚+死门; 6:惊门+螣蛇.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E18 sách bổ — score 3
- Cục âm độn 6, thuong nguyên, ngày 癸酉 giờ 丁巳, trực phù 天蓬, trực sử 休门; đặc trưng: 4:惊门+螣蛇; 6:伤门+玄武; 6:庚+伤门.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E18 siêu thần xấp xỉ — score 2
- Cục âm độn 3, ha nguyên, ngày 癸酉 giờ 丁巳, trực phù 天柱, trực sử 惊门; đặc trưng: 3:死门+玄武; 4:惊门+白虎.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C18 sách bổ — score 1
- Cục âm độn 5, ha nguyên, ngày 丙戌 giờ 癸巳, trực phù 天冲, trực sử 伤门; đặc trưng: 9:庚+死门.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C18 siêu thần xấp xỉ — score 0
- Cục âm độn 2, trung nguyên, ngày 丙戌 giờ 癸巳, trực phù 天英, trực sử 景门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E19 sách bổ — score 0
- Cục dương độn 2, ha nguyên, ngày 壬戌 giờ 乙巳, trực phù 天心, trực sử 开门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E19 siêu thần xấp xỉ — score 0
- Cục dương độn 2, ha nguyên, ngày 壬戌 giờ 乙巳, trực phù 天心, trực sử 开门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C19 sách bổ — score 0
- Cục dương độn 2, trung nguyên, ngày 壬寅 giờ 乙巳, trực phù 天心, trực sử 开门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C19 siêu thần xấp xỉ — score 0
- Cục dương độn 2, trung nguyên, ngày 壬寅 giờ 乙巳, trực phù 天心, trực sử 开门; đặc trưng: không có cụm hung theo rubric.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E20 sách bổ — score 3
- Cục dương độn 7, trung nguyên, ngày 戊寅 giờ 癸丑, trực phù 天芮, trực sử 死门; đặc trưng: 4:伤门+螣蛇; 7:死门+白虎; 6:惊门+玄武.
- Đảng thế: cụm hung tụ từ 3 điểm, ý tứ hung rõ theo rubric; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### E20 siêu thần xấp xỉ — score 1
- Cục dương độn 1, thuong nguyên, ngày 戊寅 giờ 癸丑, trực phù 天芮, trực sử 死门; đặc trưng: 4:伤门+白虎.
- Đảng thế: cụm hung tản/yếu, phản ý tứ so với kỳ vọng thảm họa; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C20 sách bổ — score 2
- Cục âm độn 4, ha nguyên, ngày 甲辰 giờ 乙丑, trực phù 天辅, trực sử 杜门; đặc trưng: 8:伤门+白虎; 9:死门+螣蛇.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
### C20 siêu thần xấp xỉ — score 2
- Cục âm độn 4, ha nguyên, ngày 甲辰 giờ 乙丑, trực phù 天辅, trực sử 杜门; đặc trưng: 8:伤门+白虎; 9:死门+螣蛇.
- Đảng thế: cụm hung vừa 2 điểm, đảng thế chưa áp đảo; nhận định trước mở nhãn giữ nguyên theo ngưỡng mục 2.
