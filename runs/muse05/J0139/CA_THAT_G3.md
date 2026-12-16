# CA_THAT_G3 — Ca thật có phân xử được can năm hay can ngày không

Kết luận thẳng: **không**. Hai bộ ca thật tách hai phép là J0106 và J0119; cả hai phép đều dưới tỷ lệ nền ở cả hai job và thứ hạng hai phép đảo nhau giữa hai mẫu. Các bộ ca thật Kỳ Môn khác trong repo (J0082, J0112, J0122) không tách số theo cung mệnh can năm/can ngày nên không bổ sung được bằng chứng phân xử.

## Hai bộ ca thật tách hai phép

| Job | Mẫu | Phép A can năm | Phép B can ngày | Tỷ lệ nền gộp | Hoán vị |
|---|---|---|---|---|---|
| J0106 (muse01) | 22 người rất nổi tiếng, 4 câu, 88 nhận định/nhánh | 45/88 = 51,1% | 40/88 = 45,5% | 63,6% | Trung bình A 55,4% (phân vị 95: 62,5%), B 53,8% (61,4%); không có p |
| J0119 (muse03) | 24 người ít nổi tiếng hơn, 5 câu, 120 nhận định/nhánh | 65/120 = 54,2% | 74/120 = 61,7% | 80,0% | A trung bình 54,6%, p = 0,691; B trung bình 57,3%, p = 0,102 |

Nguồn: `runs/muse01/J0106/TY_LE.md`, `runs/muse03/J0119/TY_LE.md`. Tỷ lệ trên tính lại từ tử/mẫu bằng code, khớp số công bố (51,1; 45,5; 54,2; 61,7). Nền từng câu: J0106 Q1 86,4%, Q2 54,5%, Q3 50,0%, Q4 63,6%; J0119 Q1 100% (0/24 là lãnh đạo), Q2 70,8%, Q3 62,5%, Q4 75%, Q5 91,7%.

Chuẩn quy trình hai job khác nhau: J0106 hồi tố, tiểu sử công khai đã biết, không mù, nhận định ghi trước bước đối chiếu trong quy trình code kèm sha256, can năm theo năm dương lịch chưa chỉnh Lập Xuân (`runs/muse01/J0106/KHOANG_TRONG.md`). J0119 đăng ký trước khóa mẫu, câu hỏi, thuật toán, quy tắc điểm và tiêu chí vượt nền, can năm theo Lập Xuân, nhưng không mù tiểu sử hoàn toàn, giờ sinh mức B, không có ca Giáp (`runs/muse03/J0119/DANG_KY_TRUOC.md`, `runs/muse03/J0119/KHOANG_TRONG.md`).

## Vì sao thứ hạng đảo

- J0106: A hơn B 5 nhận định trên 88 (45 so 40), tức 5,7 điểm phần trăm, nhưng cả hai dưới nền 63,6% và dưới trung bình hoán vị của chính mình.
- J0119: B hơn A 9 nhận định trên 120 (74 so 65), tức 7,5 điểm phần trăm; theo người A thắng 3, B thắng 7, hòa 14. B trên trung bình hoán vị nhưng bằng đúng phân vị 95 và p = 0,102 > 0,05, vẫn dưới nền 80,0%.
- Mẫu và nền khác nhau: J0106 người rất nổi tiếng, nền 63,6%; J0119 nhiều diễn viên, câu Q1 lãnh đạo toàn 0 kéo nền gộp lên 80,0%. Phân tích phụ bỏ Q1 hậu nghiệm của J0119: A 55/96 = 57,3%, B 58/96 = 60,4%, nền bỏ Q1 là 75% — vẫn không vượt nền, và khoảng cách A–B thu hẹp còn 3 nhận định.
- Rubric và quy ước khác nhau: số câu 4 so 5, mốc can năm dương lịch so Lập Xuân, bàn và quy tắc điểm không cùng một phép đo lặp lại nguyên trạng. File so sánh của chính J0119 kết luận thứ hạng đảo, cả hai dưới nền, không có bằng chứng ổn định cho phép nào và không so trực tiếp tỷ lệ thô vì nền khác do thành phần mẫu (`runs/muse03/J0119/SO_SANH_J0106.md`).
- Gộp thô hai job cũng không phân xử được: cộng tử/mẫu cho A 110/208 = 52,9%, B 114/208 = 54,8%; bỏ Q1 của J0119 thì A 100/184 = 54,3%, B 98/184 = 53,3% — thứ hạng lại đảo theo cách gộp, trong khi nền, câu hỏi và quy ước mốc năm của hai job khác nhau nên phép gộp thô này không có giá trị kết luận, chỉ cho thấy kết quả nhạy với lựa chọn phân tích.
- Không file nào kiểm định trực tiếp hiệu A−B theo cặp trên cùng người/cùng câu, nên không khẳng định được phép này hơn phép kia một cách có ý nghĩa. Chênh lệch quan sát chỉ là 5 và 9 nhận định; đổi kết quả vài nhận định là đảo thứ hạng.

## Các bộ ca thật Kỳ Môn khác

- J0082 (muse01): 22 sự kiện, bàn sự kiện chủ/khách, cung khách thiên bàn can giờ, cung chủ địa bàn can ngày; trúng 11/16 ca đoán được = 68,8%, nền 63,6% (`runs/muse01/J0082/TY_LE.md`). Can ngày ở đây là vai chủ trong bàn sự kiện, không phải nhánh cung mệnh can ngày, và không có nhánh can năm để so.
- J0112 (muse04) và J0122 (muse04): tách cách định cục sách bổ so siêu thần tiếp khí, AUC lần lượt 0,599/0,480 (40 bàn) và 0,527/0,473 (80 bàn), không tách can năm/can ngày (`runs/muse04/J0112/TY_LE.md`, `runs/muse04/J0122/TY_LE.md`).

## Cần gì để ca thật phân xử được

Một phép thử đăng ký trước trên cùng một mẫu, cùng rubric và cùng bốn quy ước phụ (Giáp tuần năm, thiên bàn, ký Khôn, mốc Lập Xuân) cho cả hai nhánh, chỉ khác can mệnh; mẫu đủ lớn để hiệu A−B theo cặp có lực thống kê, có ca Giáp và ca sinh trong cửa sổ Tết–Lập Xuân, câu hỏi có nền gần 50% thay vì câu nền 90–100%, và tiêu chí chốt trước gồm cả vượt nền lẫn kiểm định hiệu hai nhánh. Trước khi có phép thử như vậy, ca thật hiện có chỉ nói được một điều: chưa phép nào vượt nền.
