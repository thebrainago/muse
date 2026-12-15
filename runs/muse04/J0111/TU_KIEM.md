# TU_KIEM — J0111 bảng tiêu chí đạt và chưa đạt, kèm bằng chứng

## 0. Cách đọc bảng

- Đạt nghĩa là có bằng chứng kiểm tra lại được trong hồ sơ J0111.
- Chưa đạt nghĩa là chưa có bằng chứng đủ, dù việc có thể đã làm một phần.
- Không tính ý định, lời hứa hay uy tín truyền thống là bằng chứng.
- Mọi con số dưới đây lấy từ CHAM_LAI.md, TY_LE_NEN.md và các bảng CSV đi kèm.
- Kết luận cuối bảng phải khớp kết luận của hai file đó: không vượt tỷ lệ nền.

## 1. Bảng tiêu chí chính

| Mã | Tiêu chí | Yêu cầu | Bằng chứng trong hồ sơ | Kết quả |
|---|---|---|---|---|
| TK01 | Ánh xạ nhận định gốc | 75 nhận định J0086 chuyển thành nhị phân, giữ ý gốc | ANH_XA_NHAN_DINH.csv có 75 dòng dữ liệu cộng dòng tiêu đề | Đạt |
| TK02 | Chấm lại nhóm gốc | 15 ca J0086 chấm bằng 5 câu Q1 đến Q5 | Đúng 36/75 ô, tức 48,0% | Đạt |
| TK03 | Ca mới tối thiểu | Ít nhất 8 nhân vật mới có giờ sinh công khai, không trùng danh sách cấm | Đúng 8 ca mới trong NHAN_VAT_MOI.csv | Đạt |
| TK04 | Mẫu gộp tối thiểu | Mẫu gộp ít nhất 20 người | 15 ca gốc cộng 8 ca mới bằng 23 người | Đạt |
| TK05 | Nhận định ghi trước | Nhận định nhị phân của ca mới ghi trước khi đối chiếu | NHAN_DINH_TRUOC.csv ghi dự đoán Q1 đến Q5 cho toàn bảng | Đạt một phần |
| TK06 | Đóng băng quy tắc | Quy tắc sinh dự đoán cố định, không sửa tay theo người | Quy tắc cơ học Lahiri, whole-sign, ghi trong CHAM_LAI.md | Đạt |
| TK07 | Mẫu số rõ ràng | Ô thiếu loại khỏi mẫu số, ghi lý do | 114 ô thay vì 115, thiếu Barack Obama Q2 chưa tới 70 tuổi | Đạt |
| TK08 | Tỷ lệ đúng tổng | Báo cáo số đúng và tỷ lệ trên mẫu gộp | 53/114 ô, tức 46,5% | Đạt |
| TK09 | Nền đồng xu | So với nền đoán ngẫu nhiên 50% | 46,5% nằm dưới 50%, thiếu khoảng 4 ô so kỳ vọng 57/114 | Đạt |
| TK10 | Nền đa số theo câu | Tính nền đa số từng câu và toàn bảng | Q1 65,2%, Q2 54,5%, Q3 52,2%, Q4 60,9%, Q5 56,5%, toàn bảng khoảng 57,9% | Đạt |
| TK11 | Thắng nền đa số | Tỷ lệ đúng phải cao hơn nền đa số mới gọi là vượt nền | 46,5% thấp hơn 57,9%, thua khoảng 13 ô | Chưa đạt |
| TK12 | Hoán vị đủ lần | Hoán vị lá số và tiểu sử ít nhất 1.000 lần, hạt giống cố định | 10.000 lần, hạt giống 20261216 | Đạt |
| TK13 | Giá trị p hoán vị | Báo cáo p và cách hiểu p | p bằng 0,695, gán sai người thường tốt ngang gán đúng | Đạt |
| TK14 | Tín hiệu hoán vị | p nhỏ mới ủng hộ thông tin riêng của lá số | p bằng 0,695 là lớn, không ủng hộ | Chưa đạt |
| TK15 | Kết luận thẳng | Nói rõ vượt nền hay không, không nói vòng | Không vượt tỷ lệ nền, ghi ở đầu CHAM_LAI.md và TY_LE_NEN.md | Đạt |
| TK16 | Tách tầng giờ sinh | Báo cáo kết quả theo tầng độ tin cậy giờ | A 48,0%, B 50,0%, C 40,0%, ca mới 43,6% | Đạt |
| TK17 | Độ nhạy giờ | Thử lệch cộng trừ 30 phút cho lagna biên cung | Liệt kê ca biên và quy tắc hai đầu khoảng trong CHAM_LAI.md | Đạt một phần |
| TK18 | Báo cáo đủ năm câu | Không giấu câu thua, không chỉ nêu câu thắng | Q1 43,5%, Q2 68,2%, Q3 43,5%, Q4 47,8%, Q5 30,4% | Đạt |
| TK19 | Phân biệt hồi tố | Không so trực tiếp điểm hồi tố với điểm cơ học | 77,3% của J0086 ghi rõ là hồi tố, nhận định rộng, không mù | Đạt |
| TK20 | Không bịa ca | Mọi ca và giờ sinh có nguồn công khai, chỗ chưa chắc ghi chưa chắc | NHAN_VAT_MOI.csv có cột nguồn và cột độ tin cậy giờ | Đạt |

