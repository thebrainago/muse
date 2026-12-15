# CHAM_LAI — J0111 chấm lại J0086 và 8 ca mới bằng câu hỏi nhị phân cơ học

## 0. Kết luận thẳng

- **Không vượt tỷ lệ nền.** Khi 23 nhân vật (15 ca J0086 cộng 8 ca mới có giờ sinh) bị chấm bằng 5 câu hỏi nhị phân cố định, quy tắc cơ học chỉ đúng **53/114 = 46,5%**.
- Mức 46,5% thấp hơn nền tung đồng xu 50% và thấp hơn nền đa số theo từng câu, trung bình khoảng **57,9%**.
- Phép hoán vị 10.000 lần, hạt giống 20261216, cho **p = 0,695**: kết quả quan sát hoàn toàn nằm trong vùng dao động của việc gán nhãn ngẫu nhiên.
- Con số gốc của J0086, 58 khớp, 17 một phần, 0 sai trên 75 nhận định, tức 77,3% khớp hẳn, **không so trực tiếp được** với 46,5%, vì nhận định gốc viết rộng, hồi tố, và người chấm đã biết tiểu sử.
- Nói cách khác: J0086 đo độ khớp của câu chữ luận đoán với đời người đã biết; J0111 đo khả năng của một bộ quy tắc đóng băng trước khi nhìn kết quả. Hai phép đo cho hai đáp số khác nhau, và phép đo chặt hơn cho đáp số dưới nền.

## 1. Vì sao phải chấm lại

### 1.1. Điểm yếu của chấm gốc J0086

- Nhận định trong CA.md của J0086 được ghi trước phần đối chiếu trong cùng một file, nhưng người viết đã biết nhân vật là ai và đời họ ra sao.
- Nhận định thường ở dạng rộng: nghề nghiệp nổi bật, quyền lực, biến cố lớn, hôn nhân, thọ. Với nhân vật công chúng được chọn vì nổi tiếng, gần như ai cũng có ít nhất vài điều như vậy trong tiểu sử.
- Thang chấm ba mức khớp, một phần, sai tạo một vùng đệm lớn: 17/75 nhận định rơi vào một phần, và **0 nhận định bị chấm sai hẳn**.
- Không có nhận định nào sai hẳn trong 75 điều là dấu hiệu của thang chấm mềm, không phải dấu hiệu của hệ luận không bao giờ sai.
- Mẫu chọn toàn người nổi tiếng làm tỷ lệ nền của các sự kiện như danh tiếng, quyền lực, biến cố bị đẩy lên rất cao, nên khớp bề mặt dễ đạt mà không cần lá số.

### 1.2. Cách chấm lại ở J0111

- Mỗi nhân vật được hỏi đúng 5 câu nhị phân giống nhau, ký hiệu Q1 đến Q5, ghi trong NHAN_DINH_TRUOC.csv.
- Q1: đỉnh cao sự nghiệp hoặc danh tiếng chính đến trước tuổi 40.
- Q2: sống thọ tới ít nhất 70 tuổi.
- Q3: hôn nhân hoặc quan hệ chính bền, không đổ vỡ lớn.
- Q4: có quyền lực chính trị, tổ chức hoặc vị thế chỉ huy rõ rệt.
- Q5: có biến cố lớn làm đổi đời theo hướng bất lợi, như tù đày, lưu vong, phá sản, bệnh nặng, chết sớm trong gia đình hạt nhân, hoặc sụp đổ sự nghiệp.
- Dự đoán 0 hoặc 1 được sinh cơ học từ lá số sidereal Lahiri, whole-sign, bằng quy tắc đóng băng trong mã tính, không sửa tay theo từng người.
- Kết quả thật 0 hoặc 1 lấy từ tiểu sử công khai, ghi trong cùng bảng; một ô thiếu dữ kiện ở Barack Obama Q2 vì người còn sống và chưa tới 70, nên mẫu số là 114 chứ không phải 115.
- Ánh xạ từ chấm gốc sang nhị phân nằm ở ANH_XA_NHAN_DINH.csv: khớp bằng 1, khác bằng 0, chỉ để đặt hai con số cạnh nhau, không dùng để kết luận.

## 2. Kết quả tổng

| Nhóm | Đúng | Tổng | Tỷ lệ |
|---|---:|---:|---:|
| 15 ca gốc J0086 | 36 | 75 | 48,0% |
| 8 ca mới có giờ sinh | 17 | 39 | 43,6% |
| Toàn bộ 23 người | 53 | 114 | 46,5% |

