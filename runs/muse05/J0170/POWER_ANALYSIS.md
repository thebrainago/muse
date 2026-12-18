# Phân tích công suất (power) — J0170

Phương pháp (`code/diagnose.py`, hạt giống cố định): cổng đầy đủ J0158
(precision ≥0,70, coverage ≥0,15, n_fired ≥15, Wilson_lo > nền 0,5,
q_BH <0,05; q xấp xỉ bảo thủ bằng Fisher p ≤0,05/3). Giải tích theo
hits ~ Binomial(n_fired, p_thật) và Monte Carlo 8.000–20.000 lần với
n_fired ~ Binomial(n_test, tỷ lệ bắn). Ablation chưa tính vào power
(power thực còn thấp hơn).

## Ở test n=40 hiện tại cần hits bao nhiêu để qua cổng?
| n_fired | 6 | 10 | 14 | 15 | 20 | 26 | 30 | 40 |
|---|---|---|---|---|---|---|---|---|
| hits tối thiểu | không thể | không thể | không thể | 12 (0,800) | 15 (0,750) | 19 (0,731) | 21 (0,700) | 28 (0,700) |

HD01 (fired 14) và HD02 (fired 6) không thể qua cổng ở bất kỳ kết quả nào;
HD07 (fired 26) cần 19 hits, thực tế 16.

## Power ở n_test=40 theo tỷ lệ bắn của 3 luật cũ (Monte Carlo)
| Luật (tỷ lệ bắn) | p_thật 0,60 | 0,65 | 0,70 | 0,80 |
|---|---|---|---|---|
| HD01 (0,35) | 0,053 | 0,101 | 0,164 | 0,319 |
| HD02 (0,15) | 0,000 | 0,000 | 0,000 | 0,000 |
| HD07 (0,65) | 0,155 | 0,307 | 0,512 | 0,895 |

Giải tích cố định n_fired cho cùng kết luận (vd fired=26: power 0,122 /
0,260 / 0,460 / 0,869 tại p=0,60/0,65/0,70/0,80; fired=14: power 0 vì
n_fired<15).

## Cỡ mẫu test cần cho power ≥80% (Monte Carlo, tỷ lệ bắn 0,35)
| p_thật | n=40 | 80 | 120 | 200 | 400 | 800 |
|---|---|---|---|---|---|---|
| 0,60 | 0,052 | 0,140 | 0,099 | 0,041 | 0,007 | 0,000 |
| 0,65 | 0,094 | 0,292 | 0,263 | 0,196 | 0,113 | 0,043 |
| 0,70 | 0,163 | 0,509 | 0,508 | 0,505 | 0,515 | 0,501 |
| 0,75 | 0,237 | 0,731 | 0,777 | 0,837 | 0,917 | 0,970 |
| 0,80 | 0,322 | 0,894 | 0,944 | 0,980 | 0,998 | 1,000 |

Kết luận then chốt: **không tồn tại cỡ mẫu** cho power 80% nếu precision
thật là 60% hay 65% (power giảm về 0 khi n tăng vì cổng đòi precision quan
sát ≥70%), và ở đúng 70% power bị chặn quanh 50%. Cổng hiện tại chỉ khả thi
cho hiệu ứng rất mạnh: p_thật 0,75 cần n_test ≈200 (tỷ lệ bắn 0,35) hoặc
≈80 (tỷ lệ bắn 0,65: power 0,810 tại n=80); p_thật 0,80 cần n_test ≈80
(tỷ lệ bắn 0,35). Muốn kiểm hiệu ứng vừa (60–65%) phải hạ/đổi cổng (vd bỏ
ngưỡng precision 70%, giữ Wilson_lo > nền + q<0,05) và đăng ký cổng mới
trước khi thu khung mới — không đổi cổng sau khi xem kết quả.
