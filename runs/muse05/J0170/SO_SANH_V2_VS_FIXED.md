# So sánh v2 vs v2_fixed và bộ luật mới (J0170)

Đăng ký trước: checkpoint `7af5959` (DANG_KY_TRUOC.md + code/rules.py)
commit/push trước khi chấm. Thống kê: Fisher một phía, hoán vị nhãn
10.000 lần/luật, Wilson 95%, q BH trong từng họ luật, cổng J0158.

## (a) Ba luật cũ — v2 và v2_fixed giống hệt nhau
Tính lại 181 lá: **0 lá đổi đặc trưng**, 64 lá đổi góc Incarnation Cross
(trường không vào đặc trưng). Mọi số dưới đây trùng cả hai engine và trùng
J0158 (perm p chênh nhẹ do seed/số hoán vị khác J0158: HD01 0,6284 vs
0,6310; HD02 0,3246 vs 0,3298; HD07 0,0480 vs 0,0477).

| Luật | test n | fired | hits | precision | coverage | nền | lift | Wilson 95% | Fisher p | perm p | q BH | Cổng |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HD01 center_Heart | 40 | 14 | 7 | 0,500 | 0,350 | 0,500 | +0,000 | [0,268; 0,732] | 0,6295 | 0,6284 | 0,6295 | KHÔNG |
| HD02 channel_21_45 | 40 | 6 | 4 | 0,667 | 0,150 | 0,500 | +0,167 | [0,300; 0,903] | 0,3307 | 0,3246 | 0,4961 | KHÔNG |
| HD07 center_Sacral | 40 | 26 | 16 | 0,615 | 0,650 | 0,500 | +0,115 | [0,425; 0,776] | 0,0479 | 0,0480 | 0,1438 | KHÔNG |

Train đối chiếu: HD01 precision 0,286 (fired 14), HD02 0,000 (5),
HD07 0,531 (32). **Kết quả cổng: 0/3 ở cả v2 lẫn v2_fixed.**

## (b) Bộ luật mới N01–N10 — EXPLORATORY trên test đã lộ, không phải kiểm chứng
| Luật | fired | hits | precision | coverage | lift | Wilson 95% | Fisher p | perm p | q BH | train prec (fired) | Cổng |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N01 Type motor→Throat | 19 | 9 | 0,474 | 0,475 | −0,026 | [0,273; 0,683] | 0,7364 | 0,7308 | 0,9455 | 0,294 (17) | KHÔNG |
| N02 Authority Ego | 1 | 0 | 0,000 | 0,025 | −0,500 | [0,000; 0,793] | 1,0000 | 1,0000 | 1,0000 | 0,000 (1) | KHÔNG |
| N03 ≥6 trung tâm định nghĩa | 12 | 7 | 0,583 | 0,300 | +0,083 | [0,320; 0,807] | 0,3655 | 0,3566 | 0,7311 | 0,600 (10) | KHÔNG |
| N04 Definition Single | 15 | 7 | 0,467 | 0,375 | −0,033 | [0,248; 0,699] | 0,7428 | 0,7418 | 0,9455 | 0,500 (16) | KHÔNG |
| N05 Profile 4/x | 6 | 5 | 0,833 | 0,150 | +0,333 | [0,436; 0,970] | 0,0909 | 0,0919 | 0,7311 | 0,400 (5) | KHÔNG |
| N06 channel_26_44 | 2 | 1 | 0,500 | 0,050 | +0,000 | [0,095; 0,905] | 0,7564 | 0,7509 | 0,9455 | 1,000 (1) | KHÔNG |
| N07 center_Throat | 28 | 15 | 0,536 | 0,700 | +0,036 | [0,358; 0,705] | 0,3655 | 0,3732 | 0,7311 | 0,429 (28) | KHÔNG |
| N08 điểm tổng hợp ≥3 | 10 | 6 | 0,600 | 0,250 | +0,100 | [0,313; 0,832] | 0,3582 | 0,3621 | 0,7311 | 0,125 (8) | KHÔNG |
| N09 center_G | 25 | 14 | 0,560 | 0,625 | +0,060 | [0,371; 0,733] | 0,2572 | 0,2571 | 0,7311 | 0,414 (29) | KHÔNG |
| N10 Profile 5/x | 6 | 0 | 0,000 | 0,150 | −0,500 | [0,000; 0,390] | 1,0000 | 1,0000 | 1,0000 | 0,600 (5) | KHÔNG |

AUC điểm tổng hợp N08 (0–5): test 0,5175, train 0,2725 — không phân biệt
được, và đảo chiều train/test. **0/10 luật mới qua cổng**; N05 precision
0,833 nhưng fired chỉ 6 (<15) và train 0,400, đúng mẫu nhiễu luật hiếm.
Không luật nào được thăng hạng; bộ luật giữ nguyên dạng đăng ký cho khung
mới (nếu còn muốn kiểm), không sửa theo các số exploratory này.
