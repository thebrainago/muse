# LUAT_KHOA J0145 — muse05

Luật khóa chọn trên train (n = 56, đoản thọ 27 ca), thử 167 luật ứng viên theo đăng ký:

**Bắn dự đoán đoản thọ (< 70 tuổi) khi `luc_hop >= 16`; còn lại không dự đoán.**

Train: bắn 5 ca, đúng 4, precision 80,0%, coverage 8,9%. Hoán vị train lặp lại toàn bộ chọn luật 1.000 lần: p = 0,4595 — mức precision train này hoàn toàn có thể do dò 167 luật. Luật khóa nguyên văn để chấm test một lần, không sửa sau test. DU_DOAN_TEST.csv sinh từ đặc trưng test, commit cùng file này trước khi tính kết cục test.
