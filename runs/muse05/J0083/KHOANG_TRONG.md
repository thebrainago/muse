# KHOANG_TRONG — Thiếu giờ, mâu thuẫn nguồn và giới hạn phương pháp J0083

## 1. Giờ sự kiện mơ hồ hoặc là giờ đại diện, không phải giờ “xảy ra”

| Ca | Vấn đề giờ | Hệ quả |
|---|---|---|
| E13 Bhopal 1984 | Lập bàn 00:05 giờ báo động; rò rỉ bắt đầu đêm 2/12, thời điểm bắt đầu chính xác tranh cãi | Đổi giờ trong đêm có thể đổi thời trụ, cục và điểm; ca này chỉ có Canh lâm thời can (+1) nên rất nhạy với giờ chọn |
| E27 Yagi 2024 | Giờ đổ bộ Quảng Ninh ghi “khoảng” 13:00; thiệt hại chết người chủ yếu do lũ/sạt lở sau đó, nhiều nơi nhiều giờ khác nhau | Bàn giờ đổ bộ không đại diện cho toàn bộ quá trình gây chết; kết quả chấm trúng có thể là may mắn của giờ đại diện |
| E21 Lehman 2008 | 01:45 là giờ nộp đơn phá sản, một mốc pháp lý trong chuỗi khủng hoảng nhiều tháng | Không có “giờ sự kiện” tự nhiên; Kinh môn ứng tài chính nhưng câu hỏi nhân mạng vốn không hợp miền |
| E03 Titanic 1912 | 02:20 giờ tàu, múi giờ tàu không trùng chuẩn hiện đại; va băng và chìm cách nhau hơn 2 giờ | Chọn giờ va chạm thay giờ chìm sẽ cho bàn khác; đề giữ một mốc và ghi rõ “giờ tàu” |
| E28 MH370 2014 | 01:21 là giờ liên lạc cuối, giờ tai nạn thật không biết | Bàn không thể nghiệm đúng sự kiện; điểm −1 trượt có thể do sai mốc chứ không chỉ sai rubric |
| E15 Thứ Hai đen tối 1987 | 09:30 giờ mở cửa thị trường, sụp đổ diễn ra cả ngày | Mốc đại diện hành chính, tương tự Lehman |

## 2. Mâu thuẫn/độ không chắc của kết quả thật

- Số người chết nhiều ca là ước tính chênh nhau lớn giữa nguồn (Haiti E22 “hàng trăm nghìn” theo chính phủ; Đường Sơn E09 số chính thức khoảng 242.000; Kantō E05 khoảng 105.000). Ngưỡng ≥100 ít nhạy với sai số này, nhưng mọi phân tích mức độ đều nhạy.
- Chernobyl E14 và Three Mile Island E11 xếp “không lớn” theo chết trực tiếp <100; nếu tính tử vong dài hạn do nhiễm xạ, phân loại có thể đổi và điểm chấm đổi theo. Rubric chỉ đo chết trực tiếp theo nguồn đã ghi.
- Challenger E16 (7 người) và Mount St. Helens E12 (57 người) nằm dưới ngưỡng dù là thảm họa nổi tiếng; ngưỡng 100 là lựa chọn của đề, không phải ranh giới tự nhiên.
- Thứ tự ngày trong CA.md có chỗ không niên đại (E16 Challenger 1986 xếp sau E15 năm 1987); không ảnh hưởng chấm điểm nhưng cho thấy khâu biên tập cần rà soát.

## 3. Chỉ một cách định cục

- Toàn bộ 28 ca dùng sách bổ pháp (chaibu), chuyển bàn, Trực Phù theo thời can, Trực Sử theo thời chi, code Python tự viết với lunar_python cho can chi/tiết khí.
- Chưa chạy song song siêu thần tiếp khí/trí nhuận, chưa thử phi bàn, chưa thử dụng thần khác hay rubric trọng số khác trên cùng mẫu theo cách ghi trước. Vì vậy kết luận “không vượt nền” áp cho **rubric và cách định cục này**, không tự động bác bỏ mọi trường phái Kỳ Môn — nhưng cũng không cho phép khẳng định trường phái khác sẽ đúng nếu chưa chấm mù.
- Code và dữ liệu ở raw/ (qimen.py, events.py, score.py, scored.json) để tái lập; chưa có kiểm chứng độc lập thứ hai về thuật toán định cục, sai số tiết khí/múi giờ lịch sử (giờ địa phương trước chuẩn hóa, giờ mùa hè) có thể lật một số bàn gần ranh giới thời thần.

## 4. Thiên lệch chọn mẫu

- Mẫu chọn sẵn 28 sự kiện nổi tiếng, 21/28 thiệt hại ≥100 người chết (nền 75%). Không có ca “ngày bình thường không xảy ra gì”, không có sự kiện nhỏ vô danh, không lấy mẫu ngẫu nhiên theo thời gian/địa điểm. Trong mẫu như vậy, luôn đoán “lớn” đã đúng 75% và mọi dấu hung/cát đều dễ “ứng” hậu nghiệm.
- Trộn miền sự kiện: động đất, bão, tai nạn công nghiệp/hàng không/hàng hải, hạt nhân, tài chính. Một rubric duy nhất cho mọi miền che mất khả năng (nếu có) ở từng miền, đồng thời tạo ca lạc miền như Lehman/Thứ Hai đen tối với câu hỏi nhân mạng.
- Ca nổi tiếng dễ có giờ ghi lại; sự kiện thiếu giờ bị loại từ đầu, làm mẫu lệch về thời hiện đại và nước có hồ sơ tốt.

## 5. Không mù

- Người lập bàn biết sự kiện lịch sử và kết quả; rubric cơ học cố định ghi trước khi chấm giúp giảm, nhưng không xóa, thiên lệch ở khâu chọn ca, chọn giờ đại diện, chọn dụng thần và chọn ngưỡng ≥2/≥100.
- Giải thích “vì sao khác” trong BANG_BIEN_THE.md là hậu nghiệm: đảng thế (mật độ dân, vật liệu, cảnh báo) giải thích tốt sau khi biết kết quả, chưa được biến thành biến dự đoán ghi trước.
- Muốn kiểm chứng thật cần: danh sách ca và giờ chốt trước, người chấm mù với kết quả, rubric và cách định cục đăng ký trước, mẫu có ca đối chứng không thảm họa, và so với nền theo đúng tỷ lệ mẫu.

## 6. Khoảng trống dữ liệu nên bổ sung ở đề sau

1. Ca đối chứng: cùng loại sự kiện nhưng thiệt hại nhỏ/không chết, và ngày giờ ngẫu nhiên không sự kiện.
2. Hai cách định cục chạy song song trên cùng ca, chấm mù độc lập.
3. Biến đảng thế ghi trước: mật độ dân vùng ảnh hưởng, cảnh báo/sơ tán có hay không, vật liệu/kết cấu, miền sự kiện — để kiểm tra tượng + đảng thế có vượt nền không.
4. Độ nhạy giờ: lập bàn ±1 thời thần cho ca giờ mơ hồ (Bhopal, Yagi, Titanic, MH370) và báo cáo điểm dao động.
5. Nguồn số người chết chuẩn hóa một hệ (ví dụ EM-DAT) thay vì từng trang sự kiện riêng lẻ.
