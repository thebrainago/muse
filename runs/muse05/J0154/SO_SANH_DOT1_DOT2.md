# J0154 — SO SÁNH ĐỢT 1 (J0145–J0150) VS ĐỢT 2 (J0151–J0153) (muse05)

Số đợt 1 trích từ SUMMARY của chính các job đó (đã đọc trực tiếp trên repo),
đợt 2 từ J0151/J0152/J0153 + kiểm toán `KIEM_TOAN.md`.

## Bảng kết quả luật khóa

| Job | Mẫu | Cách chọn luật | Luật khóa | Test: precision (bắn) | Coverage | Nền | p | Đạt ≥70%? |
|---|---|---|---|---|---|---|---|---|
| J0145 | 100 AA/A (train56/test44) | thử 167 luật train | luc_hop ≥16 | 100% (3/44) | 6,8% | 52,3% | 0,0967 | Không (bắn 3 ca) |
| J0146 | 80 AA/A (train34/test46) | thử 20 luật train | R10 tai_ve_chu_hop | 50,0% (6/12) | 26,1% | 52,2% | 0,5617 | Không |
| J0147 | 28 ca (train12/test16) | khóa trên train | R12 | 50,0% (8/16) | 50,0% | 56,3% | 0,477 | Không (partial) |
| J0148 | 29 người, 5 sự kiện | tie-break đã đăng ký (train 0 sự kiện) | R01 | 0,0% (0/17 ca–năm) | 0,0% | 0,75% | 1,000 | Không (partial) |
| J0149 | 35 công ty (train18/test17) | thử 79 luật train | luc_hop ≤3 | 36,4% (11/17) | 64,7% | 76,5% | 0,1389 | Không (partial) |
| J0150 | phát triển 135, xác nhận 44 mới | thử 5.874 luật | luc_hop≥13 & luc_che≥11 | xác nhận bắn 0 ca | 0% | — | — | Không (partial) |
| J0153 | 213 ca (test theo bài 42/9/42/67) | **≤10 luật cổ điển đăng ký trước**, FDR | MP01–MP10 | cao nhất có ý nghĩa thực tế: MP01 60,0% (3/5); MP07 92,2% = nền 91,0% | 2,4–100% tùy luật | theo bài | q nhỏ nhất 0,299 (MP06) | **Không luật nào (0/10)** |

## Khác biệt phương pháp

- **Số luật thử**: đợt 1 dò 20–5.874 luật trên train (J0150: 5.874) nên "luật
  tốt nhất" chịu winner's curse nặng — J0150 phát triển 90% precision rơi
  xuống bắn 0 ca ở tập xác nhận mới. Đợt 2 đăng ký ≤10 luật từ giáo lý trước
  khi chạm kết cục, khóa dự đoán trước khi ghép nhãn (thứ tự commit đã kiểm
  toán), hiệu chỉnh FDR (q) cho cả 10 phép kiểm.
- **Engine**: đợt 1 dùng thang lực v1 (điểm nguyên theo cặp trụ). Đợt 2 có
  engine v2 (J0151): Chân Thái Dương Thời (kinh độ + EoT), Tân–Chủ
  (宾主), Thể–Dụng (体用), Tác Công (作功) Chế/Hợp/Hóa/Khai Khố/Phản Cục,
  16 unit test pass, 15/15 trụ khớp sxtwl trên ca AA kiểm chứng.
- **Mẫu**: đợt 2 lớn hơn (213 vs 28–135) và có split khóa theo tầng, nhưng
  vẫn partial: hon_nhan 19 ca có nhãn, tai_tieng dương 10 ca, 32 ca thiếu
  Chân Thái Dương Thời. Đợt 1 cũng partial ở J0147–J0150 vì thiếu ca/sự kiện.
- **Tác động Chân Thái Dương Thời** (ablation J0153): đổi trụ giờ 32/181 ca,
  trụ ngày 3 ca, tháng/năm 0 ca; không luật nào đổi trạng thái đạt/không đạt.
- **Tác động Tác Công v2 vs thô v1** (ablation J0153): bản thô bắn rộng hơn
  nhưng precision không cải thiện; vẫn 0/10 đạt. Cấu trúc Tác Công không phải
  nguyên nhân của kết quả âm tính trên mẫu này.

## Kết luận so sánh

Cả hai đợt đều **không có luật nào đạt chuẩn promote**. Khác biệt là chất
lượng quy trình: đợt 1 cho thấy các luật "đẹp trên train" sụp đổ ngoài mẫu khi
dò nhiều (J0150 là bằng chứng rõ nhất); đợt 2 loại bỏ được cơ chế tự lừa đó
bằng đăng ký trước + khóa + FDR, và kết quả âm tính của đợt 2 đáng tin hơn —
10 luật cổ điển được chọn cẩn thận nhất vẫn không vượt nền trên test khóa.
Điểm nghẽn chung của cả hai đợt là **dữ liệu** (ca AA/A có giờ chính xác và
nhãn sự kiện hiếm), không phải thuật toán chọn luật.