- Nhóm mới không khá hơn nhóm gốc; nếu có gì khác, nhóm mới còn thấp hơn, dù cả 8 người đều có giờ sinh công khai.
- Điều này cắt đứt cách giải thích rằng điểm gốc cao nhờ giờ sinh tốt: khi quy tắc bị đóng băng, giờ sinh rõ không cứu được tỷ lệ đúng.
- Khoảng tin cậy thô cho 53/114 ở mức 95% xấp xỉ 37% đến 56%, chứa cả 50% lẫn vùng dưới nền đa số; mẫu 23 người quá nhỏ để khẳng định một hiệu ứng nhỏ, nhưng cũng không có tín hiệu dương nào để theo đuổi.

## 3. Kết quả theo từng câu

| Câu | Đúng | Tỷ lệ đúng | Dự đoán 1 | Thật 1 | Nền đa số |
|---|---:|---:|---:|---:|---:|
| Q1 đỉnh trước 40 | 10/23 | 43,5% | 6 | 15 | 65,2% |
| Q2 thọ từ 70 | 15/22 | 68,2% | 15 | 10 | 54,5% |
| Q3 hôn nhân bền | 10/23 | 43,5% | 7 | 12 | 52,2% |
| Q4 quyền lực | 11/23 | 47,8% | 9 | 9 | 60,9% |
| Q5 biến cố bất lợi | 7/23 | 30,4% | 7 | 13 | 56,5% |

- Chỉ Q2 vượt nền đa số của chính nó, và Q2 cũng là câu dễ nhất với mẫu người nổi tiếng sống lâu được ghi chép đầy đủ.
- Q1 và Q5 là hai chỗ hụt lớn nhất: quy tắc dự đoán quá ít đỉnh sớm và quá ít biến cố, trong khi đời thật của nhóm này dày cả hai.
- Sai lệch hệ thống theo hướng dự đoán 0 quá nhiều cho thấy ngưỡng quy tắc đặt quá chặt so với tỷ lệ nền của mẫu nổi tiếng; nhưng nới ngưỡng sau khi đã thấy kết quả sẽ là khớp dữ liệu hậu nghiệm, không còn là kiểm chứng.
- Q4 dự đoán đúng số lượng người có quyền lực, 9 dự đoán 1 so với 9 thật 1, nhưng đúng người chỉ 11/23: đúng tổng số mà sai danh tính là dạng khớp giả kinh điển.

## 4. Tách theo tầng độ tin cậy giờ sinh

Tầng giờ lấy theo phân tầng đã ghi trong CHAM_DIEM.md của J0086, cộng 8 ca mới thành nhóm riêng.

| Tầng | Người | Đúng | Tỷ lệ |
|---|---|---:|---:|
| A giờ công khai tương đối rõ | 5 | 12/25 | 48,0% |
| B giờ chưa chắc hoặc tranh cãi | 8 | 20/40 | 50,0% |
| C không giờ, giờ trưa giả định | 2 | 4/10 | 40,0% |
| 8 ca mới có giờ | 8 | 17/39 | 43,6% |

- Không tầng nào vượt nền đa số 57,9%; tầng tốt nhất cũng chỉ chạm 50%.
- Nghịch lý tầng C điểm tuyệt đối ở J0086 biến mất khi chấm cơ học: không giờ thì đúng 40%, đúng như kỳ vọng khi lagna và nhà là giả định.
- Tầng A không hơn tầng B một cách có ý nghĩa; chênh 48% so với 50% trên mẫu nhỏ là nhiễu.
- Kết luận phụ: trong phép đo này, chất lượng giờ sinh không phải biến giải thích chính. Biến chính là độ rộng của nhận định và việc người chấm có biết kết quả hay không.

## 5. Độ nhạy ±30 phút và lagna biên cung

