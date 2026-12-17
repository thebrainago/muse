# J0146 — Khoảng trống và giới hạn

- Trạng thái: **done**. n=80, giàu lớn=40, đối chứng=40; mục tiêu n≥80, mỗi lớp ≥35, AA/A.
- Phân bố Rodden: {'A': 14, 'AA': 66}. Hạng B/C/DD/X bị loại khỏi phân tích chính.
- Đạt mục tiêu mẫu: n=80, giàu lớn 40, đối chứng 40, toàn bộ Rodden AA/A; hạng B/C/DD/X bị loại khỏi phân tích chính vì đặc trưng phụ thuộc trụ giờ.
- Tìm kiếm công khai hầu như không trả trực tiếp trang astro.com/astro-databank từng người và bản trích trang Astro-Databank mất bảng giờ sinh; url_nguon_sinh vì vậy là URL thật của trang thứ cấp ghi rõ giờ sinh + hạng Rodden AA/A (thường trích Astro-Databank/giấy khai sinh). Đây là giới hạn nguồn thứ cấp, cần kiểm lại bản gốc Astro-Databank nếu muốn mẫu sạch tuyệt đối.
- Phần lớn ca ghi 'chưa có URL nhãn riêng': nhãn xếp theo tiêu chí đăng ký trước dựa vai trò/tài sản công khai đã biết, nhưng lượt thu thập không kèm URL Wikipedia/Wikidata/danh sách tài sản riêng cho từng ca; không tự dựng URL nhãn. Chỉ một số ca có URL nhãn riêng.
- Loại khi kiểm mẫu: Warren Buffett (giờ trưa vs 15:00 mâu thuẫn), Rupert Murdoch (hạng A/B/X mâu thuẫn), Silvio Berlusconi (05:40 tự khai vs 06:30 giấy khai sinh, khác giờ chi), Alan Alda + Anatole France (trùng một URL astro.com đáng ngờ), Agatha Christie (tiền bản quyền/di sản mơ hồ quanh ngưỡng 100 triệu USD), Madonna (AA vs DD), Paul McCartney (02:00 sáng vs chiều), Arnold Schwarzenegger (A vs C).
- Giữ có ghi chú tranh cãi: Donald Trump 10:54 (giờ cũ 09:51 cùng giờ chi Tỵ), LeBron James 16:04 (16:39 cùng giờ chi Thân), David Packard và Tyler Perry (một số trang ghi X/chưa rõ, giữ theo nguồn AA/giấy khai sinh), Michele Ferrero (biến thể nơi sinh).
- Lớp giàu gồm cả chủ sở hữu/thừa kế đại phú (Getty, Bettencourt, Abigail Johnson, Ferrero, Bolloré, Henry Ford II) theo tiêu chí chủ doanh nghiệp lớn/tỷ phú đã đăng ký; kết cục vì vậy là 'giàu lớn/chủ lớn' chứ không thuần nhà sáng lập tự thân.
- Nhiều nhà sáng lập/tỷ phú nổi tiếng bị loại vì Rodden B/C/DD/X hoặc không giờ công khai (Elon Musk B, Jeff Bezos X, Mark Zuckerberg X, Henry Ford B, Sam Walton, Ray Kroc, Larry Ellison, Phil Knight, Ralph Lauren, Rihanna C, Jay-Z C, Tom Cruise X, Ryan Reynolds C...); mẫu AA/A thiên lệch theo người có giấy khai sinh/giờ được công bố.
- Lớp đối chứng không đo tài sản trực tiếp cho mọi ca; xếp lớp dựa nghề lương/phí/giải thưởng và vắng mặt bằng chứng sở hữu doanh nghiệp lớn/tài sản >=100 triệu USD trong nguồn công khai.
- Giờ sinh lấy giờ đồng hồ địa phương trong nguồn; không hiệu chỉnh giờ mặt trời thật, không đổi ngày lúc 23:00, tiết khí xấp xỉ cố định theo code J0127. Ca sinh sát ranh tiết/giờ có thể lệch trụ tháng/giờ so với lịch thực chính xác.
- Đếm thập thần chỉ dùng hành chính của chi, không tàng can; Tài Khố/chế/chủ-tân là định nghĩa vận hành rút gọn trong đăng ký, không phải toàn bộ luận Manh Phái.
- Mẫu người công khai có giờ sinh AA/A không phải mẫu dân số; lớp đối chứng “không giàu lớn” dựa vắng mặt bằng chứng giàu lớn/sở hữu lớn trong nguồn công khai, không phải đo tài sản trực tiếp cho mọi ca. Thiên lệch chọn mẫu theo độ nổi tiếng còn nguyên.
- Chia hash 50/50 không ép cân bằng tuyệt đối; số train/test theo lớp báo cáo thật ở CHAM_DIEM.md.
