# ENGINE_README — tuvi_v2.py (J0155)

## API
```python
from tuvi_v2 import compute_tuvi_chart, extract_tuvi_features, tam_phuong_tu_chinh

chart = compute_tuvi_chart(dt_local, tz, lat, lon, gender,
                           hour_mode="true_solar", school="VN", late_zi="same_day")
feats = extract_tuvi_features(chart)          # dict phẳng cho thống kê
tp    = tam_phuong_tu_chinh(chart, "Mệnh")     # hoặc truyền địa chi, vd "Tý"
```
- `dt_local`: datetime giờ đồng hồ nơi sinh. `tz`: tên IANA (`"Asia/Bangkok"`) hoặc số giờ UTC (`7`, `9`…). `lat`/`lon`: thập phân, bắc/đông dương (lat chỉ ghi nhận, không dùng an sao). `gender`: `"nam"`/`"nu"`.
- `hour_mode="true_solar"` (mặc định): Chân Thái Dương Thời. `"clock"`: giờ đồng hồ (ablation / khớp trang lập lá số theo canh giờ đồng hồ).
- `school="VN"` (mặc định) / `"CO"`: bảng Tứ Hóa năm sinh.
- `late_zi="same_day"` (mặc định) / `"next_day"`: quy ước giờ Tý muộn 23:00–24:00.

## 1. Chân Thái Dương Thời
```
TST = giờ đồng hồ + 4 phút × (lon − kinh tuyến chuẩn của múi giờ) + EoT
kinh tuyến chuẩn = offset UTC (giờ) × 15°
EoT (phút, apparent − mean) theo xấp xỉ NOAA:
  B = 360/365 × (N − 81) [độ], N = ngày thứ trong năm
  EoT = 9.87·sin(2B) − 7.53·cos(B) − 1.5·sin(B)
```
Múi giờ lấy theo IANA tại ngày sinh (có DST nếu vùng có). TST dùng để xác định địa chi giờ; nếu TST vượt nửa đêm, ngày dùng cho âm lịch/can ngày cũng theo TST.

## 2. Giờ Tý muộn (23:00–24:00)
- `late_zi="same_day"` (mặc định của engine): giữ nguyên ngày âm và can ngày hiện tại; can giờ Tý tính theo can ngày hiện tại.
- `late_zi="next_day"`: chuyển ngày âm + can ngày sang hôm sau (quy ước phổ biến trên nhiều trang VN hiện nay; thientue.vn ghi rõ họ dùng quy ước này).
- Giờ Tý sớm (00:00–01:00) luôn thuộc ngày hiện tại ở cả hai chế độ.

## 3. Âm lịch (dương → âm)
- Tuyên bố quy ước: lịch Việt Nam UTC+7. Engine dùng thư viện `lunardate` (lịch Trung Quốc UTC+8) làm nền và áp bảng hiệu chỉnh các cửa sổ VN≠TQ đã biết:
  - 1985: Tết VN 21/01/1985 (TQ 20/02/1985); VN nhuận tháng 2 (21/03–19/04/1985), TQ nhuận tháng 10/1984. Engine ánh xạ toàn năm âm 1985 theo cửa sổ ngày.
  - Tết lệch 1 ngày các năm 1968, 1969, 2007, 2030, 2053: gán đúng ngày mùng 1 Tết VN. Các ngày còn lại trong tháng giêng của các năm này vẫn có thể lệch 1 ngày so với lịch VN thật (giới hạn đã ghi ở KHOANG_TRONG.md).
  - Tháng nhuận còn khác năm 1987 (TQ nhuận tháng 6, VN nhuận tháng 7): engine chưa hiệu chỉnh cửa sổ này.
  - Ngoài các cửa sổ trên, hai lịch trùng nhau trên khoảng 96% số ngày (nguồn 123tool.online). Các năm nhuận khác nhau (nếu biết): 1984 (TQ nhuận 10, VN không nhuận), 1985 (VN nhuận 2, TQ nhuận 10 năm 1984), 1987 (TQ nhuận 6, VN nhuận 7).
- Tháng nhuận trong an cung: ngày 1–15 của tháng nhuận tính như tháng chính đó; ngày 16+ tính như tháng kế tiếp (quy ước phổ biến của iztro/Wicklune). Tháng hiệu lực này dùng cho cung Mệnh/Thân, can tháng, Tả Phù/Hữu Bật/Thiên Hình. Năm âm của tháng nhuận nửa sau tháng 12 được đưa về tháng 1 năm sau ở trường `effective_month` (chưa đổi năm can chi năm sinh — xem KHOANG_TRONG).

## 4. Can chi & cung
- Can chi năm theo năm âm (Tết), tháng theo Ngũ Hổ Độn, ngày theo vòng 60 (mốc: 16/08/2000 = Bính Ngọ, khớp trụ ngày của ví dụ iztro), giờ theo Ngũ Thử Độn.
- Cung Mệnh: từ chi Dần (tháng giêng) đếm thuận đến tháng sinh, rồi đếm nghịch theo giờ sinh. Cung Thân: đếm thuận theo giờ.
- 12 cung theo thứ tự thuận từ Mệnh: Mệnh, Phụ Mẫu, Phúc Đức, Điền Trạch, Quan Lộc, Nô Bộc, Thiên Di, Tật Ách, Tài Bạch, Tử Tức, Phu Thê, Huynh Đệ (tức từ Mệnh đi nghịch: Huynh Đệ, Phu Thê, Tử Tức, Tài Bạch, Tật Ách, Thiên Di, Nô Bộc, Quan Lộc, Điền Trạch, Phúc Đức, Phụ Mẫu).
- Can cung theo Ngũ Hổ Độn từ Dần. Cục theo nạp âm can chi cung Mệnh: Thủy Nhị (2), Mộc Tam (3), Kim Tứ (4), Thổ Ngũ (5), Hỏa Lục (6).