- Lagna di chuyển khoảng 1 độ mỗi 4 phút, nên sai giờ 30 phút dịch lagna chừng 7,5 độ.
- Ca nào lagna nằm trong khoảng 7,5 độ đầu hoặc cuối cung đều có thể đổi cung lagna khi giờ lệch ±30 phút, kéo theo toàn bộ hệ nhà whole-sign đổi theo.
- Trong 23 người, các ca nhạy rõ gồm Frida Kahlo lagna Simha 0,8 độ, Walt Disney Kanya 3,2 độ, Abraham Lincoln Kumbha 3,8 độ, Jawaharlal Nehru Simha 4,2 độ, và ở đầu kia Steve Jobs Simha 29,1 độ, Indira Gandhi Karka 27,4 độ, Muhammad Ali Karka 26,5 độ, Swami Vivekananda Dhanu 26,2 độ, John Lennon Meena 26,7 độ.
- Với các ca này, một sai lệch giờ nửa tiếng, hoàn toàn plausible với giờ sinh thế kỷ 19 và đầu thế kỷ 20 ghi theo giờ địa phương, đủ lật dự đoán của nhiều câu.
- Nhưng độ nhạy này không cứu kết luận: ngay cả khi loại toàn bộ ca biên cung, phần còn lại vẫn không có cơ sở để vượt nền, vì tổng thể đã dưới nền và phép hoán vị không cho tín hiệu.
- Cách xử lý đúng cho nghiên cứu sau: ghi khoảng giờ khả thi cho từng người, chạy dự đoán ở hai đầu khoảng, và chỉ tính là dự đoán chắc khi cả hai đầu cho cùng đáp số; ca nào hai đầu khác nhau thì ghi chưa kết luận thay vì chọn đầu khớp tiểu sử.
- Chọn giờ sinh sao cho lagna khớp đời người đã biết, rồi dùng lagna đó luận ngược, là vòng tròn khép kín; J0111 tránh vòng này bằng cách đóng băng giờ đã công bố.

## 6. Đặt hai con số cạnh nhau

| Cách chấm | Mẫu | Kết quả | Đọc thế nào |
|---|---|---|---|
| J0086 gốc, nhận định rộng hồi tố | 15 người, 75 nhận định | 58 khớp, 17 một phần, 0 sai | Đo độ khớp câu chữ với tiểu sử đã biết |
| J0086 nhị phân hóa khớp bằng 1 | 15 người, 75 nhận định | 77,3% | Vẫn hồi tố, không so với nền được |
| J0111 cơ học đóng băng | 23 người, 114 ô | 46,5% | So được với nền 50% và 57,9% |
| Nền đa số theo câu | 23 người | khoảng 57,9% | Đoán toàn đáp án đông nhất đã thắng quy tắc |

- Khoảng cách 77,3% xuống 46,5% là giá của ba thứ: nhận định hẹp lại thành nhị phân, quy tắc đóng băng trước, và người chấm không được nới tay bằng mức một phần.
- Đây là bài học phương pháp chính của J0111, quan trọng hơn bản thân con số: cùng một kho lá số, đổi cách chấm là đổi kết luận.

## 7. Giới hạn của chính phép chấm lại

- Quy tắc cơ học trong J0111 là một cách vận hành hóa đơn giản của lý thuyết Vedic trong kho, không phải toàn bộ nghệ thuật luận đoán của một người hành nghề.
- Kết luận đúng phạm vi là: bộ quy tắc cơ học này, trên mẫu này, không vượt nền. Không suy ra mọi cách luận Vedic đều vô ích, và cũng không suy ra ngược lại.
- Mẫu 23 người nổi tiếng không đại diện dân số; tỷ lệ nền của mẫu này cao bất thường ở Q1, Q4, Q5.
- Kết quả thật nhị phân hóa tiểu sử phức tạp: hôn nhân bền hay không, biến cố lớn hay không, đều có vùng xám mà bảng 0/1 ép phẳng.
- Giờ sinh nhiều ca là giờ công khai thứ cấp, chưa đối chiếu giấy tờ gốc; sai giờ làm sai lagna ở ca biên cung như mục 5.
- Một ô thiếu ở Obama Q2 được loại khỏi mẫu số thay vì đoán; đây là cách xử lý đúng và đã ghi rõ.

## 8. Việc cần làm nếu muốn kiểm chứng thật

- Đăng ký trước câu hỏi, quy tắc, ngưỡng và cách chấm, rồi mới thu thập ca.
- Dùng mẫu không chọn theo nổi tiếng, có nhóm chứng cùng thời đại và lĩnh vực.
- Tách người lập lá số, người luận và người chấm thành ba vai không biết thông tin của nhau.
- Ghi khoảng giờ khả thi và xử lý lagna biên cung bằng quy tắc hai đầu khoảng ở mục 5.
- Báo cáo tỷ lệ nền và phép hoán vị cùng lúc với tỷ lệ đúng, như TY_LE_NEN.md, thay vì báo cáo tỷ lệ đúng đơn độc.
- Giữ nguyên dự đoán gốc kể cả khi sai; ca sai là dữ liệu, không phải lỗi cần sửa giờ sinh cho khớp.

## 9. Tóm tắt một đoạn

Chấm lại cơ học cho 46,5% đúng trên 114 ô, dưới nền đồng xu 50%, dưới nền đa số khoảng 57,9%, với p hoán vị 0,695. Mọi tầng giờ sinh đều không vượt nền, và ca lagna biên cung nhạy ±30 phút chỉ làm tăng bất định chứ không đổi kết luận. Điểm cao của J0086 đến từ nhận định rộng và chấm hồi tố; khi hai yếu tố đó bị loại bỏ, tín hiệu biến mất. Kết luận thẳng: **không vượt tỷ lệ nền**.

