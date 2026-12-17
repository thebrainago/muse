# KHOANG_TRONG J0148 — muse05

- Mẫu đạt 29 người (5 nhãn 1, 24 nhãn 0), dưới mục tiêu ≥ 60 người / ≥ 30 nhãn 1 → status partial. Lý do: khung J0142 (134 ca AA/A) chủ yếu là nhân vật ít nổi tiếng; Wikidata P509 trống ở 81/134 ca đã mất. Đợt 2 tra toàn văn Wikipedia (raw2/raw3.jsonl) chỉ bổ sung được 4 ca có câu nguyên nhân rõ (UV005 tai nạn máy bay, UV043 tử trận, UV049 ung thư ruột, UV052 ung thư). 105 ca bị loại ghi ở excluded.csv: thiếu nguyên nhân P509 (77), không khớp QID theo ngày sinh (18), còn sống (10).
- Sự kiện nặng không tử vong (tai nạn sống sót, bệnh nặng sống sót) không thu thập — nhãn ca–năm chỉ là năm mất của ca nhãn 1.
- Chết đuối/tai nạn không có trong P509 của khung này; UV043 (tử trận) tính là bạo lực — ghi rõ, nếu loại ra thì mẫu còn 4 ca nhãn 1.
- Đại vận xấp xỉ khối 10 năm từ năm sinh, không tính tuổi khởi vận theo ngày đến tiết lệnh; lưu niên bỏ qua ranh giới tiết lệnh trong năm (lấy can chi năm tại 01/06).
- Chia mẫu bằng hash theo người (seed J0148-20261217) — cả 5 ca nhãn 1 rơi vào test (xác suất 1/32), train không có sự kiện nào; việc chọn luật trên train do đó thoái hóa (xem TU_KIEM.md).
- Precision tính đúng năm mất, không dùng cửa sổ ±1 như đã đăng ký.
