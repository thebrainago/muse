# LUAT_KHOA J0147 — muse05

Câu A (ổn định): luật khóa **R12** — sao phối ngẫu không có trong tàng can của nhật chi (sao_trong_nhat_chi = 0) → dự đoán bất ổn; còn lại KHÔNG ĐỦ ĐIỀU KIỆN.

Train n=12 (bất ổn 5), ngưỡng fired_train ≥ 8 theo đăng ký. Chỉ R12 đủ điều kiện fired; precision train của nó ở bảng dưới. Chọn bằng code/chon_luat.py chỉ trên train, trước khi chấm test.

Số liệu train từng luật ứng viên (fired, đúng, precision, coverage):

- R01: fired 3, đúng 2, precision 66.7%, coverage 25.0%
- R02: fired 7, đúng 3, precision 42.9%, coverage 58.3%
- R03: fired 3, đúng 1, precision 33.3%, coverage 25.0%
- R04: fired 2, đúng 1, precision 50.0%, coverage 16.7%
- R05: fired 0, đúng 0, precision 0.0%, coverage 0.0%
- R06: fired 5, đúng 2, precision 40.0%, coverage 41.7%
- R07: fired 2, đúng 1, precision 50.0%, coverage 16.7%
- R08: fired 3, đúng 1, precision 33.3%, coverage 25.0%
- R09: fired 1, đúng 0, precision 0.0%, coverage 8.3%
- R10: fired 3, đúng 1, precision 33.3%, coverage 25.0%
- R11: fired 0, đúng 0, precision 0.0%, coverage 0.0%
- R12: fired 8, đúng 3, precision 37.5%, coverage 66.7%
- R13: fired 0, đúng 0, precision 0.0%, coverage 0.0%
- R14: fired 1, đúng 1, precision 100.0%, coverage 8.3%
- R15: fired 0, đúng 0, precision 0.0%, coverage 0.0%

Câu B (ứng kỳ): không chọn luật — áp dụng nguyên văn các quy tắc T1–T5 đã đăng ký trong DANG_KY_TRUOC.md (lưu niên xung/hợp nhật chi, hợp can sao phối ngẫu, phục ngâm niên, xung mộ sao) cho năm sự kiện cưới/ly hôn.
