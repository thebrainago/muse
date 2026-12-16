# J0142 — SUMMARY

J0142 soạn gói đăng ký trước cho phép lặp lại mệnh đề thọ trên 70 của
Vedic (J0111 Q2), chưa chạy mẫu: không chọn mẫu chính thức, không tra
tuổi mất của ứng viên, không chấm ca nào.

`DANG_KY_TRUOC_THO70.md` chép nguyên văn quy tắc J0111 — Q2 thọ trên 70
khi Shani ở 1/4/5/7/9/10 hoặc Guru ở 1/5/9, lá số sidereal Lahiri,
whole-sign bhava — và chốt mẫu 100 người đã mất có giờ sinh mức AA/A,
quy trình mù bằng script đóng băng trước khi tra tuổi mất, tiêu chí
chính duy nhất là tỷ lệ trúng cao hơn nền đa số và p hoán vị < 0,05,
cùng phân tầng độ nhạy Lagna ±30 phút chỉ ở vai trò phụ.

`code/tho70.py` cài quy tắc thành script. Chạy lại trên dữ kiện sinh
của 23 người J0111: dự đoán khớp 23/23 với NHAN_DINH_TRUOC.csv của
J0111 và tái lập đúng **15/22** ca đúng của Q2 (68,2% so nền 54,5%).

`KHUNG_MAU.csv`/`KHUNG_MAU.md` lập khung **134 ứng viên** từ
Astro-Databank (123 mức AA, 11 mức A), mỗi người có ngày sinh, giờ
sinh, nơi sinh, mức tin cậy và URL; không ghi ngày hay tuổi mất. Khung
đã loại toàn bộ người của J0086, J0109, J0111, J0121, J0136 (0 trùng
khớp trên 93 tên loại trừ duy nhất) và đủ biên dự phòng cho mẫu 100.
Danh sách J0099 không có trong repo đầu vào; đề chạy thật đối chiếu
thêm nếu chủ việc cung cấp.
