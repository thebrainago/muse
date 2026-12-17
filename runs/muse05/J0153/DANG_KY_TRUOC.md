# J0153 — ĐĂNG KÝ TRƯỚC: tối đa 10 luật cổ điển Manh Phái trên test khóa

Alias: muse05. Đăng ký ngày 2026-12-17 (UTC ~12:10), **trước khi tính bất kỳ
thống kê kết cục nào của 10 luật dưới đây**. File này được commit + push riêng
trước bước khóa/chấm test. Mọi thay đổi sau đó phải vào `DANG_KY_BO_SUNG.md`
(commit trước khi xem kết quả liên quan) và tính là phép kiểm thêm.

## Câu hỏi

Trong ≤10 luật lấy thẳng từ giáo lý cổ điển Manh Phái (định nghĩa bằng code qua
`shared/manhphai_v2.py` của J0151), luật nào — nếu có — đạt đồng thời
`precision ≥ 70%`, `n_fired ≥ 15`, cận dưới Wilson 95% > nền, `FDR q < 0,05`
trên **test khóa** của bộ mẫu J0152? Đợt 1 (J0145–J0150) dò hàng trăm–hàng nghìn
luật trên mẫu nhỏ và luật tốt nhất trên train rơi về mức nền trên test
(J0146 R10: test 50,0%, nền 52,2%). Đợt 2 đổi cách: ít luật, đăng ký trước.

## Đầu vào và cách dùng

- `shared/datasets/adb_master_400.csv` (J0152, **partial: n=213**, mục tiêu
  ≥400 chưa đạt vì astro.com bị Cloudflare chặn harvest ca AA mới — xem
  `runs/muse05/J0152/SUMMARY.md`). Cột `split` dùng **nguyên văn**, không chia lại.
- `shared/manhphai_v2.py` (J0151): `analyze(can, chi)` + `to_features()`.
  Tứ trụ chính lấy từ cột `tru_chan_thai_duong` (Chân Thái Dương Thời 真太阳时).
  Ca không có trụ Chân Thái Dương Thời (thiếu tọa độ/múi giờ) bị **loại khỏi
  phân tích chính** và đếm riêng (không tính là "không bắn").
- Bốn bài toán/nhãn của J0152: (a) `giau_lon`, (b) `hon_nhan`, (c) `tho`,
  (d) `tai_tieng`. Nhãn trống = ca không có nhãn của bài đó, loại khỏi mẫu của
  bài đó. Số ca có nhãn theo split đã công bố ở J0152 (`THONG_KE_SPLIT.md`);
  **số liệu theo từng luật chưa hề được tính trước đăng ký này**.
- **n_test kỳ vọng < 200** (J0152: test=109 ca tổng, chưa lọc theo nhãn từng
  bài và chưa loại ca thiếu Chân Thái Dương Thời). Ghi rõ: tiêu chí
  "n_test ≥ 200" của đề **không đạt ngay từ thiết kế mẫu hiện có**; vẫn chấm
  một lần trên test khóa và báo cáo trung thực, nộp `partial` nếu thiếu mẫu.

## 10 luật đăng ký (mỗi luật × một bài toán × một hướng; tổng ≤10 phép kiểm chính)

Thuật ngữ: Chủ (主) = Nhật trụ + Thời trụ; Tân (宾) = Niên trụ + Nguyệt trụ;
Thể = Tỷ Kiếp + Ấn + Lộc nhật can (định nghĩa engine J0151, `QUY_UOC.md` §3).
Nguồn sách chung cho Tác Công (做功/作功): mục lục
`manh-phai-trung-cao-cap-giang-nghia` mục 作功 (Chế công/Hợp công/Hóa công theo
cặp can–chi, tr.36–38 của bản mục lục như J0151 ghi) và các ví dụ
"穿/沖/合做功" trong `manh-phai-2022-bac-kinh-cao-cap`; định nghĩa Khai Mộ/Khố
(开库) và Phản Cục/Phá Công theo `QUY_UOC.md` §4 của J0151. Trang riêng từng
luật chưa đối chiếu thêm trong đợt này — ghi ở `KHOANG_TRONG.md`, không bịa trang.

