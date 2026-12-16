# J0138 — THEO_MON (cổng G1 theo từng môn)

## Tiêu chí và cách đọc của J0138

Đề J0138 định cổng G1 như sau: mỗi môn cần ít nhất một bộ ca thật từ 20 ca trở lên, có suy luận, dự đoán được ghi trước khi xem đời thật, và tỷ lệ trúng được so với tỷ lệ đoán mò/tỷ lệ nền. J0138 áp dụng tiêu chí này ở hai mức và ghi rõ cả hai:

- **Mức bộ/thành phần**: một bộ chỉ tính là bằng chứng dương khi đồng thời có từ 20 ca, dự đoán ghi và đóng băng trước khi đối chiếu kết cục, có tỷ lệ nền, và kết quả chính vượt nền thống kê — tức tỷ lệ trúng cao hơn nền tương ứng **và** p hoán vị < 0,05. Tỷ lệ cao hơn nền mà p ≥ 0,05 là vượt nền danh nghĩa, không tính.
- **Mức môn**: một môn chỉ kết luận đạt G1 khi có ít nhất một bộ đạt mức trên ở tiêu chí chính đã đăng ký và kết quả đó đủ bền để đứng vững như bằng chứng của môn, không bị vô hiệu bởi thiết kế hồi tố, mẫu dưới ngưỡng, hay độ mong manh mà chính file nguồn đã ghi. Một thành phần hẹp đạt hình thức được báo cáo là bằng chứng cấp thành phần, không tự động nâng thành G1 toàn môn.

Mọi con số dưới đây lấy từ `BANG_G1.csv`/`BANG_G1.md`, tính lại từ file chi tiết của job gốc; đường dẫn nguồn của từng số nằm trong CSV.

## Manh Phái (Tử Bình): chưa đạt G1 toàn môn; một thành phần đạt tối thiểu

Mười bộ đầu vào: J0084, J0085, J0107, J0108, J0113, J0117, J0118, J0123, J0124, J0132. J0124 được J0137 xếp là Tử Bình đảng thế và J0138 xếp vào Manh Phái/Tử Bình, ghi rõ ở đây để không lẫn với môn khác.

**Mẫu từ 20 ca.** Bảy bộ đạt ngưỡng: J0107 (24 người), J0113 (24), J0117 (27), J0118 (112), J0123 (24), J0124 (24 người, 155 đại vận), J0132 (30). Ba bộ không đạt: J0084 (15 người), J0085 (17 người trong mẫu nhưng chỉ 9 người có chấm số đồng nhất ở dạng gốc), nhóm đối chứng của J0108 (12 người).

**Dự đoán trước kết cục.** J0084 luận mù và đóng băng nhận định trước khi chấm, nhưng mệnh đề do người luận tự chọn theo từng lá số và mẫu chỉ 15 người. J0107 đóng băng nhận định mù kèm SHA-256 trước đối chiếu. J0117 và J0132 có đăng ký trước bằng commit riêng và nhận định đóng băng trước khi mở tiểu sử. J0118 đóng băng công thức chỉ số trước khi gộp kết cục, nhưng một phần kết cục đã biết từ các đề trước nên mù chỉ ở mức công thức. J0123 và J0124 có đăng ký trước nhưng mù một phần. J0113 có SHA-256 của nhận định nhưng người lập rubric biết tiểu sử. J0085 hồi tố hoàn toàn.

**Vượt nền thống kê.** Chỉ một tiêu chí chính đạt: U2 của J0132, 11/30 = 36,7% so nền chéo 22,8%, p = 0,0390 theo phép hoán vị đã đăng ký. Mọi tiêu chí chính còn lại đều không đạt:

- Câu nhị phân cố định: J0107 đạt 103/191 = 53,9% so nền 72,3% (p = 0,4451), không câu nào trong Q1–Q8 vượt nền của chính nó. J0113 đạt 51/96 = 53,1% so nền 61,5% (p = 0,125). Nhóm đối chứng J0108 đạt 57/95 = 60,0% so nền 78,9%.
- Cửa sổ ứng kỳ gộp: J0117 gộp U1–U4 đạt 20/92 = 21,7% so nền chéo 15,8% nhưng p = 0,0549 ở phép hoán vị gốc và 0,0759 khi tính lại, nên tiêu chí chính không đạt. J0123 gộp cửa sổ hôn nhân/lục thân đạt 14/94 = 14,9% so nền chéo 15,9% (p = 0,6721).
- Đảng thế định lượng: J0118 không giả thuyết nào trong ba giả thuyết vượt nền (H1 55,4% so nền 80,4%; H2 51,8% so nền 65,2%; H3 53,6% so nền 71,4%). J0124 chỉ số đảng thế theo đại vận đạt 84/155 = 54,2% so nền vận thuận 61,9% (p = 0,2711). Công thức đảng thế tĩnh v1 và ngưỡng đại vận hiện tại không dùng được cho kết luận quan/tài/thọ từng lá số.
- Chấm lại: J0108 chấm lại J0084 thành mệnh đề nhị phân cho 49/74 = 66,2% (p = 0,001), tập trung ở mệnh đề ứng kỳ 25/30 = 83,3%. Đây là tín hiệu sinh giả thuyết, không phải bằng chứng G1: mẫu 15 người, ánh xạ nhị phân làm sau khi kết cục đã biết, và mệnh đề phi ứng kỳ chỉ đạt 24/44 = 54,5% (p = 0,22).

