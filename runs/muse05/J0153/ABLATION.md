# J0153 — ABLATION: Chân Thái Dương Thời vs giờ đồng hồ; Tác Công v2 vs ngũ hành thô v1

Alias: muse05. Ablation là mô tả, **không dùng để chọn luật** (10 luật đã khóa
ở commit a3bec25; phần chính ở `TY_LE.md`). Số liệu từ `results.json`, sinh bởi
`code/score.py` (chạy lại bằng `verify.py`).

## 1. Chân Thái Dương Thời (真太阳时) vs giờ đồng hồ địa phương

Trên 181 ca có cả hai trụ: đổi **trụ giờ 32 ca**, đổi **trụ ngày 3 ca**, trụ
tháng 0 ca, trụ năm 0 ca. Tức hiệu chỉnh kinh độ chủ yếu dịch trụ giờ, hiếm khi
đẩy qua ranh giới ngày (23h theo quy ước engine), và không ca nào đổi tháng/năm
trong mẫu này.

Precision/coverage trên test (cùng 10 luật, cùng nhãn; mẫu có nhãn sau lọc theo
từng cách tính trụ):

| Luật | CTDT precision | CTDT cov (fired) | Giờ đồng hồ precision | Giờ đồng hồ cov (fired) |
|---|---|---|---|---|
| MP01 | 60,0% | 11,9% (5) | 60,0% | 11,9% (5) |
| MP02 | 57,1% | 16,7% (7) | 50,0% | 14,3% (6) |
| MP03 | — | 0,0% (0) | — | 0,0% (0) |
| MP04 | 28,6% | 16,7% (7) | 40,0% | 11,9% (5) |
| MP05 | 100,0% (1 ca) | 2,4% (1) | 100,0% (1 ca) | 2,4% (1) |
| MP06 | 15,4% | 58,2% (39) | 12,8% | 58,2% (39) |
| MP07 | 92,2% | 76,1% (51) | 92,5% | 79,4% (53) |
| MP08 | 62,5% | 88,9% (8) | 62,5% | 88,9% (8) |
| MP09 | 33,3% | 100,0% (9) | 33,3% | 100,0% (9) |
| MP10 | 46,2% | 61,9% (26) | 45,8% | 57,1% (24) |

Nhận xét: đổi cách tính giờ chỉ làm thay đổi nhỏ ở MP02/MP04/MP06/MP07/MP10;
không luật nào đổi trạng thái ĐẠT/KHÔNG ĐẠT (vẫn 0/10 đạt ở cả hai cách).
Lưu ý 32 ca thiếu tọa độ bị loại ở cả hai cách (cột trụ giờ đồng hồ cũng trống
ở các ca đó trong file J0152), nên phép so này là trên cùng một tập ca.

## 2. Tác Công v2 vs ngũ hành thô v1

Định nghĩa "thô" (ghi trong `code/score.py`, hàm `fired_v1_tho`, viết trước khi
chạy ablation): giữ nguyên các quan hệ cặp (khắc can/chi, xung, hợp, khố mở
bằng xung, hiện diện Lộc, chuỗi sinh Thực→Tài→Quan theo ngũ hành) nhưng **bỏ
phân loại Chủ/Tân và bỏ lọc Thể** — tức bản thô kiểu đếm quan hệ/ngũ hành của
thang lực v1 đợt 1 (J0145), không dùng cấu trúc Tác Công (做功) của engine v2.

| Luật | v2 CTDT precision | v2 cov (fired) | v1 thô precision | v1 thô cov (fired) |
|---|---|---|---|---|
| MP01 | 60,0% | 11,9% (5) | 0,0% | 4,8% (2) |
| MP02 | 57,1% | 16,7% (7) | 55,6% | 42,9% (18) |
| MP03 | — | 0,0% (0) | — | 0,0% (0) |
| MP04 | 28,6% | 16,7% (7) | 28,6% | 16,7% (7) |
| MP05 | 100,0% (1 ca) | 2,4% (1) | — | 0,0% (0) |
| MP06 | 15,4% | 58,2% (39) | 11,8% | 76,2% (51) |
| MP07 | 92,2% | 76,1% (51) | 90,6% | 95,2% (64) |
| MP08 | 62,5% | 88,9% (8) | 66,7% | 66,7% (6) |
| MP09 | 33,3% | 100,0% (9) | 25,0% | 44,4% (4) |
| MP10 | 46,2% | 61,9% (26) | 45,8% | 57,1% (24) |

Nhận xét: bản thô bắn rộng hơn ở MP02/MP06/MP07 nhưng precision không cải
thiện (MP07 vẫn chỉ là dự đoán lớp đa số 0 với nền 91,0%). MP03 không bắn ca
nào ở cả ba biến thể: điều kiện "có cướp tài và không có chế công của Chủ"
(kể cả bản thô "không cặp khắc nào") thực tế không xảy ra trên test — luật
này cần đăng ký lại khác nếu muốn kiểm tiếp, nhưng việc đó thuộc job khác.

## Kết luận ablation

Cả hai trục ablation (cách tính giờ; cấu trúc Tác Công v2 vs thô v1) đều không
làm luật nào đạt tiêu chí. Kết quả âm tính của phần chính không phải do chọn
sai cách tính giờ hay do lớp cấu trúc Tác Công — trên mẫu hiện có, 10 luật cổ
điển đã đăng ký đều không vượt nền trên test khóa ở mọi biến thể.
