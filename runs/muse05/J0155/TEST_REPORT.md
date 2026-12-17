# TEST_REPORT — J0155

## Lệnh chạy
```
cd ~/workspace/J0155/out
python3 -m unittest test_tuvi_v2 -v
```
Môi trường: Python 3.12.3, `lunardate` 0.3.1 (pip). Không dùng pytest vì máy chưa cài; bộ test viết bằng `unittest` (thư viện chuẩn) đúng như đề cho phép ("pytest hoặc unittest").

## Kết quả
- **30/30 test đạt** (100%), thời gian chạy < 1 giây.
- Phân nhóm: âm lịch/tháng nhuận 4 test; lá số tham chiếu thientue 1988 (7 test gồm phụ tinh) và 1991 (4 test); iztro/ezfate/wicklune (3 test); Chân Thái Dương Thời & giờ Tý (4 test); cấu trúc (đối xứng Tử–Phủ, thứ tự cung, tam phương tứ chính, khác phái VN/CO, features, mượn cung xung chiếu, mốc can ngày, độ sáng) 8 test.

## Bảng đối chiếu lá số tham chiếu (chi tiết trong reference_charts.csv)
| ID | Ca | Mệnh kỳ vọng | Cục | Tử Vi | Kết quả |
|---|---|---|---|---|---|
| REF01 | thientue 27/9/1988 giờ Tý | Tân Dậu | Mộc Tam | Ngọ | OK |
| REF02 | thientue 27/9/1988 giờ Sửu | Canh Thân | Mộc Tam | Ngọ | OK |
| REF03 | thientue 27/9/1988 giờ Dần | Kỷ Mùi | Hỏa Lục | Mão | OK |
| REF04 | thientue 27/9/1988 giờ Thìn | Đinh Tỵ | Thổ Ngũ | Dần | OK |
| REF05 | thientue 27/9/1988 giờ Thân | Ất Sửu | Kim Tứ | Mão | OK |
| REF06 | thientue 7/5/1991 giờ Tý | Nhâm Thìn | Thủy Nhị | Tý | OK |
| REF07 | thientue 7/5/1991 giờ Mão | Tân Sửu | Thổ Ngũ | Thân | OK |
| REF08 | thientue 7/5/1991 giờ Tuất | Giáp Ngọ | Kim Tứ | Ngọ | OK |
| REF09 | iztro 2000-08-16 Dần (nữ) | Nhâm Ngọ | Mộc Tam | Ngọ | OK |
| REF10 | ezfate 1983-04-16 08:00 | Giáp Tý | Kim Tứ | Dần | OK |
| REF11 | wicklune 1995-10-03 19:30 NY | Đinh Hợi | Thổ Ngũ | Dần | OK |

**11/11 lá số tham chiếu khớp** trên cả 3 trường (can chi Mệnh, cục, chi Tử Vi). Tổng số lá số tham chiếu kiểm chứng được: 11 (đề yêu cầu ≥ 5).

## Đối chiếu chéo x-iztro (chỉ soát lỗi lập trình, không làm nguồn luật)
Chạy `x-iztro` 0.7.1 (pip) cho 9 ca: 2000-08-16 Dần nữ; 1991-05-07 Tý sớm & Ngọ nam; 1988-09-27 Sửu & Thìn nam; 1983-04-16 Thìn nữ; 1995-10-03 Tuất nữ; 2024-02-10 Ngọ; 2023-03-22 Ngọ.
- Khớp cả 4 trường (cục, Mệnh, Thân, Tử Vi): **9/9**.
- Ngoài ra đối chiếu bảng Tử Vi theo (ngày âm × cục) của x-iztro trên lưới 500 ngày × 3 canh giờ: công thức an Tử Vi trong engine khớp **150/150 ô** (30 ngày × 5 cục).

## Kiểm thử khác đã đạt
- Âm lịch: Tết 2024-02-10; nhuận tháng 2/2023; cửa sổ VN 1985 (Tết 21/01/1985, nhuận tháng 2); quy ước tháng nhuận nửa tháng.
- Chân Thái Dương Thời: lệch kinh độ xa đổi canh giờ; `hour_mode="clock"` bỏ hiệu chỉnh; công thức 4 phút/độ và EoT trong [−20,+20].
- Giờ Tý muộn: `same_day` vs `next_day` khác ngày âm/can ngày đúng như định nghĩa.
- Đối xứng Tử Vi–Thiên Phủ đủ 12 vị trí; thứ tự 12 cung; tam phương tứ chính Mệnh; Tứ Hóa VN/CO khác đúng 2 điểm đã biết.
