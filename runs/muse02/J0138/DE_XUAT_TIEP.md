# J0138 — DE_XUAT_TIEP (ba phép kiểm tiếp theo, chưa chạy)

J0138 kết luận cổng G1 chưa đạt ở mọi môn. File này đề xuất ba phép kiểm cụ thể lấp đúng các khoảng trống mà `BANG_G1.md` đã chỉ ra. Không phép kiểm nào được chạy trong J0138; mỗi phép kiểm cần một đề riêng, đăng ký trước bằng commit trước khi chọn mẫu chi tiết, và chỉ bắt đầu khi chủ việc giao.

## Đề xuất 1 — Manh Phái: kiểm chứng khẳng định U2

**Khoảng trống cần lấp.** U2 là thành phần duy nhất đạt tối thiểu G1 ở cấp dòng (J0132: 11/30 = 36,7% so nền chéo 22,8%, p = 0,0390), nhưng mất ý nghĩa khi loại biến cố biên giới và phụ thuộc cửa sổ trung vị ba nhóm. Câu hỏi còn mở không phải U2 có hướng tín hiệu hay không — hai mẫu độc lập cùng chiều và mẫu gộp đạt p = 0,0010 — mà là tín hiệu có đứng vững dưới định nghĩa biến cố chặt và quy trình dự đoán đóng băng hay không.

**Thiết kế.**

- **Mẫu**: người đã mất ít nổi tiếng từ các khung danh sách công khai đã kiểm tra đủ điều kiện, loại trừ toàn bộ người của J0084, J0107, J0117, J0132 và các bộ trước. Cỡ mẫu **n = 100 hoặc n = 120 đang chờ quyết định của chủ việc**; J0138 không tự chọn. Cơ sở cỡ mẫu: hiệu ứng gộp sau khi loại biên giới là 24,6% so nền 13,6%; mô phỏng hoán vị cho lực khoảng 0,64–0,67 ở n = 60, khoảng 0,88–0,90 ở n = 100 và khoảng 0,90–0,92 ở n = 120, nên n = 60 không đủ cho một phép kiểm khẳng định có vai trò đóng hướng.
- **Quy tắc đóng băng**: quy tắc chọn cửa sổ U2 nguyên văn của J0117/J0132, không sửa. Định nghĩa biến cố chặt chốt trong đăng ký: mất cha/mẹ chỉ tính khi người trong mẫu dưới 50 tuổi; bệnh/chấn thương cần chứng cứ mức nặng độc lập với lời kể của chính người đó; mất vị trí cần quyết định chính thức hoặc mất nguồn thu chính ít nhất một năm có tài liệu; cái chết của chính người trong mẫu không tính là biến cố chính.
- **Dự đoán**: tiêu chí chính là cửa sổ trung vị ba nhóm luận mù như J0132, để phép kiểm là lặp lại đúng quy trình đã đạt; đồng thời một thuật toán luận duy nhất đóng băng được chấm như tiêu chí phụ để biết tín hiệu có sống sót khi bỏ đồng thuận hay không. Nhận định đóng băng và push trước khi mở bất kỳ tiểu sử nào; người chấm biến cố độc lập với người luận.
- **Tiêu chí và vùng quyết định**: đạt khi tỷ lệ trúng trên danh mục biến cố chặt cao hơn nền chéo và p hoán vị < 0,05, đồng thời dịch cửa sổ ±2 năm không phá ý nghĩa ở cả hai chiều và ít nhất một khung mẫu có hướng dương. Không đạt thì đóng hướng U2/G1 này, không thêm mẫu cứu. Vùng xám p trong [0,05, 0,10) kèm khoảng cách nền từ 8 điểm chỉ cho phép gộp ba mẫu đã đăng ký sẵn trong cùng đăng ký, không mở phân tích mới.
- **Hệ quả**: đạt → U2 được khẳng định ở độ phân giải thập niên và Manh Phái có thành phần đầu tiên qua cổng ở mức khẳng định; không đạt → kết luận U2 là tín hiệu không bền và cổng G1 của Manh Phái đóng ở trạng thái chưa đạt cho tới khi có quy tắc mới sinh từ kho sách chứ không từ kết quả đã thấy.

## Đề xuất 2 — Kỳ Môn: kiểm chứng phân biệt sự kiện/đối chứng bằng sách bổ ở quy mô lớn

**Khoảng trống cần lấp.** Sách bổ là hướng Kỳ Môn duy nhất từng cho AUC trên 0,50 (J0112: 0,599), nhưng phép kiểm chặt hơn J0122 thu hẹp nó về 0,527. Hai kết quả này không phân biệt được giữa hiệu ứng thật rất nhỏ và nhiễu. Siêu thần tiếp khí ở cả hai bộ đều quanh 0,50 nên không đưa vào tiêu chí chính.

**Thiết kế.**

