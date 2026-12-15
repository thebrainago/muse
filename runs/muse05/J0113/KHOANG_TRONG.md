# KHOANG_TRONG — Giới hạn của nghiệm lý J0113

Kết luận không vượt nền (trúng 53,1%, nền 61,5%, hoán vị phân vị 95% là 55,2%) phải đọc kèm các khoảng trống dưới đây. Chúng giải thích vì sao kết quả yếu, nhưng không cứu được kết luận: với dữ liệu và rubric hiện có, chưa có bằng chứng phân biệt hơn nền.

## 1. Không giờ sinh, toàn mẫu 3 trụ

Cả 24 người đều ghi không rõ giờ sinh trong NHAN_VAT.csv; nhóm có giờ sinh chắc là 0 ca. Thiếu trụ giờ làm mất cung con cái/hậu vận, một phần căn nhật chủ, và khả năng tách ca có giờ để so. Nhiều giờ sinh của người nổi tiếng lưu truyền trên mạng không có nguồn sơ cấp nên đề không dùng — đúng chuẩn, nhưng hệ quả là nghiệm lý này chỉ kiểm rubric 3 trụ, không kiểm Manh Phái đầy đủ tứ trụ.

## 2. Thiên lệch chọn mẫu người nổi tiếng, chết trẻ

Mẫu gồm ca sĩ, diễn viên, chính khách nổi tiếng; Q3 mất trước 60 chiếm 66,7% mẫu, cao xa tuổi thọ nền dân số. Nền vì thế bị đẩy lên 61,5% và rubric khó vượt. Ngược lại, chọn người nổi tiếng cũng làm Q4 lãnh đạo chiếm 29,2%, cao hơn dân số rất nhiều. Mẫu này không đại diện cho nữ mệnh hay người sinh sau 1940 nói chung; kết luận chỉ áp cho mẫu và rubric đã dùng. Nhóm sinh sau 1940 trúng 50,0%, nhóm trước 1940 trúng 57,5% — khác biệt nhỏ trên 14 và 10 người, không đủ ý nghĩa.

## 3. Rubric rút gọn, chưa đại vận/lưu niên

Rubric chỉ đếm dấu tĩnh trên 3 trụ: tinh phối ngẫu, cung ngày xung/hại/hợp, hỗn tạp, đảng thế tỷ kiếp/quan sát, căn, ấn, quan ấn tân vị. Manh Phái thực hành còn xét tân chủ–thể dụng theo từng câu hỏi, làm công giữa các trụ, đại vận và lưu niên kích hoạt. Q1 cưới trước 30 và Q3 mất trước 60 là câu hỏi thời điểm; không vận hạn thì rubric gần như đoán mò thời gian, trúng 50,0% cả hai câu. Đây là khoảng trống lớn nhất về phương pháp.

## 4. Không mù

Người lập rubric biết tiểu sử các nhân vật nổi tiếng. Giảm thiên lệch bằng rubric cơ học cố định, đăng ký nhận định trước trong NHAN_DINH_TRUOC.csv kèm mã băm, và phép hoán vị seed cố định. Nhưng chọn câu hỏi, chọn dấu và chọn ngưỡng vẫn do người biết kết quả thực hiện; không loại trừ được việc rubric vô tình hợp với mẫu. Muốn mù thật cần người thứ ba giữ đáp án và người luận không biết danh tính — chưa làm được trong đề này.

## 5. Câu hỏi nhị phân thô

Cưới trước/sau 30, ly hôn có/không, mất trước/sau 60, lãnh đạo có/không nén đời người thành một bit. Ca sát ngưỡng (Virginia Woolf mất 59 tuổi), ca không có điều kiện tiên quyết (Janis Joplin chưa kết hôn nên không ly hôn), ca nguyên nhân ngoài lá số (ám sát, mất tích, nghề mạo hiểm) đều bị chấm như nhau. Q4 trộn quan của nghề, quan của hôn nhân và quan nhà nước nên dương tính giả nhiều.

## 6. Số liệu tiểu sử một nguồn

Ngày sinh và kết quả lấy từ Wikipedia tiếng Anh, URL ghi trong NHAN_VAT.csv và CA.md. Chưa đối chiếu nguồn sơ cấp cho từng mốc cưới/ly hôn; số tuổi và tình trạng hôn nhân của vài nhân vật có dị bản nhỏ. Sai lệch một ca đổi tỷ lệ trúng khoảng 1 điểm phần trăm trên 96 nhận định, không đổi kết luận không vượt nền, nhưng cần ghi rõ.

## 7. Việc cần làm để kiểm lại cho đáng

- Mẫu lớn hơn, chọn theo tiêu chí đăng ký trước, gồm người thường có giờ sinh chắc từ hồ sơ, không chỉ người nổi tiếng.
- Luận mù: tách người giữ đáp án khỏi người lập rubric.
- Rubric đầy đủ tứ trụ + đại vận/lưu niên, ngưỡng cố định trước, vẫn tính nền và hoán vị như đề này.
- Kiểm riêng Q2 ly hôn, câu duy nhất trên nền, bằng mẫu độc lập; không dùng lại 24 ca này để vừa chỉnh rubric vừa chấm.
