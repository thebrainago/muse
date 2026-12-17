# TY_LE J0147 — muse05

## Mẫu

Khung UV001–UV134 (J0142, AA/A). Phân loại được theo định nghĩa đã đăng ký: n=28 (ổn định 16, bất ổn 12). Chia phân tầng (nhãn × giới), seed "J0147-20261217": train 12 (bất ổn 5), test 16 (bất ổn 7, nền đa số test 56,3%).

## Câu A — kết quả test của luật khóa

Luật khóa R12 (sao_trong_nhat_chi = 0 → bất ổn): train bắn 8/12, đúng 3, precision 37,5%, coverage 66,7%. Đây là luật duy nhất đạt ngưỡng fired_train ≥ 8 đã đăng ký nên được khóa cơ học, không phải vì precision cao.

Test một lần: bắn 8/16, đúng 4, precision 50,0%, coverage 50,0%, Wilson 95% [21,5%; 78,5%], nền 56,3%, p hoán vị lặp chọn luật = 0,477 (2000 lần). **KHÔNG ĐẠT** ≥70%: precision dưới 70%, cận dưới Wilson dưới nền, p không có ý nghĩa. Precision test thấp hơn cả nền đa số.

Số luật đã thử: 15 (R01–R15, liệt kê trong DANG_KY_TRUOC.md và LUAT_KHOA.md).

## Đường precision–coverage (mô tả, không dùng để chọn lại luật)

Bảng dưới là số liệu mô tả trên test của từng luật ứng viên — chỉ để thấy hình dạng, tuyệt đối không chọn lại luật theo bảng này (đã khóa R12 trước khi chấm):

- R01 db_xung: 0,0% (0/3), coverage 18,8%
- R02 nhật chi bị xung/hình/hại/phá: 33,3% (3/9), coverage 56,3%
- R03 phục ngâm nhật chi: 50,0% (1/2), coverage 12,5%
- R04 nhật chi bị hợp: 100% (1/1), coverage 6,3% — một ca, vô nghĩa
- R05 sao_n ≥ 2: 0,0% (0/2), coverage 12,5%
- R06 sao_n = 0: 71,4% (5/7), coverage 43,8% — nhưng train chỉ 40,0% (2/5); chọn luật này sau khi thấy test sẽ là chọn lọc hậu kiểm, bị cấm theo đăng ký
- R07 sao bị hợp đi: 50,0% (1/2), coverage 12,5%
- R08 sao nhập mộ: 50,0% (2/4), coverage 25,0%
- R12 (khóa): 50,0% (4/8), coverage 50,0%

Không có ngưỡng nào vừa precision ≥70% có Wilson dưới vượt nền vừa phủ đáng kể trên dữ liệu giữ kín; các điểm cao đều là mẫu bắn rất ít ca.

## Câu B — ứng kỳ

Tập test: 33 sự kiện, hit theo loại T1 xung 3,0%, T2 hợp 6,1%, T3 hợp can sao 6,1%, T4 phục ngâm niên 6,1%, T5 xung mộ 3,0%; hit_any 21,2% so nền năm ngẫu nhiên 18–60 là 31,3%, p hoán vị = 0,96. Toàn mẫu (mô tả): 55 sự kiện, hit_any 25,5% so nền 31,3%. Năm sự kiện thật không rơi vào năm ứng kỳ đăng ký cao hơn nền; nếu có xu hướng thì ngược chiều.