**Kết luận Manh Phái: chưa đạt G1 toàn môn.** U2 là thành phần duy nhất có kết quả tiền cứu vượt nền ở tiêu chí chính đã đăng ký, và nó lặp lại theo cùng chiều ở hai mẫu độc lập. Nhưng bộ đạt duy nhất, J0132, mất ý nghĩa khi loại biến cố biên giới (7/30 = 23,3%, p = 0,2268), không nhóm luận đơn lẻ nào đạt ý nghĩa, dịch cửa sổ +2 năm làm p thành 0,1249–0,1409, và p chính xác cao nằm sát ngưỡng 0,05. Trong khi đó mọi thành phần Manh Phái khác đã kiểm — tuổi mất U1, đỉnh nghề U4, câu cố định, chỉ số đảng thế tĩnh và theo đại vận, cửa sổ hôn nhân/lục thân — đều không vượt nền. Một thành phần mong manh chưa đủ để tuyên bố môn đạt G1; nó đủ để biện minh cho một phép kiểm chứng khẳng định lớn hơn, trình bày ở `DE_XUAT_TIEP.md` và `U2_DANH_GIA.md`.

## Kỳ Môn: chưa đạt

Sáu bộ đầu vào: J0082, J0083, J0106, J0112, J0119, J0122.

**Mẫu từ 20 ca.** Cả sáu bộ đạt ngưỡng số ca: J0082 (22 sự kiện), J0083 (28 sự kiện), J0106 (22 người), J0112 (20 sự kiện + 20 đối chứng), J0119 (24 người), J0122 (40 sự kiện + 40 đối chứng).

**Dự đoán trước kết cục.** J0119 và J0122 có đăng ký trước và nhận định/điểm đóng băng trước đối chiếu; J0122 chấm điểm mù mã trước khi ghép nhãn sự kiện/đối chứng. J0112 chấm điểm cơ học mù mã nhưng không có file đăng ký trước riêng. J0106 ghi hash nhận định trước bước đối chiếu trong code nhưng tiểu sử công khai đã biết, nên là hồi tố có kiểm soát một phần. J0082 và J0083 là hồi tố: quy tắc/rubric cố định trước khi chấm nhưng người lập bàn biết sự kiện lịch sử, và J0082 phải gán giờ Ngọ cho 14/22 ca thiếu giờ chắc chắn.

**Vượt nền thống kê.** Không bộ nào đạt:

- J0082: 11/16 ca đoán được = 68,8% so nền khách thắng 63,6%, p tính lại 0,2942; 6 ca hòa điểm không đoán bị loại khỏi mẫu số, và thiết kế hồi tố không mù.
- J0083: ngưỡng chính ≥2 đạt 11/28 = 39,3% so nền luôn đoán thiệt hại lớn 75,0%; mọi ngưỡng đều dưới nền.
- J0106: nhánh can năm 51,1% và nhánh can ngày 45,5%, cùng so nền 63,6%.
- J0119: nhánh can năm 54,2% (p = 0,6848), nhánh can ngày 61,7% so nền gộp 80,0% (p = 0,0943). Nhánh can ngày là kết quả Kỳ Môn gần ngưỡng nhất, nhưng vẫn dưới nền đa số và p trên 0,05; nền Q1 bằng 100% vì mẫu diễn viên không có lãnh đạo quốc gia nào là giới hạn thiết kế đã ghi trong file gốc.
- Sự kiện/đối chứng: J0112 sách bổ AUC 0,599 (p tính lại 0,1383; p gốc 0,177) là hướng yếu không ý nghĩa; J0122 với mẫu gấp đôi và đăng ký trước cho sách bổ AUC 0,527 (p tính lại 0,3512; p gốc 0,456). Hướng yếu của J0112 thu hẹp về nền khi mẫu lớn hơn và mù chặt hơn — đúng mẫu hình của nhiễu. Siêu thần tiếp khí ở cả hai bộ đều quanh hoặc dưới 0,50.

