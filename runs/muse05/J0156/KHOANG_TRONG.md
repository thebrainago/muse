# J0156 — Khoảng trống và giới hạn

- **n=213 < 400**: khung J0152 (partial) là khung thật duy nhất hiện có; không bổ sung ca (không bịa). Mọi kết quả là `partial` với số thật.
- **Bài toán `lanh_dao` không có nhãn**: khung J0152 không có cột này. Không tìm được nguồn công khai kiểm chứng được từng ca trong thời gian hợp lý của job → để trống toàn bộ trong dataset_n400.csv, không đăng ký TV04/TV09. Cần job bổ sung nhãn lãnh đạo có nguồn riêng cho từng ca trước khi kiểm hai luật này.
- **`hon_nhan` quá ít ca âm**: toàn mẫu 16 dương/3 âm; test có nhãn chỉ 9 ca (7 dương/2 âm trong số có lá số). TV05/TV06 không thể qua cổng (n_fired tối đa nhỏ) — số báo cáo chỉ là mô tả.
- **Yêu cầu split ≥25 dương/âm mỗi bài mỗi phía không đạt**: giau_lon test 21/21 (gần đạt), train 19/19; tho âm train 11/test 14; hon_nhan âm train 1/test 2. Không đổi seed để chọn cách chia đẹp.
- **Nhãn `tho` dùng ngưỡng <55 của khung J0152**, trong khi đề J0156 viết <60. Giữ nguyên nhãn khung (không tự gán lại nhãn mới) và ghi rõ ở DANG_KY_TRUOC.md.
- **32/213 dòng thiếu tọa độ nơi sinh** → không tính Chân Thái Dương Thời, loại khỏi thống kê lá số (181 dòng có lá số; test 95 dòng).
- **25 dòng thiếu giới tính**: engine v2 không dùng giới tính để an cung nên vẫn lập lá số; đánh dấu `gioi_tinh_thieu=1`.
- **Không đối chiếu trực tiếp astro.com** (Cloudflare chặn client tự động, như J0152 đã ghi); đã đối chiếu 25 dòng với file nguồn gốc J0152 (0 sai lệch) và tính lại utc_datetime 181/181.
- **Âm lịch VN**: engine v2 dùng nền lunardate (UTC+8) + hiệu chỉnh các cửa sổ VN≠TQ đã biết; ngoài các cửa sổ đó hai lịch trùng ~96% số ngày (giới hạn đã ghi ở J0155).
- Định nghĩa "vượt rõ đối chứng xáo ngày" dùng ngưỡng phân vị 95 của phân phối xáo (đã ghi trong ABLATION.md); đây là quy ước đọc cổng, không thay đổi luật.
