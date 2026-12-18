# CHAN_DOAN_ENGINE J0168

- Unit test J0155: 30/30 OK; lá số tham chiếu 11/11 như TEST_REPORT J0155. Bản fixed thêm 2 test (Tứ Hóa gắn cung có sao, Thiên Di đối cung Mệnh cách 6 cung): 32/32 OK.
- Tứ Hóa 10 can: bảng VN trong code khớp bảng phái Việt phổ biến ghi trong code; khác biệt Tân Quyền/Nhâm Khoa so Toàn Thư là (b) khác trường phái, engine có school CO. Hóa gắn vào cung chứa sao được hóa (kiểm bằng test mới và cột tu_hoa_*_cung trong charts_features).
- Luật dùng tọa thủ, không hội chiếu tam phương tứ chính, trừ TV10 đối xung qua Thiên Di đúng đối cung. Đây là giới hạn định nghĩa luật, không phải lỗi engine.
- Giờ: Chân Thái Dương Thời đổi cung Mệnh 49/181 ca so giờ đồng hồ; ca sát ranh giới giờ nhạy, không chứng minh được lỗi công thức phương trình thời gian/kinh độ.
- Âm lịch: lunardate UTC+8 + hiệu chỉnh cửa sổ VN≠TQ đã biết (1985, Tết lệch 1968/1969/2007/2030/2053); ngoài cửa sổ có thể lệch 1 ngày — (b/c) giới hạn đã ghi J0155, không ca chứng minh lỗi trong mẫu.
- Giới tính thiếu 25 dòng: 8 luật không dùng giới tính/đại hạn nên không ảnh hưởng chấm.
- Kết luận: (a) lỗi engine thật chứng minh được: **không phát hiện**. tuvi_v2_fixed = v2 + test bổ sung.
