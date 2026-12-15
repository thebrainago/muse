# CA J0109 — 24 ca nghiệm lý Vedic, dự đoán đối chiếu sự thật

Mẫu gồm 24 người đã mất, trong đó 9 nữ, có giờ sinh công khai mức B theo Astro-Databank và chưa kiểm chứng độc lập. Lagna, Chandra rashi và nakshatra tính theo Lahiri, whole-sign, pyswisseph. Nhận định sinh bằng quy tắc cơ học cố định từ bhava, ghi trong NHAN_DINH_TRUOC.csv trước bước mã hóa đối chiếu trong script chấm; người luận đã biết các nhân vật nổi tiếng nên đây không phải nghiệm lý mù hoàn toàn. Chi tiết nguồn ở NHAN_VAT.csv, tỷ lệ nền và hoán vị ở TY_LE.md.

## Mã năm câu nhị phân

- Q1: cưới trước 30 tuổi. Quy tắc dự đoán 1 khi Venus ở bhava 1, 4, 5, 7, 9 hoặc 10, hoặc chủ bhava 7 ở bhava 1, 4, 7 hoặc 10.
- Q2: ly hôn ít nhất một lần. Quy tắc dự đoán 1 khi Mars ở bhava 7 hoặc 8, Rahu ở bhava 7, hoặc chủ bhava 7 ở bhava 6, 8 hoặc 12.
- Q3: mất trước 60 tuổi. Quy tắc dự đoán 1 khi Saturn hoặc Mars ở bhava 8, hoặc chủ bhava 8 ở bhava 6, 8 hoặc 12.
- Q4: có con. Quy tắc dự đoán 1 khi Jupiter ở bhava 1, 5 hoặc 9, hoặc chủ bhava 5 ở bhava 1, 4, 7 hoặc 10.
- Q5: mất cha trước 20 tuổi. Quy tắc dự đoán 1 khi Sun ở bhava 6, 8 hoặc 12, hoặc chủ bhava 9 ở bhava 6, 8 hoặc 12.

Trong bảng, chuỗi năm ký tự luôn theo thứ tự Q1 Q2 Q3 Q4 Q5; 1 là có, 0 là không. Cột chấm ghi số câu khớp và chuỗi dấu khớp theo cùng thứ tự: Đ là đúng, S là sai. Cột bhava then chốt ghi nhà của Venus, Mars, Saturn, Jupiter, Sun theo thứ tự Ve, Ma, Sa, Ju, Su.

## Bảng 24 ca

