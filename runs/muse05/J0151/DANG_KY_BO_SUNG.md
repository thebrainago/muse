# J0151 — ĐĂNG KÝ BỔ SUNG: định nghĩa Hóa công (trước khi chạy test)

Bổ sung cho DANG_KY_TRUOC.md §4, ghi trước khi viết phần Hóa công của engine và
trước mọi kết quả test.

## Vấn đề phát hiện khi suy luận vòng sinh–khắc (chưa chạy code nào)

DANG_KY_TRUOC §4 viết "Thực Thương sinh Quan Sát (ngũ hành Thực Thương sinh ngũ
hành Quan Sát)". Kiểm vòng sinh–khắc trên giấy cho cả 5 nhật can cho thấy quan hệ
trực tiếp này **không thể xảy ra**: nếu T = hành của Thực Thương (= sinh nhật can)
và Q = hành khắc nhật can, thì sinh(T) ≠ Q trong mọi trường hợp (ví dụ nhật Mộc:
Thực Thương=Hỏa, Quan Sát=Kim, Hỏa sinh Thổ chứ không sinh Kim). Đây là lý do
cổ điển vì sao sách nói "thực thần sinh tài, tài sinh quan" theo chuỗi.

## Định nghĩa Hóa công sửa đổi (cố định từ đây)

Hóa công gồm hai loại:
1. `hoa_thuc_sinh_tai_sinh_quan`: chuỗi ba hành Thực Thương → (hành trung gian,
   sinh ra Thực Thương) → Quan Sát theo vòng sinh, cả ba hành đều có mặt trong
   tứ trụ và có ít nhất một đầu mối thuộc Chủ.
2. `hoa_hop`: hợp hóa ứng viên (từ Hợp công) mà ngũ hành hóa thuộc Dụng theo
   nhật can và hợp có phía thuộc Chủ.

Đây là quy ước của engine J0151, không khẳng định là định nghĩa duy nhất trong
sách; các cách hiểu khác (ví dụ Hóa = biến khắc thành sinh ở cặp can cụ thể)
ghi vào QUY_UOC.md mục chưa thống nhất. Không có test nào được viết dựa trên
định nghĩa cũ §4 nữa.
