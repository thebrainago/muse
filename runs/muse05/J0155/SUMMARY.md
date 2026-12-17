# SUMMARY — J0155 Tử Vi Đẩu Số v2 engine

| Hạng mục | Kết quả thật |
|---|---|
| Engine `tuvi_v2.py` (API bắt buộc) | Xong: `compute_tuvi_chart`, `extract_tuvi_features`, `tam_phuong_tu_chinh` |
| Unit test (`python3 -m unittest test_tuvi_v2`) | **30/30 đạt (100%)** |
| Lá số tham chiếu kiểm chứng được | **11** (yêu cầu ≥5), khớp 11/11 (Mệnh/Cục/Tử Vi) |
| Đối chiếu chéo x-iztro (soát lỗi) | 9/9 ca khớp; bảng Tử Vi 150/150 ô |
| Âm lịch | Nền `lunardate` + hiệu chỉnh VN 1985 & Tết lệch 1 ngày; nhuận 2023 đúng |
| Giờ Tý–Hợi | Chân Thái Dương Thời (kinh độ + EoT NOAA); `clock` ablation; `late_zi` 2 chế độ |
| Tứ Hóa | VN mặc định + CO; khác đúng Nhâm Khoa & Tân Quyền |
| Phụ tinh | Đủ 14 bắt buộc + Đào Hoa/Hồng Loan/Thiên Hình; độ sáng 14 chính tinh |
| Cách cục | 6 cờ + Tứ Hóa theo cung; định nghĩa ghi ở ENGINE_README |

- Điểm mạnh: công thức an Tử Vi (rem chẵn thuận/lẻ nghịch) khớp bảng chuẩn 150/150; bắt được 2 lỗi lập trình nhờ đối chiếu tham chiếu (can cung Tý/Sửu, Tử Vi ngày 23 Thổ cục).
- Điểm yếu chính: lịch VN chưa chuẩn tuyệt đối ngoài cửa sổ 1985 (chưa xử lý 1987 và tháng giêng các năm Tết lệch 1 ngày) — xem KHOANG_TRONG.md.
- File: tuvi_v2.py, test_tuvi_v2.py, ENGINE_README.md, TEST_REPORT.md, reference_charts.csv (11 dòng), example_features.json (ca x-iztro 2000), NOTES.md, KHOANG_TRONG.md, DANG_KY_TRUOC.md, MANIFEST.json.
- Kết luận: đạt tiêu chí đăng ký trước (≥15 test pass, ≥5 lá số tham chiếu). Không kiểm luật thống kê trong job này.
