# J0156 — Thống kê chia train/test (n=213)

Chia phân tầng tất định theo spec J0156 (seed `J0156-20261217`); tầng = (giau_lon, lanh_dao, hon_nhan, tho, gioi_tinh), trống = "".
`lanh_dao` trống toàn bộ (khung J0152 không có nhãn này) nên tầng thực tế chỉ theo 3 nhãn còn lại + giới tính.

| Bài toán | Lớp | train | test | Tổng |
|---|---|---|---|---|
| giau_lon | 1 | 19 | 21 | 40 |
| giau_lon | 0 | 19 | 21 | 40 |
| giau_lon | (trống) | 65 | 68 | 133 |
| lanh_dao | 1 | 0 | 0 | 0 |
| lanh_dao | 0 | 0 | 0 | 0 |
| lanh_dao | (trống) | 103 | 110 | 213 |
| hon_nhan | 1 | 7 | 9 | 16 |
| hon_nhan | 0 | 1 | 2 | 3 |
| hon_nhan | (trống) | 95 | 99 | 194 |
| tho | 1 | 27 | 30 | 57 |
| tho | 0 | 11 | 14 | 25 |
| tho | (trống) | 65 | 66 | 131 |

Tổng: train=103, test=110.

Yêu cầu spec (≥25 dương và ≥25 âm mỗi bài ở cả train lẫn test) KHÔNG đạt: hon_nhan chỉ có 3 ca âm toàn mẫu; tho âm train/test đều <25. Kết quả là `partial` với số thật (xem KHOANG_TRONG.md).
