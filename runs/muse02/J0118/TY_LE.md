# J0118 — TỶ LỆ NỀN VÀ HOÁN VỊ

Mẫu chấm được: 112 người cho cả ba kết cục (không ca KHONG_KIEM_DUOC). Tỷ lệ nền = max(p, 1−p) theo đăng ký; nền 50% ghi kèm để đối chiếu. Hoán vị: xáo trộn cặp (R, CHE_THAN) giữa các người 1000 lần, seed 20261218; p = (số lần hoán vị ≥ quan sát + 1)/1001; phân vị 95% kiểm tra bằng chạy lại cùng seed — khớp ở cả ba giả thuyết.

## Bảng chính

| Giả thuyết | Kết cục | CO thật | Nền max(p,1−p) | Nền 50% | Tỷ lệ đúng | Hoán vị TB | Hoán vị 95% | p | Đạt? |
|---|---|---|---|---|---|---|---|---|---|
| H1: R ≥ 0,55 | O_QUYEN | 22/112 = 19,6% | 80,4% | 50% | 62/112 = 55,4% | 53,4% | 58,9% | 0,3956 | Không |
| H2: CHE_THAN = 1 | O_MAT60 | 39/112 = 34,8% | 65,2% | 50% | 58/112 = 51,8% | 52,8% | 60,7% | 0,6673 | Không |
| H3: R ≥ 0,55 | O_TAI | 32/112 = 28,6% | 71,4% | 50% | 60/112 = 53,6% | 52,3% | 58,9% | 0,4625 | Không |

Cả ba tỷ lệ đúng đều nằm dưới nền max(p,1−p) và trong vùng hoán vị thường (dưới phân vị 95%). Ngay cả so với nền 50%, khoảng cách chỉ 1,8–5,4 điểm và không vượt hoán vị.

## Ma trận nhầm lẫn

| Giả thuyết | TP | FP | FN | TN | Độ nhạy | Độ đặc hiệu | Giá trị dự đoán dương |
|---|---|---|---|---|---|---|---|
| H1 | 11 | 39 | 11 | 51 | 50,0% | 56,7% | 22,0% (gốc 19,6%) |
| H2 | 15 | 30 | 24 | 43 | 38,5% | 58,9% | 33,3% (gốc 34,8%) |
| H3 | 15 | 35 | 17 | 45 | 46,9% | 56,2% | 30,0% (gốc 28,6%) |

Giá trị dự đoán dương gần bằng tỷ lệ CO gốc ở cả ba: gắn cờ theo chỉ số gần như không thay đổi xác suất kết cục.

## AUC (mô tả liên tục, không thay tiêu chí)

- R → O_QUYEN: 0,564. R → O_TAI: 0,463. (Điểm quan sát − điểm ấn) → O_MAT60: 0,434.
- Hai AUC dưới 0,5 nghĩa là chiều liên hệ quan sát được ngược chiều giả thuyết.

## Độ nhạy

| Biến thể | H1 | H3 | Nền tương ứng |
|---|---|---|---|
| Ngưỡng R 0,50 | 56/112 = 50,0% | 54/112 = 48,2% | 80,4% / 71,4% |
| Ngưỡng R 0,60 | 68/112 = 60,7% | 64/112 = 57,1% | 80,4% / 71,4% |
| Không điều chỉnh hợp/xung | 65/112 = 58,0% | 61/112 = 54,5% | 80,4% / 71,4% |
| Loại 39 ca biên giới O_TAI | — | 40/73 = 54,8% | 76,7% (mẫu con) |

MAU_THUAN năm mất phía còn lại (P043: 1939; P086: 2004; P106: 1995) không đổi O_MAT60 của ca nào.

## Tách nhóm

| Nhóm | n | H1 | H2 | H3 |
|---|---|---|---|---|
| Có giờ sinh | 17 | 58,8% | 41,2% | 58,8% |
| Ba trụ | 95 | 54,7% | 53,7% | 52,6% |
| Nữ | 44 | 50,0% | 54,5% | 43,2% |
| Nam | 68 | 58,8% | 50,0% | 60,3% |
| J0084 | 15 | 53,3% | 53,3% | 60,0% |
| J0085 | 16 | 68,8% | 50,0% | 56,2% |
| J0107 | 24 | 54,2% | 50,0% | 45,8% |
| J0113 | 18 | 50,0% | 50,0% | 55,6% |
| Đối chứng J0108 | 12 | 58,3% | 58,3% | 58,3% |
| J0117 | 27 | 51,9% | 51,9% | 51,9% |

Nhóm con chỉ mô tả; không nhóm nào được chọn hậu nghiệm làm tiêu chí.