## 2. Bằng chứng chi tiết cho bốn tiêu chí trọng tâm

### 2.1. Ít nhất 8 ca mới

- Ca mới thứ nhất: Nikola Tesla, giờ công khai chưa chắc, lagna Meena.
- Ca mới thứ hai: Charlie Chaplin, giờ công khai chưa chắc, lagna Tula.
- Ca mới thứ ba: Pablo Picasso, giờ công khai, lagna Karka.
- Ca mới thứ tư: Frida Kahlo, giờ công khai chưa chắc, lagna Simha 0,8 độ, biên cung.
- Ca mới thứ năm: Barack Obama, giờ giấy khai sinh, lagna Makara.
- Ca mới thứ sáu: Walt Disney, giờ công khai, lagna Kanya 3,2 độ, biên cung.
- Ca mới thứ bảy: Bruce Lee, giờ công khai, lagna Vrishchika.
- Ca mới thứ tám: Diana, Princess of Wales, giờ công khai, lagna Vrishchika.
- Tám ca không trùng 15 ca J0086 và không trùng danh sách J0099 nêu trong đề.
- Nhóm mới đúng 17/39 ô, tức 43,6%, vẫn dưới nền đa số 57,9%.
- Tiêu chí số lượng đạt; tiêu chí chất lượng giờ chỉ đạt một phần vì ba ca giờ chưa chắc.

### 2.2. Tỷ lệ nền

- Nền đồng xu là 50%, kỳ vọng đúng 57/114 ô.
- Nền đa số toàn bảng khoảng 66/114 ô, tức khoảng 57,9%.
- Tử số đa số từng câu: Q1 15, Q2 12, Q3 12, Q4 14, Q5 13.
- Quy tắc cơ học đúng 53 ô, thua nền đa số khoảng 13 ô và thua kỳ vọng đồng xu 4 ô.
- Chỉ Q2 thắng nền của chính nó, đúng 68,2% so nền 54,5%.
- Q5 thua nặng nhất, đúng 30,4% so nền 56,5%.
- Báo cáo tỷ lệ đúng mà không kèm nền bị coi là chưa đạt chuẩn trình bày.

### 2.3. Phép hoán vị

- Giữ nguyên dự đoán từng người, xáo vectơ kết quả thật giữa 23 người.
- Lặp 10.000 lần, vượt yêu cầu tối thiểu 1.000 lần của đề.
- Hạt giống 20261216 ghi cố định để người khác chạy lại ra cùng kết quả.
- Giá trị p bằng 0,695: khoảng 69,5% lần xáo cho số đúng bằng hoặc cao hơn 53.
- Đây là bằng chứng chống lại khẳng định lá số mang thông tin riêng trong phép đo này.
- Hoán vị không chứng minh mọi cách luận đều sai; phạm vi kết luận giữ hẹp như vậy.

### 2.4. Kết luận không vượt nền

- Ba mốc so cùng cho một hướng: dưới đồng xu, dưới đa số, p hoán vị lớn.
- Mọi tầng giờ sinh đều dưới nền đa số, kể cả 8 ca mới có giờ.
- Mọi cách cắt mẫu hợp lý trong phụ lục CHAM_LAI.md đều giữ hướng kết luận.
- Cách duy nhất cho số cao là quay lại nhận định rộng hồi tố của J0086.
- Vì vậy câu kết luận chuẩn là: không vượt tỷ lệ nền.
- Bất kỳ file thực chiến nào nói ngược câu này đều bị coi là sai chuẩn J0111.

## 3. Tiêu chí chưa đạt và việc còn thiếu

