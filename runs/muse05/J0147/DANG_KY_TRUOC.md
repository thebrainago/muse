# DANG_KY_TRUOC J0147 — muse05, 2026-12-17

Đăng ký trước khi tra kết cục hôn nhân. File này được commit và push riêng trước mọi bước tra cứu/thu thập nhãn. Luật khóa (LUAT_KHOA.md) và dự đoán test (DU_DOAN_TEST.csv) sẽ được commit/push riêng trước khi chấm test một lần.

## Câu hỏi

- (A) Ổn định hôn nhân: đặc trưng lá số Mạnh Phái có điều kiện nào dự đoán hôn nhân bất ổn với precision ngoài mẫu (test giữ kín) ≥ 70%, Wilson dưới > nền, p hoán vị < 0,05, coverage ≥ 20% hoặc bắn ≥ 10 ca test (lấy điều kiện lớn hơn) không?
- (B) Ứng kỳ: năm cưới/ly hôn thật có rơi vào năm lưu niên xung/hợp nhật chi, hợp sao phối ngẫu, phục ngâm niên, xung mộ sao… cao hơn nền năm ngẫu nhiên (tuổi 18–60) của chính người đó không?

## Khung mẫu và định nghĩa kết cục (đăng ký trước khi xem kết cục)

- Khung: 134 ứng viên UV001–UV134 trong `runs/muse02/J0142/KHUNG_MAU.csv` (Astro-Databank hạng AA/A, có ngày+giờ sinh). Khung này lập độc lập với kết cục hôn nhân.
- Giới tính và dữ kiện hôn nhân lấy từ Wikipedia/Wikidata công khai (trang tiểu sử; Wikidata P26 kèm ngày bắt đầu/kết thúc khi có). Mỗi ca ghi URL nguồn trong MAU.csv.
- Nhãn A (nhị phân): bất ổn = 1 nếu (i) có ≥ 1 lần ly hôn có năm công khai, hoặc (ii) ≥ 3 lần cưới. Ổn định = 0 nếu đúng 1 lần cưới, không ly hôn, hôn nhân kéo dài ≥ 25 năm (năm kết thúc − năm bắt đầu ≥ 25, kết thúc do mất của vợ/chồng hoặc của mệnh chủ) .
- Loại khỏi mẫu (ghi trong KHOANG_TRONG.md): chưa từng cưới; 1 lần cưới < 25 năm mà mệnh chủ còn sống (chưa phân loại được); 2 lần cưới không ly hôn (hôn nhân trước kết thúc do mất); thiếu năm cưới công khai.
- Mục tiêu n ≥ 80 ca phân loại được. Nếu < 80: nộp status partial, vẫn làm A+B trên số có được, ghi rõ.

## Đặc trưng lá số (tính bằng code từ dữ kiện sinh)

Tứ trụ bằng sxtwl (can chi năm/tháng theo tiết lệnh, ngày, giờ theo công thức J0145). Định nghĩa:

- db_xung / db_hinh / db_hai / db_pha / db_hop: nhật chi (địa chi trụ ngày) bị xung (6 cặp xung), hình (tam hình Sửu-Mùi-Tuất, Dần-Tỵ-Thân từng cặp, Tí-Mão, tự hình khi nhật chi lặp), hại/xuyên (6 cặp hại), phá (6 cặp phá), hợp (6 cặp lục hợp) bởi địa chi của trụ năm/tháng/giờ.
- db_phuc_am: có trụ khác có cùng địa chi với nhật chi. can_day_phuc_am: có trụ khác có cùng thiên can với nhật can.
- Sao phối ngẫu: nam lấy Tài (hành khắc được hành của nhật chủ: mộc khắc thổ, hỏa khắc kim, thổ khắc thủy, kim khắc mộc, thủy khắc hỏa); nữ lấy Quan Sát (hành khắc nhật chủ). Đếm trên 4 thiên can hiển thị (sao_n), và trong tàng can của nhật chi (sao_trong_nhat_chi).
- sao_nhap_mo: địa chi mộ của hành sao phối ngẫu (mộc→Mùi, hỏa→Tuất, thổ→Thần, kim→Sửu, thủy→Thần) xuất hiện trong tứ trụ. db_la_mo_sao: chính nhật chi là mộ đó.
- sao_bi_hop_di: một thiên can sao phối ngẫu hợp ngũ hợp với thiên can khác không phải nhật can.
- ty_kiep_tranh_tai (nam): có thiên can thuộc hành của nhật chủ (tỷ/kiếp) đồng thời có Tài.
- hon_tap_quan_sat (nữ): đồng thời có chính quan (khắc nhật chủ, khác âm dương) và thất sát (khắc nhật chủ, cùng âm dương) trên 4 thiên can.
- luc_hop, luc_che, luc_xung, che_sach theo thang lực v1 của J0145 (code dùng lại).
- gioi: nam/nữ theo tiểu sử công khai.

