# J0156 — Đăng ký trước: ≤10 luật Tử Vi cổ điển, kiểm đúng một lần trên test khóa

- Job: J0156 (Tử Vi Đẩu Số). Ngày đăng ký: 2026-12-17 (giờ VN, theo thời điểm ghi sha256 trong NOTES.md).
- Quy trình: file này được viết và băm sha256 ghi vào NOTES.md **trước** khi tính bất kỳ thống kê kết cục nào. Định nghĩa luật chốt bằng code trong `code/laws.py` (đã viết cùng lúc với đăng ký này, trước khi lập lá số cho mẫu).

## 1. Khung mẫu thật dùng cho job này

- Nguồn duy nhất: `adb_master_400.csv` của J0152 (partial, n=213 người AA/A kèm tọa độ, múi giờ IANA, nhãn `giau_lon`/`hon_nhan`/`tho` một phần + URL nguồn từng nhãn). Không thêm ca nào; không bịa ca/nhãn.
- n=213 < 400 → kết quả cuối là `partial` với số thật.
- Bài toán `lanh_dao`: khung J0152 **không có cột nhãn này**. Không có nguồn công khai kiểm chứng được từng ca trong thời gian hợp lý của job → để trống toàn bộ, không đăng ký luật cho `lanh_dao` (TV04, TV09 bị loại, ghi trong KHOANG_TRONG.md).
- Nhãn kế thừa định nghĩa J0152: `giau_lon` (1 = giàu lớn/sáng lập lớn; 0 = đối chứng thường); `hon_nhan` (1 = một hôn nhân ≥25 năm không ly hôn; 0 = ≥2 lần ly hôn); `tho` (1 = thọ ≥80; 0 = mất <55 — lưu ý đề J0156 viết <60, khung dùng <55, giữ nguyên nhãn khung để không bịa lại, ghi rõ ở đây).
- Đếm nhãn toàn mẫu (đã công bố ở README J0152 trước job này): giau_lon 40 dương/40 âm/133 trống; hon_nhan 16/3/194; tho 57/25/131. Yêu cầu spec ≥25 dương và ≥25 âm ở cả train lẫn test **không đạt** (hon_nhan âm toàn mẫu chỉ 3) → partial.

## 2. Chia train/test (đã thực hiện bằng code/build_dataset.py trước khi lập lá số)

- Tầng = tổ hợp (giau_lon, lanh_dao, hon_nhan, tho, gioi_tinh), trống = "".
- Trong tầng sắp theo `sha256("J0156-20261217|<id>")` tăng dần, gán xen kẽ train/test; tầng lẻ: ca dư về test nếu bit cuối (LSB) của `sha256("J0156-20261217|<khóa tầng>")` = 1, về train nếu = 0; khóa tầng = "giau_lon|lanh_dao|hon_nhan|tho|gioi_tinh".
- Kết quả: train=103, test=110 (bảng lớp × split trong THONG_KE_SPLIT.md).

## 3. Engine và cách lập lá số

- Engine Tử Vi v2 của J0155: `code/tuvi_v2.py` (bản sao nguyên văn từ `~/workspace/J0155/out/tuvi_v2.py`, sha256 da7c7d77…547afc, 30/30 test pass ở J0155). Phái: VN (Tứ Hóa năm sinh phái Việt), tháng nhuận nửa đầu tính tháng đó/nửa sau tính tháng kế, giờ Tý muộn same_day.
- Giờ sinh dùng cho thống kê chính: **Chân Thái Dương Thời** (true solar time từ kinh độ + múi giờ + phương trình thời gian). Dòng thiếu tọa độ/múi giờ (32/213) giữ trong dataset, gắn cờ `co_du_chan_thai_duong=0`, loại khỏi mọi thống kê lá số.
- Giới tính trống (25 dòng): engine v2 chỉ lưu giới tính, không dùng để an cung/sao; vẫn lập lá số được, ghi cờ `gioi_tinh_thieu=1` trong charts_features.csv.

## 4. Giả thuyết đăng ký trước (8 luật; mỗi luật một bài toán, một hướng)

Định nghĩa tính bằng code trong `code/laws.py`. "Bắn" = điều kiện đúng trên lá số Chân Thái Dương Thời.

