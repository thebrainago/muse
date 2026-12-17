# KHOANG_TRONG — các điểm chưa chắc, khác phái, chưa kiểm chứng (J0155)

## Âm lịch VN (UTC+7) vs TQ (UTC+8)
- Engine dùng `lunardate` (TQ/UTC+8) làm nền + hiệu chỉnh cửa sổ 1985 và ngày mùng 1 Tết của các năm 1968, 1969, 2007, 2030, 2053. **Chưa xử lý**: (a) các ngày còn lại trong tháng giêng của các năm Tết lệch 1 ngày (có thể lệch ngày âm 1 ngày so với lịch VN thật cho đến sóc kế tiếp); (b) cửa sổ 1987 (TQ nhuận tháng 6, VN nhuận tháng 7; khoảng 26/07–22/09/1987 cùng ngày dương nhưng khác nhãn tháng âm); (c) các cửa sổ lệch lẻ khác ngoài bảng đã biết. Muốn chuẩn tuyệt đối cần cài thuật toán Hồ Ngọc Đức với timezone=7 thay cho lunardate — engine đã tách hàm `_solar_to_lunar_vn` để thay thế khi có.
- Năm can chi năm sinh khi sinh vào nửa sau tháng nhuận tháng 12 (hiệu lực tháng 1 năm sau) chưa được chuyển năm — trường hợp biên hiếm, chưa kiểm chứng với nguồn nào.

## Tháng nhuận trong an cung
- Quy ước "ngày 1–15 tính tháng nhuận, 16+ tính tháng sau" là quy ước phổ biến (iztro/Wicklune) nhưng không phải duy nhất: có phái tính tháng nhuận như tháng chính bất kể ngày, có phái cộng dồn khác. Engine cố định quy ước này và ghi ở trường `effective_month`; chưa có kiểm chứng độc lập cho mọi phái.

## Giờ Tý muộn
- Mặc định engine là `same_day` theo đề bài; thientue.vn và nhiều trang VN hiện nay dùng `next_day`. Hai quy ước cho lá số khác nhau ở ngày âm/can ngày cho giờ 23:00–24:00. Người dùng phải chọn rõ khi so sánh chéo; chưa có thống nhất chung.

## Chân Thái Dương Thời
- EoT dùng xấp xỉ NOAA (sai số vài chục giây đến ~1 phút tùy ngày), đủ cho canh giờ 2 tiếng trừ trường hợp sinh sát ranh giới canh giờ. Kinh độ dùng kinh độ địa điểm sinh; vĩ độ không tham gia. Chưa xử lý lịch sử đổi múi giờ/DST ngoài zoneinfo hiện tại (trước ~1970 độ lệch có thể khác ghi chú của zoneinfo tùy phiên bản tzdata).

## Tứ Hóa
- Chỉ hai điểm khác VN/CO được ghi trong đề (Nhâm Khoa, Tân Quyền) được cài khác nhau; các điểm còn lại dùng chung bảng. Một số bảng Toàn Thư-derived ghi Tân Hóa Khoa = Văn Xương, Hóa Kỵ = Thiên Cơ (thay vì Văn Khúc/Văn Xương như bảng VN engine dùng, vốn khớp thientue và x-iztro). Engine ghi nhận khác biệt này nhưng chưa có nguyên bản Toàn Thư để phân định dứt khoát — xem ENGINE_README mục 6.
- Tứ Hóa của can cung (phi hóa) không nằm trong phạm vi job này.

## Phụ tinh
- Hỏa Tinh/Linh Tinh: khởi điểm theo nhóm chi năm lấy từ bảng tuvikeuoanhtran.com (dẫn Phan Tử Ngư). Một số sách hoán đổi khởi điểm Hỏa/Linh cho nhóm Tỵ–Dậu–Sửu. Chưa kiểm chứng với nguyên bản.
- Thiên Mã: engine an theo chi năm (khớp thientue). Một số sách an theo tháng sinh — kết quả trùng nhau ở nhiều năm nhưng không phải mọi năm; engine chọn theo năm và ghi ở README.
- Đào Hoa/Hồng Loan là sao khuyến nghị thêm; có phái hoán đổi hai sao này. Thiên Hình an theo tháng (bảng tuvikeuoanhtran) chưa được đối chiếu với trang lập lá số nào trong bộ test (thientue không in Thiên Hình/Hỏa/Linh/Đào Hoa/Hồng Loan nên không kiểm chứng được từ nguồn đó).
- Chưa cài: Tuần Trung, Triệt Không, các sao theo ngày (Tam Thai, Bát Tọa, Ân Quang, Thiên Quý), Lộc Tồn vòng trường sinh, đại vận/tiểu hạn/lưu niên. Mệnh chủ/Thân chủ có cài nhưng chưa đưa vào bộ kiểm thử đối chiếu.

## Độ sáng
- Bảng miếu/vượng/đắc/bình/hãm theo tuvivan.../lasochuan. Các bảng công khai khác (sonhainguyen, ephongthuy) xếp khác ở một số ô (vd Tử Vi Mão, Thiên Cơ Tý). Chưa đối chiếu nguyên bản Toàn Thư từng ô.

## Cách cục
- Định nghĩa các cờ là định nghĩa vận hành đã ghi ở README, không phải định nghĩa duy nhất trong sách (vd Nhật Nguyệt Tịnh Minh có bản tính cả hội chiếu tam phương; các nhóm Tử Phủ Vũ Tướng/Sát Phá Tham... có bản xét trên tam phương chứ không chỉ tại Mệnh). Khi dùng cho kiểm luật sau này phải giữ nguyên định nghĩa này để nhất quán.

## Kiểm chứng
- 11 lá số tham chiếu đều là ví dụ công khai của trang lập lá số/thư viện, đối chiếu ở trường Mệnh/Cục/Tử Vi (và phụ tinh/Tứ Hóa ở các ca thientue). Chưa đối chiếu độc lập từng phụ tinh Hỏa/Linh/Đào Hoa/Hồng Loan/Thiên Hình và độ sáng từng ô với nguyên bản cổ thư.
- Đối chiếu x-iztro là soát lỗi lập trình trên 9 ca + lưới bảng Tử Vi 150 ô; x-iztro dùng lịch TQ nên các ca thuộc cửa sổ VN≠TQ sẽ khác engine có chủ đích.
