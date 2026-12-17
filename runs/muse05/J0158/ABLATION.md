# ABLATION — J0158

## Design 88° thật vs lệch đối chứng (45°/135°) trên test có nhãn giau_lon

| Luật | precision 88° | coverage 88° | precision 45° | coverage 45° | precision 135° | coverage 135° |
|---|---|---|---|---|---|---|
| HD01 | 0.500 | 0.350 | 0.364 | 0.275 | 0.438 | 0.400 |
| HD02 | 0.667 | 0.150 | 0.500 | 0.100 | 0.500 | 0.100 |
| HD07 | 0.615 | 0.650 | 0.520 | 0.625 | 0.577 | 0.650 |

## Xáo ngày sinh (hoán vị thời điểm sinh giữa các ca test có nhãn, 1.000 lần, giữ nhãn)
Phương pháp: lá số chỉ phụ thuộc `utc_datetime` nên hoán vị thời điểm sinh tương đương hoán vị hàng đặc trưng đã tính giữa các ca; precision từng lần xáo tính lại trên tập fired đã xáo. Báo % lần xáo có precision ≥ precision thật.

| Luật | precision thật | % lần xáo ≥ thật |
|---|---|---|
| HD01 | 0.500 | 60.9% |
| HD02 | 0.667 | 32.7% |
| HD07 | 0.615 | 3.8% |

Cả 3 giả thuyết đều dùng trung tâm/kênh (có thể kích hoạt từ Design) nên ablation Design áp dụng cho cả ba.
