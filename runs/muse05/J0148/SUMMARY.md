# SUMMARY J0148 — muse05 (partial)

- Kiểm bộ lọc hẹp Mạnh Phái cho năm chết tai nạn/bạo lực trên khung J0142 (134 ca AA/A).
- Phân loại được 29 người (5 chết tai nạn/bạo lực, 24 nguyên nhân khác), dưới mục tiêu ≥60/≥30 nên nộp partial; 105 ca loại chủ yếu do Wikidata thiếu nguyên nhân chết.
- Đăng ký trước commit 96eaaec; khóa luật R01 commit 20ab197 (train không có sự kiện — cả 5 ca nhãn 1 ở test — nên chọn theo tie-break đã đăng ký).
- Test (665 ca–năm): R01 bắn 17 năm, trúng đúng năm mất 0 → precision 0,0%, Wilson [0,0%; 18,4%], coverage 0,0%.
- Nền ca–năm test 0,75% (5/665); p hoán vị 1,000 (2000 lần, xáo năm trong đời từng người).
- Cả 12 bộ lọc đều trúng 0 lần trên test. Kết luận: KHÔNG ĐẠT precision ≥ 70% — không có tín hiệu nào trong mẫu này.
- Khoảng trống và điểm yếu của split/train: KHOANG_TRONG.md, TU_KIEM.md.
