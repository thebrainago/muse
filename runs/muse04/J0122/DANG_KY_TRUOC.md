# DANG_KY_TRUOC — J0122 (trước khi tính điểm)

Mẫu: 40 sự kiện thảm họa/tai nạn/biến cố công khai có giờ, khác 20 sự kiện J0112; mỗi sự kiện 1 đối chứng cùng nơi cùng giờ địa phương lệch 30-300 ngày theo seed 20261216. Tổng 80 thời điểm.
Rubric giữ nguyên J0112: điểm hung cơ học cộng 1 cho mỗi cung có cửa Tử/Thương/Kinh hội thần Bạch Hổ/Đằng Xà/Huyền Vũ; cộng 1 nếu thiên bàn Canh ở cung cửa hung; cộng 1 nếu Thiên Bồng ở cung Tử/Thương. Không sửa thang sau mở nhãn.
Hai cách định cục: sách bổ (nguyên theo chi ngày, cục theo tiết khí hiện hành) và siêu thần tiếp khí xấp xỉ như J0112 (chu kỳ nguyên 15 ngày liên tục, ghi rõ xấp xỉ, không nhuận cục đầy đủ).
Chấm mù mã: điểm tính theo mã xáo trộn, DIEM_TRUOC.csv không cột nhãn, push trước khi ghép nhãn.
Thống kê: AUC sự kiện đối chứng từng cách, chênh trung bình, hoán vị nhãn 10000 lần seed 20261216, p=(số lần >= quan sát +1)/10001, bảng ngưỡng. Nền AUC 0,5.
Vượt nền chỉ khi AUC >0,5 và p<0,05 ở cách đã đăng ký; gộp J0112 chỉ phân tích phụ.