## Ứng viên quy tắc câu A (dự đoán bất ổn = 1; tối đa 15, không thêm sau khi thấy dữ liệu)

- R01 db_xung
- R02 db_xung hoặc db_hinh hoặc db_hai hoặc db_pha
- R03 db_phuc_am
- R04 db_hop
- R05 sao_n ≥ 2
- R06 sao_n = 0
- R07 sao_bi_hop_di
- R08 sao_nhap_mo
- R09 db_la_mo_sao
- R10 nam và ty_kiep_tranh_tai
- R11 nữ và hon_tap_quan_sat
- R12 sao_trong_nhat_chi = 0
- R13 (db_xung hoặc db_hinh) và sao_bi_hop_di
- R14 db_phuc_am và luc_xung > 0
- R15 sao_nhap_mo và (db_xung hoặc db_hinh hoặc db_hai)

Chọn luật trên train: precision cao nhất với fired_train ≥ max(8, 15% n_train); hòa thì coverage cao hơn, rồi số thứ tự nhỏ hơn. Ghi mọi luật ứng viên trên train trong TY_LE.md.

## Câu B — ứng kỳ (năm sự kiện cưới/ly hôn)

Lưu niên của năm Y lấy can chi năm của Y bằng sxtwl (giới hạn: bỏ qua ranh giới tiết lệnh trong năm, ghi ở KHOANG_TRONG). Hit theo loại:

- T1 lưu niên chi xung nhật chi; T2 lưu niên chi hợp nhật chi; T3 lưu niên can hợp ngũ hợp với một thiên can sao phối ngẫu; T4 lưu niên chi trùng nhật chi (phục ngâm niên); T5 lưu niên chi xung địa chi mộ của sao phối ngẫu khi mộ đó có trong tứ trụ.
- hit_any = T1–T5 bất kỳ. Báo cáo từng loại + hit_any trên tập test (tiêu đề chính) và toàn mẫu (mô tả).
- Nền B: mỗi người, tỷ lệ năm hit trong mọi năm tuổi 18–60 (cắt ở năm mất nếu mệnh chủ đã mất), trung bình theo người. Hoán vị B: xáo năm sự kiện giữa các mệnh chủ cùng giới trong tập test, 2000 lần, seed 20261217.

## Chia mẫu, nền, hoán vị, tiêu chí

- Seed chia mẫu: "J0147-20261217". Phân tầng theo (nhãn × giới): trong từng tầng, split = "train" nếu int(sha256(seed + "|" + id_ca), 16) % 2 == 0, ngược lại "test".
- Nền A: tỷ lệ lớp đa số trên test. Wilson 95% cho precision. p hoán vị A: xáo nhãn, lặp lại cả quy trình chọn luật trên train, 2000 lần, seed 20261217.
- ĐẠT ≥ 70% (câu A) chỉ khi trên test: precision ≥ 70%, cận dưới Wilson > nền, p < 0,05, và (coverage ≥ 20% hoặc fired ≥ 10, lấy điều kiện lớn hơn). Báo đường precision–coverage theo ngưỡng tin cậy trong TY_LE.md.
- Không dùng cửa sổ U2. Không sửa luật sau khi thấy test.
