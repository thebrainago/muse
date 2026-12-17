# J0155 — Đăng ký trước (viết trước khi chạy kiểm thử)

- Thời điểm tạo: 2026-12-17 13:07 UTC (20:07 giờ VN), trước khi chạy bất kỳ test nào.
- Loại job: xây engine lập lá số Tử Vi Đẩu Số v2 + bộ unit test. **Không kiểm luật thống kê** trên người thật; không có giả thuyết thống kê, không chia mẫu, không phép hoán vị.

## Câu hỏi
Engine `tuvi_v2.py` có lập lá số đúng quy ước cổ điển (đối chiếu nguồn công khai) và đạt bộ kiểm thử đã định nghĩa trước không?

## Đầu vào / đầu ra (định nghĩa trước)
- Đầu vào: `dt_local` (giờ đồng hồ nơi sinh), `tz` (IANA hoặc số giờ UTC), `lat`, `lon`, `gender`; tùy chọn `hour_mode` ("true_solar"/"clock"), `school` ("VN"/"CO"), `late_zi` ("same_day"/"next_day").
- Đầu ra: dict lá số gồm can chi 4 trụ, âm lịch, cung Mệnh/Thân, cục, 12 cung với chính/phụ tinh, Tứ Hóa, cờ cách cục; và `extract_tuvi_features` phẳng.

## Tiêu chí đạt (định nghĩa trước khi chạy)
- Bộ `test_tuvi_v2.py` có ≥ 15 test, mọi test pass (100%).
- ≥ 5 lá số tham chiếu công khai kiểm chứng được (ghi trong `reference_charts.csv` kèm URL); số thật ghi đúng, không bịa nếu thiếu.
- Đối chiếu chéo x-iztro (chỉ soát lỗi lập trình): ghi số ca đối chiếu và số khớp các trường chính (Mệnh, Thân, Cục, Tử Vi, Thiên Phủ, Tứ Hóa năm sinh).

## Nguồn kỳ vọng được phép dùng cho giá trị kiểm thử
Trang lập lá số công khai (thientue.vn), tài liệu iztro/x-iztro (pypi), wicklune.app, ezfate.com, và lịch âm đã biết (Tết 2024-02-10; nhuận tháng 2 năm 2023).
