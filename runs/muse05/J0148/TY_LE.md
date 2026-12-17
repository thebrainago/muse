# TY_LE J0148 — muse05

Đường precision–coverage: vì mọi bộ lọc đều có 0 lần trúng đúng năm trên cả train lẫn test, đường cong suy biến thành một điểm (precision 0% ở mọi ngưỡng coverage) — ghi đúng như vậy, không vẽ đường cong giả.

## Train (706 ca–năm, 0 năm sự kiện)
| Bộ lọc | Bắn | Trúng | Precision | Coverage |
|---|---|---|---|---|
| R01 | 16 | 0 | 0,0% | — (0 sự kiện) |
| R02 | 17 | 0 | 0,0% | — |
| R03 | 2 | 0 | 0,0% | — |
| R04 | 13 | 0 | 0,0% | — |
| R05 | 4 | 0 | 0,0% | — |
| R06 | 4 | 0 | 0,0% | — |
| R07 | 1 | 0 | 0,0% | — |
| R08 | 0 | 0 | — | — |
| R09 | 19 | 0 | 0,0% | — |
| R10 | 10 | 0 | 0,0% | — |
| R11 | 1 | 0 | 0,0% | — |
| R12 | 1 | 0 | 0,0% | — |

## Test (665 ca–năm, 5 năm sự kiện; bộ khóa R01 in đậm)
| Bộ lọc | Bắn | Trúng | Precision | Coverage |
|---|---|---|---|---|
| **R01 (khóa)** | **17** | **0** | **0,0%** | **0,0%** |
| R02 | 16 | 0 | 0,0% | 0,0% |
| R03 | 0 | 0 | — | 0,0% |
| R04 | 9 | 0 | 0,0% | 0,0% |
| R05 | 5 | 0 | 0,0% | 0,0% |
| R06 | 7 | 0 | 0,0% | 0,0% |
| R07 | 14 | 0 | 0,0% | 0,0% |
| R08 | 0 | 0 | — | 0,0% |
| R09 | 27 | 0 | 0,0% | 0,0% |
| R10 | 22 | 0 | 0,0% | 0,0% |
| R11 | 0 | 0 | — | 0,0% |
| R12 | 1 | 0 | 0,0% | 0,0% |

Nền test 0,75% (5/665); Wilson 95% của R01 trên test [0,0%; 18,4%]; p hoán vị = 1,000 (2000 lần). Không bộ lọc nào đạt bất kỳ tiêu chí nào trong 4 tiêu chí ≥ 70%. Số bộ lọc đã thử: 12 (mức đa so sánh ghi ở đây).
