# DANG_KY_TRUOC J0149 — muse05, 2026-12-17

Commit/push riêng trước khi tra kết cục từng công ty. Mã commit + sha256 ở NOTES.md.

## Câu hỏi và mốc lá số

Thang lực Manh Phái trên lá số thành lập công ty (3 trụ năm–tháng–ngày, không giờ) có phân biệt được công ty đã giải thể/phá sản với công ty còn tồn tại ngoài mẫu hay không. Mốc chính: ngày thành lập (Wikidata P571, độ chính xác ngày). IPO chỉ ghi phụ nếu có, không chấm riêng vì dữ kiện IPO đồng nhất không đủ.

## Mẫu

60 công ty đại chúng/lớn từ Wikidata: 30 đã giải thể (P576) và 30 còn tồn tại, đều có ngày thành lập chính xác tới ngày, thành lập 1850–2010. Chọn theo thứ tự QID tăng dần trong kết quả truy vấn cố định ghi ở code/lay_mau.py, không chọn theo lá số. Chia train/test 50/50 phân tầng theo lớp: split train nếu int(sha256("J0149-20261217|<id>"),16)%2==0 trong từng lớp.

## Kết cục

Giải thể/phá sản = 1 (có P576 trước 2026), còn tồn tại = 0. Năm khủng hoảng = năm giải thể; năm bứt phá không chấm vì không có nguồn đồng nhất, ghi khoảng trống.

## Đặc trưng và luật ứng viên

code/thang_luc.py của J0145 chạy trên 3 trụ (giờ giả 12:00 chỉ để lấy năm/tháng/ngày, trụ giờ loại khỏi quan hệ bằng bản sao code sửa trong code/ của đề này). Điểm luc_che/luc_hop/luc_xung/che_sach và nhị phân co_*. Lưới ngưỡng hai hướng như J0145, tối đa luật bắn ≥5 ca train, chọn precision cao nhất rồi coverage. Số luật thử báo cáo.

## Chấm và tiêu chí

Khóa luật + DU_DOAN_TEST.csv commit riêng trước chấm test. Báo precision/coverage/Wilson/nền/p hoán vị (train lặp chọn luật 1000, test 10000, seed 20261217). Đạt ≥70% chỉ khi test precision ≥70%, Wilson dưới > nền, p<0,05, coverage ≥20% hoặc ≥10 ca bắn.
