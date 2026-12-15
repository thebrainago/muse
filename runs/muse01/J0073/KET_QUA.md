# J0073 Kết quả backtest đề xuất sửa hệ tín hiệu

Chỉ mô phỏng trên dữ liệu đã làm sạch `data/research_2026-12/`, không kết nối tài khoản giao dịch.

## Baseline dựng lại
Ghép ARM/ENTER đầu tiên theo `signal_id` với CLOSE, điểm theo `close_level` (mức TP/SL), BUY = đóng−vào, SELL = vào−đóng. Loại 3 đóng theo bias (không giá đóng), 1 CLOSE trùng X0812-05 sau đóng bias, 1 CLOSE S0812-06 không có tin vào.

| Cách thử | Lệnh | WR | Điểm | Max DD |
|---|---:|---:|---:|---:|
| close_level, toàn bộ đến 15/12 16:27 | 62 | 46.8% | +70.5 | -18.4 |
| close_price thị trường | 62 | 46.8% | +73.7 | -19.0 |
| r_mult × khoảng SL | 62 | 46.8% | +66.2 | -17.4 |
| close_level, trước lệnh cuối X1512-12 | 61 | 45.9% | +66.7 | -18.4 |
| r_mult × SL, trước lệnh cuối | 61 | 45.9% | +62.5 | -17.4 |
| Baseline đề bài | 61 | 52% | +64.8 | — |

Số lệnh 61 khớp nếu snapshot trước X1512-12 đóng 15/12 16:27; điểm đề bài nằm giữa hai cách close_level và r×SL. WR 52% không dựng lại được theo thắng/tổng (28/61) — có thể định nghĩa WR khác (loại hòa vốn cho 28/52=53.8%). Không chỉnh số cho khớp; dùng định nghĩa close_level 62 lệnh làm baseline so sánh nội bộ. Vùng ⭐ đề bài 25 lệnh +45.4 khớp số lệnh zone_star+dca trước lệnh cuối (25), điểm dựng lại +47.3 level / +43.1 r×SL. Breakout 31 lệnh khớp, +16.8 level / +16.4 r×SL (đề bài +16.4).

## (a) Bỏ lệnh vàng phiên Mỹ
| Phương án | Lệnh | WR | Điểm | Max DD | Chênh |
|---|---:|---:|---:|---:|---:|
| Baseline | 62 | 46.8% | +70.5 | -18.4 | 0 |
| Bỏ XAU MY | 43 | 53.5% | +89.4 | -12.3 | +18.9 |
| Chỉ bỏ XAU MY ngược bias | 52 | 46.2% | +73.8 | -19.3 | +3.3 |
| Tập XAU MY bị bỏ | 19 | 31.6% | -18.9 | -31.6 | — |

**Khuyến nghị: nên thử áp dụng bỏ XAU phiên MY** (hoặc giảm lot mạnh) — tập này lỗ rõ, WR thấp, DD sâu; biến thể chỉ ngược bias cải thiện ít hơn nhiều nên vấn đề là cả phiên, không chỉ ngược bias. Mẫu 19 lệnh/2 tuần, cần theo dõi thêm.

## (b) Vùng ⭐ so breakout
| Phương án | Lệnh | WR | Điểm | Max DD | Chênh |
|---|---:|---:|---:|---:|---:|
| Tất cả | 62 | 46.8% | +70.5 | -18.4 | 0 |
| Chỉ zone_star | 12 | 41.7% | +20.4 | -6.5 | -50.1 |
| Chỉ breakout | 31 | 48.4% | +16.8 | -13.9 | -53.7 |
| zone_star+dca | 26 | 46.2% | +51.1 | -14.5 | -19.4 |
| Chỉ dca | 14 | 50.0% | +30.7 | -11.3 | -39.8 |
| Chỉ engine_E | 5 | 40.0% | +2.6 | -10.6 | -67.9 |
| Bỏ engine_E | 57 | 47.4% | +67.9 | -25.5 | -2.6 |

Điểm/lệnh: zone+dca 1.97, zone_star 1.70, dca 2.19, breakout 0.54, engine_E 0.52. **Khuyến nghị: không bỏ breakout hẳn** (vẫn dương, nhiều lệnh), nhưng ưu tiên lot cho zone/dca, giảm lot breakout/engine_E. Engine_E mẫu 5 lệnh quá nhỏ.

## (c) TP 5 điểm cho x1 (demo 01–09/12)
26 lệnh OUT x1, lãi demo +441.32, tổng điểm (profit/(lot×100)) +123.6. 9 lệnh kết thúc ≥+5 điểm, 17 lệnh <+5. Không có dữ liệu giá trong lệnh đáng tin để biết 17 lệnh kia có chạm +5 rồi quay đầu hay không (giá tín hiệu he không khớp đường giá lệnh khi đối chiếu). Trên tập xác định được: chốt TP5 cho 9 lệnh ≥5 cho +45.0 điểm thay vì phần của chúng trong tổng; nếu giả định 17 lệnh còn lại không đổi, tổng còn +45.8 so +123.6.
**Khuyến nghị: không nên TP5 cứng** trên bằng chứng này — nó cắt các lệnh thắng lớn của rổ x1; cần dữ liệu nến trong lệnh để kết luận chắc.

## (d) Lỗi tin đóng SL/BE
9 tin hòa vốn ghi "chạm SL" với r_mult âm (-0.0 đến -1.1R, X0212-02 -1.1R): theo close_level điểm = 0.0 đúng hòa vốn, theo r×SL = -7.1 điểm. 3 tin đóng theo bias, 2 tin ghi -10.0R (X0912-26, X1012-07) là lỗi hiển thị, không giá đóng nên không tính điểm được. Không có tin sai dấu kết quả. Đề bài +27.3→+56.9 (chênh 29.6) lớn hơn chênh dựng lại từ 9 tin BE (7.1 điểm r×SL), nên phần còn lại có thể do cách tính cũ dùng SL gốc trước dời — dữ liệu làm sạch không đủ để dựng lại toàn bộ.
**Khuyến nghị: nên sửa hiển thị** — tin BE ghi rõ SL đã dời về hòa vốn và R=0, tin bias không ghi -10.0R; đây là lỗi báo cáo, không phải lỗi vào lệnh.

## (e) Trần lot US500 / rổ u13 (chỉ mô phỏng)
575 tín hiệu US500 bị bỏ vì `tran_lot` 04/12 19:39 UTC đến 14/12 21:14 UTC: up1 328, u2 176, up2 55, u12 16; gộp theo đợt liên tục cùng hệ/chiều cách ≤3 phút = 218 đợt. Trần 11.40 chiếm 530 tín hiệu (45 đầu trần 14.00), lot đang giữ 10.02 chiếm 461 tín hiệu. Không suy ra được kết quả nếu vào lệnh vì không có quy tắc thoát/giá sau đó cho từng tín hiệu bị bỏ trong dữ liệu.
**Khuyến nghị: cần thêm dữ liệu / mô phỏng có quy tắc thoát** trước khi giải phóng trần; số tín hiệu bị chặn là lớn và tập trung up1, nên đây là nút thắt thật, nhưng chưa chứng minh các lệnh bị bỏ sẽ lãi.

## Giới hạn
Mẫu 2 tuần, 62 lệnh Telegram; demo deals chỉ 01–09/12; điểm không trọng số lot; max DD theo thứ tự đóng lệnh.