| Mã | Phát biểu cổ điển | Định nghĩa bằng code (điều kiện bắn) | Bài | Hướng |
|---|---|---|---|---|
| MP01 | Tài Khố được khai (開庫) ở Chủ thì tài tụ: khố Thìn/Tuất/Sửu/Mùi tàng chính là Tài (chính/thiên tài theo nhật can), nằm ở Chủ, được mở bằng Xung/Hình | ∃ mục trong `khai_kho`: `loai_kho=="Tai Kho"`, `ben_kho=="chu"`, `da_mo==True` | a giàu lớn | bắn → 1 |
| MP02 | Thực/Thương (食傷) chế Quan Sát (官殺) có công của Chủ: bên Chủ khắc được Quan/Sát | ∃ mục `che_cong` có `tinh_la_cong_chu==True` mà lục thân của đối tượng ∈ {`chinh_quan`,`that_sat`} (can: `luc_than(can đối tượng)`; chi: `el_luc_than(hành chi đối tượng)`) | a giàu lớn (proxy thành tựu/quyền) | bắn → 1 |
| MP03 | Tỷ Kiếp đoạt Tài (劫財奪財) không có chế thì hao tài, không giàu lớn | ∃ can ≠ nhật can có `luc_than=="cuop_tai"` **và** `n_che_chu==0` (không có chế công của Chủ) | a giàu lớn | bắn → 0 |
| MP04 | Lộc (祿) của nhật can hiện diện và không bị Xung phá thì thân an, thọ | chi Lộc của nhật can (`the_dung.loc_cua_nhat_can`) có mặt trong 4 chi, và không chi nào khác Xung với chi Lộc đó (`BR_XUNG`) | c thọ | bắn → 1 |
| MP05 | Ấn Khố (印庫) được khai ở Chủ thì có chỗ dựa dưỡng thân | ∃ mục `khai_kho`: `loai_kho=="An Kho"`, `ben_kho=="chu"`, `da_mo==True` | c thọ | bắn → 1 |
| MP06 | Tân–Chủ phản cục (反局): Tân chế vào phía Chủ thuộc Thể thì cục đảo chiều bất lợi | `n_tan_che_chu ≥ 1` (có mục `phan_cuc` loại `tan_che_chu`) | d tai tiếng/tù | bắn → 1 |
| MP07 | Chủ chế công nhiều (tự lực làm chủ cục) thì ít tai tiếng | `n_che_chu ≥ 2` | d tai tiếng/tù | bắn → 0 |
| MP08 | Hợp công (合功) của Chủ: hợp can/chi có phía Chủ thì quan hệ hòa ổn | `n_hop_chu ≥ 1` | b hôn nhân ổn định | bắn → 1 |
| MP09 | Phá công (破功): hợp/chế bị phá thì quan hệ bất ổn | `n_phan_cuc ≥ 1` | b hôn nhân ổn định | bắn → 0 |
| MP10 | Hóa công (化功) chuỗi Thực Thương sinh Tài sinh Quan có phía Chủ thì thành tựu thông suốt | `n_hoa_thuc_sinh_tai_sinh_quan ≥ 1` | a giàu lớn | bắn → 1 |

Phân bổ: a×4 (MP01, MP02, MP03, MP10), b×2 (MP08, MP09), c×2 (MP04, MP05),
d×2 (MP06, MP07). Mỗi luật chỉ một hướng đã đăng ký; "bắn" = dự đoán lớp của
hướng, "không bắn" = dự đoán lớp ngược lại.

## Khóa và chấm một lần

1. `LUAT_KHOA.md`: 10 luật nguyên văn như bảng trên.
2. `DU_DOAN_TEST.csv`: dự đoán từng luật cho từng ca **test** (kể cả không bắn),
   sinh từ đặc trưng (không ghép nhãn test). Commit + push riêng hai file này
   **trước** khi ghép nhãn.
3. Sau đó chấm test đúng một lần: với từng luật báo n_test (ca có nhãn của bài),
   n_fired, precision (trong ca bắn, tỷ lệ nhãn đúng bằng lớp dự đoán),
   coverage (n_fired/n_test), nền (tỷ lệ lớp mà luật dự đoán trên các ca có nhãn
   của bài đó trong test), Wilson 95% CI của precision, p hoán vị (xáo nhãn
   trong test 10.000 lần, seed cố định từ sha256 của chuỗi `J0153-20261217`),
   q Benjamini–Hochberg trên toàn bộ 10 phép kiểm. Báo thêm số train tương ứng.
4. Tiêu chí ĐẠT một luật (đồng thời): precision ≥ 70%, n_fired ≥ 15, cận dưới
   Wilson > nền, q < 0,05.

## Ablation (mô tả, không dùng để chọn luật)

- Chân Thái Dương Thời vs giờ đồng hồ: chạy lại đúng 10 luật trên cột
  `tru_gio_dong_ho`; báo số ca đổi trụ giờ/ngày/tháng và precision/coverage từng
  luật ở hai cách.
- Tác Công v2 vs ngũ hành thô v1: chạy lại các đặc trưng tương đương theo thang
  lực/ngũ hành v1 của J0145 (`runs/muse05/J0145/code/`) — cụ thể: đếm ngũ hành
  can+chi thô và điểm lực v1 tối đa của bên chế, thay cho cấu trúc Tác Công;
  so sánh precision/coverage. Chi tiết định nghĩa tương đương ghi trong
  `ABLATION.md` trước khi chạy phần ablation này.

## Cấm và trung thực

- **Cấm dò lưới** hàng trăm/hàng nghìn tổ hợp; tổng phép kiểm chính ≤10 như trên.
  Được xem phân bố đặc trưng trên train để biết luật có bắn đủ không, nhưng
  không thay luật sau khi xem kết cục; thay đổi phải vào `DANG_KY_BO_SUNG.md`
  trước khi mở test và tính là phép kiểm thêm.
- Chỉ dùng dữ liệu thật của J0152; không bịa ca/trụ/nhãn/trang sách. Không đạt
  thì ghi đúng số thật. Không lặp phép kiểm U2/G1 đã đóng (J0140/J0143).
- `verify.py` phải chạy lại từ `shared/` và tái tạo đúng các số trong `TY_LE.md`.
