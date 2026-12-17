# J0146 — SUMMARY

- Kiểm Manh Phái (Tài Khố, chế Quan Sát, chủ/tân) phân biệt giàu lớn/doanh nhân với đối chứng không giàu lớn, mẫu AA/A n=80 (giàu 40, đối chứng 40), trạng thái done.
- Train 34 / test 46 theo hash seed J0146-20261217; Rodden {'A': 14, 'AA': 66}.
- Luật khóa trên train: R10 `tai_ve_chu_hop` (train precision 77.8%, coverage 26.5%).
- Test một lần: precision 50.0% (6/12), coverage 26.1%, Wilson [25.4%, 74.6%], nền 52.2%, p hoán vị 0.5617.
- Đạt ≥70% theo tiêu chí C: **KHÔNG ĐẠT** (cần fired test ≥ 10).
- Precision test mô tả cao nhất trong 20 luật: R20 60.0%, coverage 32.6% (không phải luật khóa, không dùng kết luận).
- Giới hạn chính: xem KHOANG_TRONG.md (mẫu công khai AA/A, giờ đồng hồ, đặc trưng vận hành rút gọn, nhãn đối chứng gián tiếp).
