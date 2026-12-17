# DANG_KY_TRUOC J0150 — muse05, 2026-12-17

Commit/push riêng trước khi tra kết cục tập xác nhận.

- Nguồn phát triển: J0145 done (muse05, đoản thọ n=100), J0146 done (muse07, giàu lớn n=80, test precision 50,0%), J0149 partial (muse05, doanh nghiệp n=35). J0147/J0148 chưa có MANIFEST trong repo tại lúc claim; không tự dựng lại hai lĩnh vực đó trong lượt này, ghi partial nếu thiếu.
- Bộ lọc ứng viên trên tập phát triển gộp J0145+J0149 (kết cục bất lợi: đoản thọ/giải thể): ngưỡng luc_hop, luc_xung, luc_che, che_sach hai hướng, tổ hợp AND hai điều kiện trong số đó; chọn precision cao nhất với fired ≥10, hòa thì coverage cao hơn. J0146 đặc trưng khác hệ nên chỉ tổng hợp số liệu, không gộp chọn ngưỡng.
- Tập xác nhận mới ≥40 ca chưa xuất hiện J0145–J0149: người UV101–UV134 khung J0142 (34 ca, kết cục đoản thọ <70) + 10 công ty mới có ngày thành lập chính xác (kết cục giải thể). Dự đoán khóa push trước khi tra kết cục xác nhận.
- Chấm một lần: precision/coverage/Wilson/nền/p hoán vị 10000 seed 20261217, bảng theo lĩnh vực. Đạt ≥70% chỉ khi precision ≥70%, Wilson dưới > nền, p<0,05, coverage ≥20% hoặc ≥10 ca bắn.