**Kết luận Kỳ Môn: chưa đạt.** Không có bộ nào vượt nền thống kê, và bộ chặt nhất về thiết kế, J0122, cho kết quả gần như đúng nền. Bằng chứng hiện có không ủng hộ khả năng phân biệt của rubric điểm hung hiện tại; một phép kiểm tiếp theo chỉ đáng làm ở quy mô lớn với sự kiện có giờ chắc chắn, như đề xuất ở `DE_XUAT_TIEP.md`.

## Vedic: chưa đạt

Năm bộ đầu vào: J0086, J0109, J0111, J0121, J0136.

**Mẫu từ 20 ca.** J0109 (24 người), J0111 (23 người), J0121 (24 người), J0136 (30 người) đạt ngưỡng; J0086 chỉ 15 người và hồi tố.

**Dự đoán trước kết cục.** J0121 và J0136 có đăng ký trước bằng commit và nhận định đóng băng trước đối chiếu, mù một phần. J0109 ghi hash nhận định trước bước chấm trong script nhưng người luận biết nhân vật nổi tiếng. J0111 chấm lại cơ học với quy tắc đóng băng, gồm 15 ca cũ của J0086 và 8 ca mới. J0086 viết nhận định khi đã biết biến cố, không nền.

**Vượt nền thống kê.** Không bộ nào đạt:

- J0109: 59/120 = 49,2% so nền 71,7%; không câu nào vượt nền của chính nó.
- J0111: 53/114 = 46,5% so nền 57,9% (p tính lại 0,6997). Chỉ Q2 thọ trên 70 vượt nền của chính nó ở mức danh nghĩa (15/22 = 68,2% so nền 54,5%), trong một phép thử mà tiêu chí gộp không đạt.
- J0121: cửa sổ dasha gộp 12/89 = 13,5% so nền chéo 16,7% (p = 0,897). V1 cưới cao hơn nền cửa sổ lý thuyết đều (29,4% so 17,9%) nhưng thấp hơn nền chéo thực của chính nó (31,2% khi tính lại theo cùng cách ghép chéo), nên không phải vượt nền theo chuẩn của đề. V4 tuổi mất là mệnh đề yếu nhất: 8,3% so nền lý thuyết 24,4%.
- J0136: gộp V1–V4 đạt 61/120 = 50,8% so nền 75,0% (p = 0,892); không mệnh đề nào vượt nền của chính nó, và V3 biến cố 30–60 chỉ đạt 20,0% so nền 90,0%.
- J0086 gốc: khớp hẳn 58/75 = 77,3% không có nền và hồi tố; khi J0111 chấm lại cơ học, tỷ lệ rơi xuống dưới nền. Đây là minh chứng rõ nhất trong toàn bộ đầu vào rằng tỷ lệ hồi tố cao không dự báo được tỷ lệ tiền cứu.

**Kết luận Vedic: chưa đạt.** Bốn bộ có nền đều không vượt nền, ở ba dạng mệnh đề khác nhau (câu nhị phân theo bhava, cửa sổ dasha, mệnh đề Chandra không Lagna). Kết quả này bác bỏ các quy tắc cơ học rút gọn đã đăng ký, không tự nó bác bỏ mọi cách luận Vedic đầy đủ hơn; nhưng cách luận đầy đủ hơn chỉ có thể bước vào G1 khi được viết thành quy trình đóng băng và chấm mù trên mẫu mới.

## Chiêm tinh Tây phương: chưa đạt — không có bộ đủ điều kiện trong đầu vào

Trong 21 bộ đầu vào của J0138 không có bộ ca thật chiêm tinh Tây phương nào. J0138 không suy đoán thay cho dữ liệu vắng mặt: kết luận đúng phạm vi là môn này chưa có bằng chứng đạt G1 trong kho đầu vào được giao, không phải đã bị kiểm chứng và thất bại.

## Kết luận cổng G1

**Cổng G1 chưa đạt ở cấp toàn hệ và ở từng môn.** Manh Phái có một thành phần tiền cứu đạt tối thiểu ở cấp dòng — U2 của J0132 — nhưng thành phần đó mong manh và mọi thành phần còn lại của môn đều không vượt nền, nên G1 toàn môn chưa đạt. Kỳ Môn và Vedic không có bộ nào vượt nền thống kê. Chiêm tinh Tây phương không có bộ đầu vào.

Đọc đúng phạm vi: các phép thử trong kho đầu vào kiểm chứng những quy tắc đã được viết thành quy trình chấm được — rubric cơ học, cửa sổ cố định, chỉ số định lượng, và một quy tắc ứng kỳ theo đại vận. Việc chúng không vượt nền, trừ U2 ở mức mong manh, là kết luận về các quy trình đó trên các mẫu đó. Nó không cho phép tuyên bố ngược lại rằng một cách luận chưa đăng ký sẽ vượt nền; cách luận như vậy phải tự bước vào cùng chuẩn: đăng ký trước, đóng băng, chấm mù, so nền, và chấp nhận kết luận khi không đạt.