## 5. An 14 Chính Tinh
- Tử Vi: `k = ceil(ngày_âm / cục)`, `rem = k×cục − ngày_âm`. Từ Dần đi thuận `k−1` bước; `rem` chẵn đi tiếp `rem` bước thuận, `rem` lẻ đi nghịch `rem` bước. (Công thức này khớp bảng Tử Vi theo ngày/cục và x-iztro 150/150 ô — xem TEST_REPORT.)
- Vòng Tử Vi (đi nghịch từ Tử Vi): Thiên Cơ −1, Thái Dương −3, Vũ Khúc −4, Thiên Đồng −5, Liêm Trinh −8.
- Thiên Phủ đối xứng với Tử Vi qua trục Dần–Thân. Vòng Thiên Phủ (đi thuận): Thái Âm +1, Tham Lang +2, Cự Môn +3, Thiên Tướng +4, Thiên Lương +5, Thất Sát +6, Phá Quân +10.

## 6. Tứ Hóa năm sinh
Bảng VN (mặc định) và CO (Toàn Thư) chỉ khác nhau ở hai điểm đã biết:
- Nhâm Hóa Khoa: Tả Phù (VN) / Thiên Phủ (CO).
- Tân Hóa Quyền: Thái Dương (VN) / Thiên Lương (CO).
Các can còn lại dùng chung một bảng; bảng VN khớp thientue.vn và x-iztro ở các can đã kiểm chứng (Mậu, Tân, Canh, Quý).

## 7. Phụ tinh đã cài
- Theo can năm: Lộc Tồn, Kình Dương (Lộc+1), Đà La (Lộc−1), Thiên Khôi, Thiên Việt.
- Theo chi năm: Thiên Mã, Hỏa Tinh, Linh Tinh, Đào Hoa, Hồng Loan.
- Theo tháng hiệu lực: Tả Phù, Hữu Bật, Thiên Hình.
- Theo giờ: Văn Xương (khởi Tuất giờ Tý, đi nghịch), Văn Khúc (khởi Thìn giờ Tý, đi thuận), Địa Không (khởi Hợi giờ Tý, đi nghịch), Địa Kiếp (khởi Hợi giờ Tý, đi thuận).
- Quy ước Hỏa/Linh: khởi điểm theo nhóm chi năm {Dần Ngọ Tuất / Thân Tý Thìn / Tỵ Dậu Sửu / Hợi Mão Mùi} rồi đi thuận theo giờ (bảng Phan Tử Ngư qua tuvikeuoanhtran.com). Một số phái hoán đổi khởi điểm của nhóm Tỵ Dậu Sửu — xem KHOANG_TRONG.
- Quy ước Khôi/Việt: bảng theo can năm cổ điển (Giáp Mậu Canh Khôi Sửu Việt Mùi; Ất Kỷ Khôi Tý Việt Thân; Bính Đinh Khôi Hợi Việt Dậu; Tân Khôi Ngọ Việt Dần; Nhâm Quý Khôi Mão Việt Tỵ).

## 8. Độ sáng
Bảng miếu/vượng/đắc/bình/hãm 14 chính tinh × 12 địa chi theo bảng công khai của tuvivan... (tuvivanhan.vn, ghi theo Thái Thứ Lang), trùng khớp lasochuan.com. Một số bảng khác xếp khác vài ô (vd Tử Vi ở Mão: Bình theo bảng này, Vượng theo sonhainguyen) — engine ghi rõ nguồn bảng này, không khẳng định duy nhất.

## 9. Cờ cách cục (định nghĩa đã dùng)
- `Tu_Phu_Vu_Tuong`: chính tinh tại Mệnh ∩ {Tử Vi, Thiên Phủ, Vũ Khúc, Thiên Tướng} ≠ ∅.
- `Sat_Pha_Tham`: Mệnh ∩ {Thất Sát, Phá Quân, Tham Lang} ≠ ∅.
- `Co_Nguyet_Dong_Luong`: Mệnh ∩ {Thiên Cơ, Thái Âm, Thiên Đồng, Thiên Lương} ≠ ∅.
- `Cu_Nhat`: Mệnh ∩ {Cự Môn, Thái Dương} ≠ ∅.
- `Nhat_Nguyet_Tinh_Minh`: Thái Dương và Thái Âm đồng cung tại Mệnh (định nghĩa hẹp; một số sách tính cả hội chiếu tam phương).
- `Menh_Vo_Chinh_Dieu`: Mệnh không có chính tinh; kèm danh sách chính tinh cung xung chiếu (Thiên Di) để mượn.
- `Tu_Hoa_theo_cung`: Tứ Hóa năm sinh rơi vào từng cung.
Các cờ có thể đồng thời đúng (không ép một nhãn duy nhất như nhiều trang tóm tắt).

## 10. Đặc trưng phẳng
`extract_tuvi_features` trả: chi/can Mệnh, Thân, Mệnh chủ/Thân chủ, cục, can/chi năm, tháng hiệu lực, cờ tháng nhuận, 0/1 từng chính tinh tại Mệnh kèm độ sáng, chính tinh tại tam phương tứ chính Mệnh, Tứ Hóa (sao + cung rơi), phụ tinh 0/1 tại Mệnh/Tài Bạch/Quan Lộc/Phu Thê/Phúc Đức, và các cờ cách cục.

## Phụ thuộc
`lunardate` (pip, pypi). Ngoài ra chỉ dùng thư viện chuẩn Python 3.9+ (`zoneinfo`, `unicodedata`).
