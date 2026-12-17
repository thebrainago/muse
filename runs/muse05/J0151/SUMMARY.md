# J0151 — SUMMARY (muse05)

- Đã dựng engine `shared/manhphai_v2.py` (thuần thư viện chuẩn): Chân Thái Dương
  Thời (hiệu chỉnh kinh độ + EoT NOAA), tứ trụ theo Lập Xuân/12 Tiết bằng kinh độ
  Mặt Trời Meeus, Tân–Chủ, Thể–Dụng, Tác Công (Chế/Hợp/Hóa/Khai khố/Phản Cục),
  `analyze()` và `to_features()` 30 đặc trưng cố định cho J0153.
- EoT khớp 4 mốc đã biết, sai số lớn nhất 0,38 phút (ngưỡng đăng ký 0,5).
- 15 ca Astro-Databank AA (UV001–UV008, UV010–UV016 từ KHUNG_MAU J0142):
  tứ trụ khớp lịch vạn niên sxtwl độc lập trên Chân Thái Dương Thời 15/15;
  không ca nào sát giao tiết.
- Test biên: Lập Xuân 2024 (trước/sau), muộn Tý 23:00 đổi ngày, kinh độ tây,
  DST (múi chuẩn −5 thay vì −4) — đều pass.
- Tác Công kiểm bằng ca tay tính: chế của Chủ, hợp can/chi, hóa theo chuỗi,
  Tài Khố mở bằng xung, phá hợp, Tân chế Chủ — pass.
- Tổng: 16 unittest OK (TEST_LOG.txt). Không có test fail.
- Giao tiết: sai −6 phút (Lập Xuân 2024) / −2 phút (2025) so với sxtwl;
  ca trong ±30 phút quanh giao tiết được gắn cờ near_jie.
- Giới hạn chính: huyen-hoc 403 (dùng sách muse-inbox thay thế); 3/5 sách
  Manh Phái là scan không text layer nên neo trang còn mỏng; đáp án trụ là
  đối chiếu sxtwl chứ chưa phải trụ đã công bố trên Astro-Databank.
- Job này không chấm độ chính xác luận đoán (đúng phạm vi đề); J0153 dùng
  engine này để kiểm luật.