## Phụ lục. Bảng đúng sai từng người

| Người | Dự đoán Q1-Q5 | Thật Q1-Q5 | Đúng |
|---|---|---|---:|
| Mahatma Gandhi | 0 0 1 0 0 | 0 1 1 1 1 | 2/5 |
| Jawaharlal Nehru | 0 1 0 0 0 | 0 1 1 1 1 | 2/5 |
| Indira Gandhi | 0 1 0 0 0 | 0 0 1 1 1 | 1/5 |
| Rabindranath Tagore | 0 1 0 0 0 | 1 1 1 0 0 | 3/5 |
| Swami Vivekananda | 0 1 0 1 0 | 1 0 0 0 0 | 2/5 |
| Albert Einstein | 1 1 0 1 1 | 1 1 0 0 1 | 4/5 |
| Steve Jobs | 0 0 1 0 0 | 1 0 1 0 0 | 4/5 |
| Marilyn Monroe | 1 1 0 1 1 | 1 0 0 0 0 | 2/5 |
| John Lennon | 0 0 0 0 0 | 1 0 0 0 1 | 3/5 |
| Ho Chi Minh | 1 1 1 1 0 | 0 1 0 1 1 | 2/5 |
| Napoleon Bonaparte | 1 1 1 1 0 | 1 0 0 1 1 | 2/5 |
| Abraham Lincoln | 0 1 0 1 0 | 0 0 1 1 1 | 2/5 |
| Marie Curie | 1 0 0 1 1 | 1 0 1 0 0 | 2/5 |
| Muhammad Ali | 0 1 1 0 0 | 1 1 0 0 1 | 2/5 |
| Margaret Thatcher | 0 1 0 0 1 | 0 1 1 1 1 | 3/5 |
| Nikola Tesla | 0 1 0 0 0 | 1 1 0 0 0 | 4/5 |
| Charlie Chaplin | 0 1 0 0 0 | 1 1 1 0 1 | 2/5 |
| Pablo Picasso | 0 1 0 0 1 | 1 1 0 0 0 | 3/5 |
| Frida Kahlo | 1 0 0 1 0 | 0 0 0 0 1 | 2/5 |
| Barack Obama | 0 1 0 0 1 | 0 ? 1 1 0 | 1/4 |
| Walt Disney | 0 1 1 0 0 | 1 0 1 0 0 | 3/5 |
| Bruce Lee | 0 0 0 1 1 | 1 0 1 0 0 | 1/5 |
| Diana, Princess of Wales | 0 0 1 0 0 | 1 0 0 1 1 | 1/5 |

- Đọc bảng theo hàng cho thấy không người nào đúng cả 5 câu, và phân phối số đúng mỗi người trải quanh mức đoán mò.
- Đọc theo cột cho thấy Q5 là cột hụt nhất và Q2 là cột duy nhất trên nền, khớp phân tích ở mục 3.
- Ca đúng 4/5 đơn lẻ không cứu tổng thể; trong 23 người, vài ca cao là điều kỳ vọng ngay cả khi gán ngẫu nhiên.
- Tương tự, ca đúng 0/5 hoặc 1/5 không tự nó bác bỏ hệ luận; chỉ tổng thể so với nền và hoán vị mới có sức nặng.
- Bảng này là dữ liệu gốc để bất kỳ ai cũng đếm lại được 53 ô đúng mà không cần tin lời người viết.

## Phụ lục. Kiểm tra độ nhạy cách tính

- Tính khớp bằng 1 và một phần bằng 0,5 như J0086: điểm nhãn 66,5/75, tức 88,7%, vẫn hồi tố.
- Tính khớp bằng 1 và một phần bằng 0: 58/75, tức 77,3%, vẫn hồi tố.
- Tính cơ học nhị phân J0111: 53/114, tức 46,5%, là con số duy nhất so được với nền.
- Loại 2 ca không giờ khỏi J0111: còn 49/104, tức 47,1%, vẫn dưới nền đa số của phần còn lại.
- Chỉ giữ 8 ca mới có giờ: 17/39, tức 43,6%, thấp nhất trong các nhóm.
- Mọi cách cắt mẫu hợp lý đều cho cùng một hướng kết luận; kết quả không phụ thuộc một lựa chọn trình bày duy nhất.
- Cách cắt duy nhất cho con số cao là quay lại nhận định rộng hồi tố, tức bỏ chính phép kiểm chứng.