- **Mẫu**: sự kiện có giờ xảy ra chắc chắn từ nguồn độc lập — loại hẳn ca phải gán giờ thay thế như 14/22 ca giờ Ngọ của J0082 — ghép với đối chứng cùng loại thời điểm, cùng khung thời gian và khu vực. Cỡ mẫu tối thiểu 250 sự kiện + 250 đối chứng; với AUC thật 0,55, cỡ này cho lực khoảng 0,65–0,70, và 400 + 400 cho lực khoảng 0,75–0,80. Dưới 250 cặp thì không chạy, vì kết quả sẽ lại rơi vào vùng không phân biệt được như J0112/J0122.
- **Quy tắc đóng băng**: rubric điểm hung sách bổ của J0112/J0122 giữ nguyên, gồm cách định cục, Trực Phù/Trực Sử và thang điểm từng bàn; ngưỡng và cách tính AUC ghi trong đăng ký. Siêu thần chỉ báo cáo phụ.
- **Mù**: người lập bàn và chấm điểm chỉ nhận mã mù và thời điểm, không nhận nhãn sự kiện/đối chứng; điểm đóng băng và push trước khi ghép nhãn, như J0122 đã làm.
- **Tiêu chí và vùng quyết định**: tiêu chí chính là AUC sách bổ > 0,50 với p hoán vị nhãn < 0,05. Kèm ngưỡng vô ích chốt trước: nếu AUC < 0,55 thì kết luận rubric hiện tại không có khả năng phân biệt dùng được, bất kể p, và hướng sự kiện/đối chứng Kỳ Môn đóng lại cho tới khi có rubric mới suy ra từ kho sách trên mẫu suy ra độc lập.
- **Hệ quả**: đạt cả hai ngưỡng → Kỳ Môn có thành phần phân biệt đầu tiên qua chuẩn G1 ở dạng sự kiện; trượt ngưỡng vô ích → dừng đầu tư vào rubric điểm hung hiện tại và chuyển nguồn lực sang mệnh đề Kỳ Môn dạng khác phải đăng ký lại từ đầu.

## Đề xuất 3 — Vedic: lặp lại mệnh đề thọ trên 70 như tiêu chí chính duy nhất

**Khoảng trống cần lấp.** Trong J0111, Q2 thọ trên 70 là câu duy nhất vượt nền của chính nó ở mức danh nghĩa: 15/22 = 68,2% so nền đa số 54,5%, trong khi tiêu chí gộp năm câu không đạt (53/114 = 46,5% so nền 57,9%). Một thành phần chọn sau khi thấy kết quả không phải bằng chứng; nó chỉ đáng một phép lặp lại riêng với vai trò tiêu chí chính, và hiệu ứng kỳ vọng phải tính co lại so với 68,2% vì con số đó là giá trị lớn nhất trong năm câu.

**Thiết kế.**

- **Mẫu**: 100 người đã mất có giờ sinh mức tin cậy cao (giấy tờ gốc hoặc Astro-Databank AA/A), không trùng J0086, J0109, J0111, J0121, J0136. Với hiệu ứng co lại khoảng 62–65% so nền khoảng 55%, n = 100 cho lực khoảng 0,70–0,83; n = 60 không đủ.
- **Quy tắc đóng băng**: quy tắc dự đoán thọ trên 70 của J0111 giữ nguyên văn, gồm ayanamsa Lahiri, cách tính bhava và điều kiện Saturn/Jupiter/chủ nhà 8; không thêm dasha, varga hay điều chỉnh theo ca. Mệnh đề duy nhất là thọ trên 70; bốn câu còn lại của J0111 không chạy lại để tránh chọn hậu nghiệm lần nữa.
- **Mù**: dự đoán sinh bằng script từ dữ kiện sinh đã ẩn danh, đóng băng trước khi tra tuổi mất; người tra tuổi mất độc lập và không thấy dự đoán.
- **Tiêu chí**: tỷ lệ trúng cao hơn nền đa số của mẫu và p hoán vị < 0,05. Báo cáo kèm phân tầng theo độ nhạy Lagna khi giờ sinh lệch 30 phút như J0109 đã làm, nhưng phân tầng chỉ là phụ và không cứu tiêu chí chính.
- **Hệ quả**: đạt → Vedic có mệnh đề nhị phân đầu tiên qua chuẩn G1 và một hướng kiểm tiếp theo về tuổi thọ; không đạt → đóng hướng câu nhị phân cơ học theo bhava, và mọi phép kiểm Vedic sau đó phải bắt đầu từ một quy tắc ứng kỳ đóng băng mới chứ không quay lại chọn câu tốt nhất trong các bộ đã thất bại.

## Thứ tự ưu tiên

Đề xuất 1 đứng trước vì nó quyết định thành phần duy nhất đang ở trạng thái đạt tối thiểu: một phép kiểm khẳng định đạt sẽ thay đổi kết luận G1 của Manh Phái, một phép kiểm không đạt sẽ đóng hướng đó một cách sạch. Đề xuất 3 đứng thứ hai vì cỡ mẫu khả thi và quy tắc đã có sẵn. Đề xuất 2 chỉ nên chạy khi nguồn sự kiện có giờ chắc chắn đủ lớn; nếu không đủ 250 cặp, hoãn thay vì chạy một phép kiểm yếu nữa.
