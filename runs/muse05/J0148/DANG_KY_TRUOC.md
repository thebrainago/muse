# DANG_KY_TRUOC J0148 — muse05, 2026-12-17

Đăng ký trước khi tra kết cục sức khỏe/tai nạn. File này được commit và push riêng trước mọi bước thu thập nhãn. LUAT_KHOA.md và DU_DOAN_TEST.csv sẽ được commit/push riêng trước khi chấm test một lần. Không dùng cửa sổ/định nghĩa/thuật toán U2 (J0140/J0143 đã đóng).

## Câu hỏi
Bộ lọc hẹp Mạnh Phái (nhiều điều kiện cùng thỏa trong một năm) có precision ngoài mẫu (test giữ kín, ca–năm) ≥ 70%, cận dưới Wilson 95% > nền, p hoán vị < 0,05, coverage ≥ 20% hoặc bắn ≥ 10 ca–năm test (lấy điều kiện lớn hơn) không? Báo cáo cả ca–người (chết tai nạn/bạo lực vs nguyên nhân khác) làm phân tích phụ.

## Khung mẫu và định nghĩa kết cục (đăng ký trước khi xem kết cục)
- Khung chính: 134 ứng viên UV001–UV134 trong `runs/muse02/J0142/KHUNG_MAU.csv` (Astro-Databank AA/A, có ngày+giờ sinh), lập độc lập với kết cục. Chỉ giữ người đã mất có năm mất công khai (Wikidata P570) và phân loại được nguyên nhân chết.
- Nguyên nhân chết: Wikidata P509 (cause of death) + nhãn tiếng Anh, đối chiếu Wikipedia khi có. Ghi URL Wikidata/Wikipedia từng ca trong MAU.csv và SU_KIEN_SUC_KHOE.csv.
- Nhãn ca–người: 1 = chết vì tai nạn/bạo lực (tai nạn giao thông, tai nạn máy bay/đường sắt, ám sát, giết người, chết đuối tai nạn, tai nạn lao động); 0 = chết vì nguyên nhân khác (bệnh tật kể cả cấp tính, tuổi già). Tự tử và quá liều ghi riêng, loại khỏi mẫu chính (ghi KHOANG_TRONG).
- Nhãn ca–năm: chuỗi năm từ 18 tuổi đến năm mất; năm có sự kiện nặng = năm mất nếu nhãn ca–người = 1, ngược lại không có năm sự kiện. Sự kiện nặng không tử vong (tai nạn sống sót, bệnh nặng sống sót) không thu thập ở lượt này — ghi là khoảng trống, không bịa.
- Mục tiêu ≥ 60 người, ≥ 30 người nhãn 1. Nếu không đạt (khung 134 có thể thiếu nguyên nhân rõ): nộp status partial, vẫn làm đủ các bước trên số có được, ghi rõ.

