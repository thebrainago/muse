# J0138 — INDEX

J0138 tổng hợp cổng G1 từ 21 bộ ca thật/nghiệm lý có tỷ lệ nền trong `runs/muse01`–`runs/muse05`, tính lại số liệu từ file chi tiết và đánh giá cổng G1 theo từng môn. Kết luận: G1 chưa đạt ở mọi môn; U2 lặp lại được một lần ở J0132 nhưng chưa khẳng định.

## File nộp

- `SUMMARY.md` — tóm tắt ≤30 dòng: kết luận G1 theo môn và kết luận U2.
- `BANG_G1.csv` — 78 dòng bộ/thành phần tính lại từ file chi tiết, mỗi dòng có nguồn, cách tính lại, số gốc và chênh lệch nếu có.
- `BANG_G1.md` — bảng chính 21 job, chi tiết theo môn, đối chiếu và sửa lỗi so với bảng J0137.
- `THEO_MON.md` — đánh giá G1 theo Manh Phái, Kỳ Môn, Vedic và chiêm tinh Tây phương.
- `U2_DANH_GIA.md` — đánh giá U2 qua J0084/J0108 → J0117 → J0132: tính nguyên văn của quy tắc, số liệu từng mẫu, độ bền biên giới, mẫu gộp.
- `DE_XUAT_TIEP.md` — ba phép kiểm tiếp theo chưa chạy: khẳng định U2, sách bổ Kỳ Môn quy mô lớn, mệnh đề thọ Vedic.
- `TU_KIEM.md` — tự kiểm: cách tính lại, chênh lệch phát hiện, giới hạn tái lập.
- `code/tinh_lai_g1.py` — mã tính lại toàn bộ `BANG_G1.csv` từ repo đầu vào.
- `MANIFEST.json` — kê khai đầu vào/đầu ra theo schema `muse-manifest/1`.

## Đầu vào

21 bộ: `runs/muse01/J0082`, `runs/muse05/J0083`, `runs/muse02/J0084`, `runs/muse03/J0085`, `runs/muse04/J0086`, `runs/muse01/J0106`, `runs/muse02/J0107`, `runs/muse02/J0108`, `runs/muse03/J0109`, `runs/muse04/J0111`, `runs/muse04/J0112`, `runs/muse05/J0113`, `runs/muse02/J0117`, `runs/muse02/J0118`, `runs/muse03/J0119`, `runs/muse04/J0121`, `runs/muse04/J0122`, `runs/muse05/J0123`, `runs/muse05/J0124`, `runs/muse02/J0132`, `runs/muse05/J0136`; đối chiếu thêm `runs/muse05/J0137/BANG_SO_LIEU.csv`. Commit repo đầu vào và commit đề bài ghi trong `MANIFEST.json`.