| Mã | Người, ngày giờ sinh công khai | Lagna và độ; Lagna khi lệch trừ/cộng 30 phút | Moon rashi / nakshatra | Bhava Ve-Ma-Sa-Ju-Su | Dự đoán Q1–Q5 | Thật Q1–Q5 | Chấm |
|---|---|---|---|---|---|---|---|
| NV01 | Elvis Presley (nam, 1935-01-08 04:35, Tupelo) | Vrishchika 19.4°; Vrishchika / Vrishchika; ổn định | Kumbha / Shatabhisha | 12-2-4-11-2 | 01000 | 01110 | 3/5, ĐĐSSĐ |
| NV02 | James Dean (nam, 1931-02-08 02:00, Marion) | Tula 29.7°; Tula / Vrishchika; nhạy biên | Tula / Swati | 9-4-3-10-4 | 10000 | 00100 | 3/5, SĐSĐĐ |
| NV03 | Bruce Lee (nam, 1940-11-27 07:12, San Francisco) | Vrishchika 13.2°; Vrishchika / Vrishchika; ổn định | Tula / Swati | 6-12-6-12-1 | 01101 | 10110 | 1/5, SSĐSS |
| NV04 | Audrey Hepburn (nữ, 1929-05-04 03:00, Brussels) | Kumbha 5.7°; Makara / Kumbha; nhạy biên | Kumbha / Shatabhisha | 3-4-11-6-3 | 00000 | 11010 | 2/5, SSĐSĐ |
| NV05 | Elizabeth Taylor (nữ, 1932-02-27 02:30, London) | Vrishchika 20.4°; Vrishchika / Vrishchika; ổn định | Tula / Vishakha | 9-4-3-4-4 | 10011 | 11010 | 3/5, ĐSĐĐS |
| NV06 | Grace Kelly (nữ, 1929-11-12 05:31, Philadelphia) | Tula 11.8°; Tula / Tula; ổn định | Kumbha / Purva Bhadrapada | 8-1-3-2-1 | 11100 | 10110 | 3/5, ĐSĐSĐ |
| NV07 | Diana Spencer (nữ, 1961-07-01 19:45, Sandringham) | Vrishchika 25.1°; Vrishchika / Dhanu; nhạy biên | Kumbha / Dhanishta | 3-8-3-10-8 | 01111 | 11110 | 3/5, SĐĐĐS |
| NV08 | Michael Jackson (nam, 1958-08-29 19:33, Gary) | Kumbha 16.8°; Kumbha / Kumbha; ổn định | Kumbha / Purva Bhadrapada | 9-7-10-3-7 | 11100 | 01110 | 3/5, SĐĐSĐ |
| NV09 | Whitney Houston (nữ, 1963-08-09 20:55, Newark) | Kumbha 15.1°; Kumbha / Kumbha; ổn định | Meena / Revati | 2-7-12-8-6 | 01101 | 11110 | 2/5, SĐĐSS |
| NV10 | Kurt Cobain (nam, 1967-02-20 19:20, Aberdeen) | Simha 26.6°; Simha / Kanya; nhạy biên | Mithuna / Ardra | 12-7-8-3-7 | 01100 | 10110 | 2/5, SSĐSĐ |
| NV11 | Jim Morrison (nam, 1943-12-08 11:55, Melbourne FL) | Makara 19.8°; Makara / Makara; ổn định | Mesha / Bharani | 8-12-6-5-11 | 11010 | 00100 | 1/5, SSSSĐ |
| NV12 | Janis Joplin (nữ, 1943-01-19 09:45, Port Arthur) | Kumbha 2.5°; Makara / Kumbha; nhạy biên | Mithuna / Ardra | 5-12-4-11-12 | 11101 | 00100 | 2/5, SSĐĐS |
| NV13 | Jimi Hendrix (nam, 1942-11-27 10:15, Seattle) | Dhanu 15.7°; Dhanu / Dhanu; ổn định | Karka / Pushya | 8-12-6-11-12 | 01101 | 00100 | 3/5, ĐSĐĐS |
| NV14 | Bob Marley (nam, 1945-02-06 02:30, Nine Mile) | Vrishchika 21.6°; Vrishchika / Vrishchika; ổn định | Vrishchika / Anuradha | 11-3-8-3-3 | 00100 | 10111 | 2/5, SĐĐSS |
| NV15 | David Bowie (nam, 1947-01-08 09:00, Brixton) | Makara 10.3°; Dhanu / Makara; nhạy biên | Karka / Pushya | 10-12-7-12-12 | 10111 | 11010 | 2/5, ĐSSĐS |
| NV16 | Prince (nam, 1958-06-07 18:17, Minneapolis) | Tula 23.4°; Tula / Tula; ổn định | Kumbha / Shatabhisha | 12-8-2-6-8 | 01101 | 01110 | 3/5, ĐĐĐSS |
| NV17 | Robin Williams (nam, 1951-07-21 13:34, Chicago) | Tula 7.7°; Tula / Tula; ổn định | Kumbha / Shatabhisha | 6-10-12-9-10 | 10110 | 11010 | 3/5, ĐSSĐĐ |
| NV18 | Heath Ledger (nam, 1979-04-04 06:30, Perth) | Meena 19.3°; Meena / Meena; ổn định | Mithuna / Ardra | 5-1-6-1-1 | 11010 | 00110 | 2/5, SSSĐĐ |
| NV19 | John F. Kennedy (nam, 1917-05-29 15:00, Brookline) | Kanya 27.3°; Kanya / Tula; nhạy biên | Simha / Purva Phalguni | 9-8-11-8-9 | 11100 | 00110 | 2/5, SSĐSĐ |
| NV20 | Martin Luther King Jr. (nam, 1929-01-15 12:00, Atlanta) | Mesha 20.9°; Mesha / Vrishabha; nhạy biên | Kumbha / Purva Bhadrapada | 1-10-9-2-10 | 10010 | 10110 | 4/5, ĐĐSĐĐ |
| NV21 | Frida Kahlo (nữ, 1907-07-06 08:30, Coyoacan) | Simha 0.8°; Karka / Simha; nhạy biên | Vrishabha / Krittika | 11-12-8-5-11 | 01111 | 11100 | 2/5, SĐĐSS |
| NV22 | Sylvia Plath (nữ, 1932-10-27 14:10, Boston) | Kumbha 6.4°; Makara / Kumbha; nhạy biên | Kanya / Hasta | 7-9-12-6-9 | 10100 | 10111 | 3/5, ĐĐĐSS |
| NV23 | Amelia Earhart (nữ, 1897-07-24 23:30, Atchison) | Mesha 11.1°; Meena / Mesha; nhạy biên | Vrishabha / Rohini | 5-4-8-5-4 | 10110 | 00100 | 3/5, SĐĐSĐ |
| NV24 | Sigmund Freud (nam, 1856-05-06 18:30, Freiberg) | Tula 17.9°; Tula / Tula; ổn định | Vrishabha / Rohini | 6-8-9-12-7 | 01100 | 00010 | 2/5, ĐSSSĐ |

