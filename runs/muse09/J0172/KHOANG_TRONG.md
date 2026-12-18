# KHOANG_TRONG — Giới hạn và việc còn thiếu (J0172)

1. **Chưa có dữ liệu thật.** Lần chạy này dùng DU_LIEU_MO_PHONG null thuần
   (nhãn độc lập với luật). Không kết luận nào về hiệu lực thật của 15 luật
   được rút ra. Cần bộ ca nhân vật công khai có giờ sinh tin cậy (ví dụ
   Astro-Databank hạng AA/A, Wikipedia/Wikidata) với nhãn khách quan và URL
   nguồn từng ca; nhãn "giàu/quyền/trắc trở" cần định nghĩa thao tác khách
   quan định sẵn, tránh nhãn hồi cứu thiên lệch.
2. **Đại vận chưa mô hình hóa.** MP15 mới vận hành hóa lưu niên tại
   `event_year`; chiều thuận/nghịch đại vận theo giới tính + âm dương năm,
   tuổi khởi vận và cửa sổ ứng kỳ chưa có. Nhãn sự kiện thật cần mốc thời
   gian sự kiện có nguồn.
3. **Vận hành hóa còn thô.** Vượng suy là proxy thông căn/lộc; hợp hóa không
   xét điều kiện thành hóa (mùa, căn khí, tranh hợp); Ngọ–Mùi lục hợp lấy
   Thổ (trường phái khác lấy Hỏa); xuyên trùng lục hại cổ điển nên chưa tách
   hai khái niệm; hình/hại mới vào đặc trưng, chưa vào luật nào ngoài xuyên.
4. **Thiên văn rút gọn.** Kinh độ Mặt Trời Meeus độ chính xác thấp, sai số
   điển hình ~0,01° (~15 phút quanh tiết khí); ca sinh sát biên tiết khí có
   thể lệch trụ năm/tháng. Chưa hiệu chỉnh giờ Mặt Trời thật theo kinh độ,
   chưa xử lý DST/lịch sử múi giờ.
5. **Thống kê.** Phân tầng train/test theo tổng nhãn (proxy), chưa phân tầng
   từng cột; bootstrap percentile (chưa BCa); cổng precision ≥ 0,70 là ngưỡng
   định sẵn của đề, rất gắt khi nền thấp — nên đọc kèm lift/odds ratio/
   Cohen's h thay vì chỉ đạt/trượt. 15 luật tương quan nhau (cùng tứ trụ)
   nên BH là hiệu chỉnh bảo thủ gần đúng, không phải kiểm soát chính xác.
6. **Văn bản cổ chưa đối chiếu nguyên văn.** NGUON.md chỉ nêu thư mục nguồn
   công khai; chưa trích dẫn câu nào. Nâng cấp cần đối chiếu từng trích dẫn
   với bản văn cụ thể kèm URL/mục, mỗi đoạn ≤ 100 chữ.
7. **Chưa có kiểm chứng ngoài mẫu theo thời gian/khu vực**, chưa phân tích
   độ nhạy theo định nghĩa luật thay thế (mọi biến thể phải đăng ký trước
   riêng, không chọn biến thể theo kết quả).
8. **Coverage lệch mạnh giữa các luật** (xem KET_QUA.csv): vài luật định nghĩa
   rộng bắn ở đa số ca nên precision khó tách khỏi nền; vài luật hiếm (ví dụ
   hợp thương quan–thất sát) khó đạt n_fired ≥ 15 trên test cỡ vừa. Đây là
   thông tin thiết kế cho lần thu dữ liệu thật (cỡ mẫu cần thiết theo luật),
   không phải kết luận về luật.
