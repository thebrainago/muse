# J0156 — Ablation

## (a) Chân Thái Dương Thời vs giờ đồng hồ
- 49/181 ca có lá số đổi cung Mệnh khi chuyển từ Chân Thái Dương Thời sang giờ đồng hồ.
- Precision/coverage từng luật trên test ở hai cách tính giờ nằm trong TY_LE.md (cột giờ đồng hồ) và KET_QUA.csv (`clock_precision`, `clock_coverage`).

## (b) Lá số thật vs xáo ngày giờ sinh (1.000 lần)
- Hoán vị (ngày sinh + giờ sinh) giữa các ca test có ít nhất một nhãn (giữ giới tính, tọa độ nơi sinh và nhãn của ca đích); tính lại lá số và precision từng luật.
- Phân vị của precision thật trong phân phối đối chứng: cột `shuffle_pct_ge` trong KET_QUA.csv (tỷ lệ lần xáo có precision ≥ precision thật; càng nhỏ càng tốt).
- Phân vị 95 của precision xáo: `shuffle_p95`. Cổng dùng: precision thật > shuffle_p95.