Tổng chấm là 59/120, tức 49,2%. Không người nào khớp cả năm câu; điểm cao nhất là Martin Luther King Jr. với 4/5, thấp nhất là Bruce Lee và Jim Morrison với 1/5. Phân bố điểm từng người: 4/5 có 1 người, 3/5 có 10 người, 2/5 có 11 người, 1/5 có 2 người.

## Lagna nhạy biên khi giờ sinh lệch 30 phút

Có 11/24 ca đổi Lagna trong cửa sổ trừ 30 phút tới cộng 30 phút, nên mọi kết luận phụ thuộc bhava của các ca này đều kém chắc nếu giờ sinh sai lệch cỡ nửa giờ: NV02 James Dean (Tula 29.7°, biên Tula / Vrishchika); NV04 Audrey Hepburn (Kumbha 5.7°, biên Makara / Kumbha); NV07 Diana Spencer (Vrishchika 25.1°, biên Vrishchika / Dhanu); NV10 Kurt Cobain (Simha 26.6°, biên Simha / Kanya); NV12 Janis Joplin (Kumbha 2.5°, biên Makara / Kumbha); NV15 David Bowie (Makara 10.3°, biên Dhanu / Makara); NV19 John F. Kennedy (Kanya 27.3°, biên Kanya / Tula); NV20 Martin Luther King Jr. (Mesha 20.9°, biên Mesha / Vrishabha); NV21 Frida Kahlo (Simha 0.8°, biên Karka / Simha); NV22 Sylvia Plath (Kumbha 6.4°, biên Makara / Kumbha); NV23 Amelia Earhart (Mesha 11.1°, biên Meena / Mesha).

Mười ba ca còn lại giữ nguyên Lagna ở cả hai đầu cửa sổ lệch 30 phút. Tuy vậy, nhóm nhạy biên chấm 28/55, tức 50,9%, còn nhóm ổn định chấm 31/65, tức 47,7%; chênh lệch nhỏ này không cứu được kết quả chung và không được dùng hậu nghiệm để loại ca sai. Nó chỉ cho thấy độ nhạy giờ sinh là một khoảng trống thật, nhưng không phải lời giải thích đủ cho việc bộ quy tắc thua tỷ lệ nền.

## Đọc kết quả theo từng câu

| Câu | Trúng | Tỷ lệ nền chọn đáp án đa số | Nhận xét |
|---|---|---|---|
| Q1 cưới trước 30 | 10/24 = 41,7% | 54,2% | Thua nền |
| Q2 ly hôn ít nhất một lần | 11/24 = 45,8% | 58,3% | Thua nền |
| Q3 mất trước 60 | 16/24 = 66,7% | 79,2% | Thua nền; nền cao vì mẫu chọn nhiều người mất sớm |
| Q4 có con | 9/24 = 37,5% | 75,0% | Thua nền rõ nhất |
| Q5 mất cha trước 20 | 13/24 = 54,2% | 91,7% | Thua nền; sự kiện hiếm, đoán 0 thường xuyên đã thắng lớn |
| Tổng | 59/120 = 49,2% | 71,7% trung bình | Không vượt nền |

Hoán vị 1000 lần với seed 42, gán dự đoán của lá số người này cho tiểu sử người khác, cho trung bình 52,8%, phân vị 95% là 59,2% và tối đa 65,8%. Kết quả thật 49,2% thấp hơn cả trung bình hoán vị. Kết luận thẳng: bộ quy tắc cơ học đã đăng ký trong J0109 không có bằng chứng dự đoán trên mẫu này. Điều này không tự nó bác bỏ toàn bộ truyền thống Vedic, vì quy tắc ở đây cố ý rút gọn thành vị trí bhava và bỏ qua phần lớn Tượng pháp, đảng thế, dasha, varga cùng bối cảnh đời sống; nhưng cũng không được viện các lớp bị bỏ qua để tuyên bố ngược lại rằng một cách luận khác chắc chắn sẽ thắng, nếu chưa đăng ký trước và chấm mù trên mẫu mới.
