# Ablation (J0170)

## Design 88° thật vs 45°/135° (test có nhãn, 3 luật cũ)
Tính lại lá số arc 45°/135° bằng `hd_v2_fixed.py`: khớp 100% cột
`HD01/HD02/HD07_arc45/135` đã lưu của J0158 (0 lệch trên 181 lá).

| Luật | precision 88° (fired) | precision 45° (fired) | precision 135° (fired) |
|---|---|---|---|
| HD01 | 0,500 (14) | 0,364 (11) | 0,438 (16) |
| HD02 | 0,667 (6) | 0,500 (4) | 0,500 (4) |
| HD07 | 0,615 (26) | 0,520 (25) | 0,577 (26) |

88° cao hơn hai đối chứng ở cả 3 luật nhưng khoảng cách nhỏ, không luật
nào qua cổng ở 88° nên ablation không cứu được luật nào; cũng không đủ
bằng chứng khẳng định 88° "đúng" hơn một cách có ý nghĩa.

## Xáo ngày sinh 10.000 lần (hoán vị hàng đặc trưng giữa ca test có nhãn)
| Luật | precision thật | % lần xáo ≥ thật |
|---|---|---|
| HD01 | 0,500 | 63,2% |
| HD02 | 0,667 | 33,6% |
| HD07 | 0,615 | 4,6% |
| N08 (exploratory) | 0,600 | 36,3% |

HD07 là luật duy nhất vượt đối chứng xáo ở mức ~5% chưa hiệu chỉnh, nhưng
vẫn trượt precision/Wilson/q của cổng. Các luật còn lại nằm giữa phân bố
xáo — không phân biệt được với ngày sinh ngẫu nhiên trên khung này.