## Đặc trưng lá số (tính bằng code từ dữ kiện sinh, sxtwl)
Tứ trụ năm/tháng theo tiết lệnh, ngày, giờ theo công thức J0145/J0147. Lưu niên năm Y: can chi năm của Y (sxtwl tại 01/06/Y; bỏ qua ranh giới tiết lệnh trong năm, ghi KHOANG_TRONG). Đại vận xấp xỉ đã khai báo: hướng thuận nếu (nam và can năm dương) hoặc (nữ và can năm âm), ngược lại nghịch; khối 10 năm thứ k (k = (Y − năm sinh)//10, tối thiểu 0) lấy trụ tháng dịch k bước theo hướng; không tính tuổi khởi vận theo ngày đến tiết lệnh (hạn chế ghi ở KHOANG_TRONG).
- lộc_chi: địa chi lộc của nhật can (Giáp→Dần, Ất→Mão, Bính→Tỵ, Đinh→Ngọ, Mậu→Tỵ, Kỷ→Ngọ, Canh→Thân, Tân→Dậu, Nhâm→Hợi, Quý→Tý).
- Trường sinh theo hành nhật chủ: bảng 12 giai đoạn bắt đầu tại sinh chi (mộc sinh Hợi, hỏa sinh Dần, thổ sinh Dần, kim sinh Tỵ, thủy sinh Thân; thuận nếu nhật can dương, nghịch nếu âm). dv_tu_tuyet_mo = đại vận chi ở giai đoạn tử/tuyệt/mộ; dv_mo = ở mộ; mộ chi theo hành: mộc Mùi, hỏa Tuất, thổ Thìn, kim Sửu, thủy Thìn.
- Biến năm: ln_xung_nhat_chi (lưu niên chi xung nhật chi), ln_xung_loc (xung lộc_chi), ln_trung_nhat_chi (phục ngâm niên, trùng nhật chi), ln_xung_can (xung địa chi tàng can chính của nhật chủ trong nhật chi), ln_hop_nhat_chi.
- Biến nguyên cục: loc_bi_xung (có địa chi khác xung lộc_chi), nhat_chi_bi_pha (nhật chi bị xung/hình/hại/phá bởi trụ năm/tháng/giờ), phuc_am_nhat (trùng chi hoặc trùng can với trụ ngày), luc_hop/luc_xung (thang lực v1 J0145), co_xung.
- Không cứu giải (định nghĩa vận hành): luc_hop ≤ 3.

## Bộ lọc hẹp ứng viên (tối đa 15, mỗi bộ ≥ 2 điều kiện; dự đoán năm sự kiện)
- R01 ln_xung_loc và dv_tu_tuyet_mo
- R02 ln_xung_nhat_chi và dv_tu_tuyet_mo
- R03 loc_bi_xung và ln_xung_loc và dv_tu_tuyet_mo
- R04 nhat_chi_bi_pha và ln_xung_nhat_chi và dv_tu_tuyet_mo
- R05 ln_trung_nhat_chi và dv_mo
- R06 ln_xung_loc và ln_xung_nhat_chi
- R07 (ln_xung_loc hoặc ln_xung_nhat_chi) và dv_tu_tuyet_mo và luc_hop ≤ 3
- R08 loc_bi_xung và dv_tu_tuyet_mo và luc_hop ≤ 3
- R09 phuc_am_nhat và ln_xung_loc
- R10 ln_xung_can và dv_tu_tuyet_mo
- R11 ln_xung_loc và dv_mo và loc_bi_xung
- R12 ln_xung_nhat_chi và ln_xung_loc và dv_tu_tuyet_mo
Chọn luật trên train (ca–năm): precision cao nhất với số lần bắn trên train ≥ 5; hòa thì coverage cao hơn, rồi số thứ tự nhỏ hơn. Nếu không bộ nào bắn ≥ 5 trên train, chọn bộ có precision cao nhất (ghi rõ). Ghi mọi bộ trên train trong TY_LE.md.

## Chia mẫu, nền, hoán vị, tiêu chí
- Seed "J0148-20261217". Phân tầng theo nhãn ca–người: split = "train" nếu int(sha256(seed+"|"+id),16) % 2 == 0, ngược lại "test". Chia theo người, không theo năm.
- Precision ca–năm: trên các năm bắn ở test, tỷ lệ năm bắn trùng năm mất thật (đúng năm, không ±1). Coverage: tỷ lệ năm sự kiện thật được bắt (ca–năm) và tỷ lệ người nhãn 1 được bắn đúng năm mất (ca–người, báo phụ). Nền ca–năm: tỷ lệ năm có sự kiện trên toàn bộ ca–năm test. Wilson 95% cho precision.
- p hoán vị: xáo năm sự kiện trong đời mỗi người test (18..năm mất, giữ số năm sự kiện = nhãn), 2000 lần, seed 20261217, chấm lại bộ lọc đã khóa; báo p cho precision ca–năm.
- ĐẠT ≥ 70% chỉ khi trên test: precision ≥ 70%, Wilson dưới > nền, p < 0,05, và (coverage ca–năm ≥ 20% hoặc bắn ≥ 10 năm test, lấy điều kiện lớn hơn).
- Không sửa luật sau khi thấy test. Mọi tỷ lệ tính lại bằng code trong code/.