| Mã | Tiêu chí chưa đạt | Vì sao chưa đạt | Việc cần làm để đạt |
|---|---|---|---|
| CK01 | Mẫu đại diện dân số | 23 người đều nổi tiếng, chọn theo tiểu sử dày | Mẫu vài trăm người không chọn theo nổi tiếng |
| CK02 | Nhóm chứng | Không có nhóm người thường ghép cặp | Ghép chứng theo thời đại, giới, lĩnh vực |
| CK03 | Mù ba lớp | Chưa tách trọn lập lá số, luận và chấm | Ẩn danh lá số, ba vai độc lập, dấu thời gian |
| CK04 | Đăng ký trước độc lập | Chưa có bản đăng ký trước bên ngoài hồ sơ job | Lưu đăng ký trước khi thu thập ca mới |
| CK05 | Giờ sinh giấy tờ gốc | Nhiều giờ là nguồn thứ cấp, ba ca mới giờ chưa chắc | Đối chiếu giấy tờ, ghi khoảng giờ khả thi |
| CK06 | Hai đầu khoảng đầy đủ | Mới liệt kê ca biên và quy tắc, chưa chạy trọn mọi ca | Chạy dự đoán hai đầu khoảng cộng trừ 30 phút |
| CK07 | Lực thống kê cho hiệu ứng nhỏ | 23 người, khoảng tin cậy 37,6% đến 55,6% còn rộng | Mẫu lớn hơn nhiều, tính lực trước khi thu thập |
| CK08 | Lặp lại độc lập | Chưa có mẫu thứ hai kiểm chứng lại | Lặp lại với mẫu mới và người luận mới |
| CK09 | Biến tượng đo được | Bối cảnh chưa mã hóa thành biến ghi trước | Đăng ký biến bối cảnh và cách nó đổi dự đoán |
| CK10 | Người luận giỏi hơn quy tắc | Chưa đo tay nghề người luận bằng phép mù riêng | Nhiều người luận độc lập, dự đoán đóng băng |

- Mười mục chưa đạt trên không đảo ngược kết luận không vượt nền.
- Chúng giới hạn phạm vi kết luận và chỉ đường cho lần kiểm chứng sau.
- Ghi chưa đạt thẳng thắn là một phần của chuẩn chất lượng, không phải lỗi trình bày.

## 4. Tự kiểm trình bày và đạo đức

| Mã | Tiêu chí | Bằng chứng | Kết quả |
|---|---|---|---|
| DK01 | Tiếng Việt có dấu, giữ thuật ngữ gốc | Toàn bộ file J0111 viết tiếng Việt có dấu, thuật ngữ Phạn giữ nguyên | Đạt |
| DK02 | Đúng thuật ngữ Tượng pháp và đảng thế | Hai thuật ngữ dùng trong THUC_CHIEN.md và TY_LE_NEN.md | Đạt |
| DK03 | Không bịa ca, ngày sinh, giờ sinh | Ca mới có nguồn công khai, giờ chưa chắc ghi chưa chắc | Đạt |
| DK04 | Giả định ghi rõ là giả định | Ba ví dụ hiện đại trong THUC_CHIEN.md đều ghi giả định | Đạt |
| DK05 | Không dự báo thọ cho người sống | Q2 ghi không áp dụng cho người đang sống | Đạt |
| DK06 | Không dự báo bệnh cho người sống | Mục đạo đức THUC_CHIEN.md cấm phán bệnh và phán thọ | Đạt |
| DK07 | Ca sai giữ nguyên | Bảng đúng sai từng người giữ cả ca đúng 1/5 | Đạt |
| DK08 | Không sửa giờ cho khớp tiểu sử | Giờ công bố đóng băng, ca biên ghi độ nhạy | Đạt |

## 5. Phán quyết tự kiểm cuối

- Phần phương pháp của đề đạt: ánh xạ, chấm lại, 8 ca mới, nền, hoán vị, tầng giờ.
- Phần tín hiệu dự báo chưa đạt: tỷ lệ đúng dưới cả ba mốc so.
- Phần khái quát chưa đạt: mẫu nổi tiếng, thiếu nhóm chứng, thiếu mù ba lớp, lực còn yếu.
- Ba phán quyết trên cùng tồn tại, không mục nào xóa mục nào.
- Câu chốt để trích dẫn: trên 23 nhân vật công chúng, quy tắc cơ học đúng 46,5%.
- Nền đa số khoảng 57,9%, p hoán vị 0,695 với hạt giống 20261216.
- Kết luận: **không vượt tỷ lệ nền**.