| Mã | Phát biểu cổ điển | Định nghĩa code (bắn khi) | Bài toán | Hướng |
|---|---|---|---|---|
| TV01 | Sát Phá Tham thủ Mệnh → thế đột phá, tài/lực lớn | Mệnh có Thất Sát, Phá Quân hoặc Tham Lang (`cach_cuc.Sat_Pha_Tham`) | giau_lon | bắn → 1 |
| TV02 | Cơ Nguyệt Đồng Lương thủ Mệnh → ổn định, an phận | Mệnh có Thiên Cơ, Thái Âm, Thiên Đồng hoặc Thiên Lương (`cach_cuc.Co_Nguyet_Dong_Luong`) | giau_lon | bắn → 0 |
| TV03 | Hóa Lộc/Lộc Tồn tọa Tài Bạch → tài tụ | Hóa Lộc tại Tài Bạch hoặc Lộc Tồn tại Tài Bạch | giau_lon | bắn → 1 |
| TV05 | Hóa Kỵ/sát tinh tại Phu Thê → hôn nhân bất ổn | Hóa Kỵ tại Phu Thê, hoặc có Kình Dương/Đà La/Hỏa Tinh/Linh Tinh/Địa Không/Địa Kiếp tại Phu Thê | hon_nhan | bắn → 0 |
| TV06 | Phu Thê có quý nhân/Hóa Lộc, không sát → hôn nhân tốt | (Tả Phù/Hữu Bật/Thiên Khôi/Thiên Việt tại Phu Thê hoặc Hóa Lộc tại Phu Thê) và không có sát nào trong tập TV05 tại Phu Thê | hon_nhan | bắn → 1 |
| TV07 | Thiên Lương/Thiên Đồng/Thái Âm thủ Mệnh, Phúc Đức không sát nặng → thọ | Mệnh có Thiên Lương/Thiên Đồng/Thái Âm và Phúc Đức không có Hỏa Tinh/Linh Tinh/Địa Không/Địa Kiếp | tho | bắn → 1 |
| TV08 | Mệnh Vô Chính Diệu → đăng ký hướng thọ thấp | Mệnh không có chính tinh nào (`cach_cuc.Menh_Vo_Chinh_Dieu`) | tho | bắn → 0 |
| TV10 | Hóa Kỵ xung Mệnh hoặc sát hội Mệnh nhiều → thọ thấp | Hóa Kỵ tại Thiên Di (cung đối xung Mệnh) hoặc ≥2 sát tinh (Kình/Đà/Hỏa/Linh/Không/Kiếp) tại Mệnh | tho | bắn → 0 |

- TV04 (Tử Phủ Vũ Tướng → lanh_dao) và TV09 (Nhật Nguyệt Tịnh Minh/Cự Nhật → lanh_dao): **không đăng ký** vì không có nhãn lanh_dao thật.
- Không dò lưới, không thêm luật/ngưỡng sau khi xem kết cục. Tổng phép kiểm chính = 8.

## 5. Quy trình thống kê đã đăng ký

1. Chỉ mô tả phân bố bắn trên train; không chọn/thay luật theo test.
2. Khóa: `LUAT_KHOA.md` (8 giả thuyết nguyên văn mục 4) + `DU_DOAN_TEST.csv` (bắn/không bắn từng luật cho từng ca test có lá số), băm sha256 hai file vào NOTES.md **trước** khi ghép nhãn test. Chấm test đúng một lần.
3. Báo cáo từng luật trên test (`KET_QUA.csv/json`, `TY_LE.md`): n_test có nhãn (và có lá số), n_fired, precision (theo hướng đã đăng ký), coverage = n_fired/n_test, nền (tỷ lệ lớp dự đoán trên các ca có nhãn), lift = precision − nền, Wilson 95% CI của precision, p Fisher chính xác một phía theo hướng đăng ký (kiểm thêm nhị thức chính xác so với nền), p hoán vị (xáo nhãn trong test, 10.000 lần, seed suy từ `J0156-20261217`), q Benjamini–Hochberg trên 8 phép kiểm; báo thêm số train tương ứng.
4. Ablation (`ABLATION.md`): (a) Chân Thái Dương Thời vs giờ đồng hồ — chạy lại 8 luật với `hour_mode="clock"`, báo số ca đổi giờ sinh/đổi cung Mệnh và precision/coverage hai cách; (b) xáo ngày giờ sinh ≥1.000 lần giữa các ca test có nhãn (giữ giới tính + nhãn), tính lại lá số và precision từng luật, báo phân vị của precision thật.
5. Cổng thăng hạng — ĐẠT chỉ khi tất cả đúng trên test khóa: precision ≥70%, coverage ≥15%, n_fired ≥15, cận dưới Wilson 95% > nền, q_BH <0,05, và vượt rõ đối chứng ablation. Thiếu một điều kiện → KHÔNG ĐẠT, ghi số thật.
