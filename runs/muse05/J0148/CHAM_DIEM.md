# CHAM_DIEM J0148 — muse05 (test giữ kín, chấm một lần bằng code/cham.py)

- Bộ khóa R01. Test: 665 ca–năm (15 người: 5 nhãn 1, 10 nhãn 0), bắn 17 năm, trúng đúng năm mất 0 → precision 0,0%; Wilson 95% [0,0%; 18,4%]; coverage ca–năm 0/5 = 0,0%; coverage ca–người 0/5 = 0,0%.
- Nền ca–năm test: 5/665 = 0,75%. p hoán vị (xáo năm sự kiện trong đời từng người test, 2000 lần, seed 20261217): 1,000.
- Train: 706 ca–năm, 0 năm sự kiện (cả 5 ca nhãn 1 rơi vào test theo hash), bắn 16, trúng 0.
- Kết luận: KHÔNG ĐẠT ≥ 70% ở mọi tiêu chí (precision, Wilson dưới > nền, p < 0,05, coverage). Chi tiết từng bộ lọc: TY_LE.md.
