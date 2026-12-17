# LUAT_KHOA J0148 — muse05

- Bộ lọc khóa: R01 = ln_xung_loc (lưu niên chi xung địa chi lộc của nhật can) VÀ dv_tu_tuyet_mo (đại vận chi ở giai đoạn tử/tuyệt/mộ theo trường sinh của hành nhật chủ).
- Cách chọn (đã đăng ký): precision cao nhất trên train (ca–năm) với fired_train ≥ 5; hòa thì coverage cao hơn, rồi số thứ tự nhỏ hơn. Train không có năm sự kiện nào (cả 5 ca nhãn 1 đều rơi vào test theo hash seed J0148-20261217), mọi bộ lọc có precision train = 0; R01 được chọn theo tie-break (fired_train = 16, nhỏ nhất trong các bộ hòa 0 và đạt ≥ 5 bắn là R01 theo thứ tự). Ghi rõ tính thoái hóa này ở TU_KIEM.md — không đổi luật sau khi chấm test.
- Bảng train đầy đủ trong TY_LE.md / train_rules.json. DU_DOAN_TEST.csv (các năm bắn trên test theo R01) được commit/push cùng file này, trước khi chạy code/cham.py.
- Định nghĩa vận hành đã dùng trong code/suckhoe.py: ln_xung_can = lưu niên chi xung một địa chi nguyên cục có tàng can nhật chủ; đại vận xấp xỉ khối 10 năm từ năm sinh (không tính tuổi khởi vận theo tiết lệnh) — xem DANG_KY_TRUOC.md và KHOANG_TRONG.md.
