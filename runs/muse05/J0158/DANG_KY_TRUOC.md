# ĐĂNG KÝ TRƯỚC — J0158 Human Design kiểm định (partial, khung n=213)

Tạo trước mọi phép tính thống kê kết cục. Job yêu cầu n ≥ 400; khung tái dùng được hiện có là `dataset_n400.csv` của J0156 (213 dòng, nguồn adb_master_400.csv của J0152) nên job này nộp **partial** với số thật, không bịa thêm người/nhãn.

## Câu hỏi
Các đặc trưng Human Design cốt lõi (trung tâm Heart định nghĩa, kênh 21-45 "Money Line", Sacral định nghĩa) có dự đoán nhãn `giau_lon` trên test khóa vượt nền có ý nghĩa thống kê sau hiệu chỉnh đa so sánh không?

## Đầu vào / đầu ra
- Đầu vào: `utc_datetime` từng ca (từ khung J0156, đã gồm múi giờ/DST), nhãn `giau_lon` kèm `url_giau_lon` (40 dương / 40 âm / 133 trống).
- Lá số: engine `humandesign_v2.py` của J0157 (nhúng bản sao trong `code/`), Design 88° và ablation 45°/135°.
- Nhãn khác của J0158 (`nghe_thuat`, `ly_hon`) chưa thu thập; `lanh_dao` trống toàn bộ trong khung — xem mục giả thuyết không kiểm được.

## Định nghĩa đặc trưng (bằng code, từ `extract_hd_features`)
- `center_Heart` = 1 khi trung tâm Heart/Ego định nghĩa (có kênh đủ hai cổng kích hoạt).
- `channel_21_45` = 1 khi kênh 21-45 định nghĩa.
- `center_Sacral` = 1 khi trung tâm Sacral định nghĩa.

## Giả thuyết đăng ký (mỗi giả thuyết một bài toán, một hướng)
- HD01: `center_Heart`=1 → `giau_lon`=1. (Giáo lý HD: Heart/Ego là trung tâm ý chí/vật chất.)
- HD02: `channel_21_45`=1 → `giau_lon`=1. (Kênh 21-45 "Money Line" trong tài liệu HD phổ biến.)
- HD07: `center_Sacral`=1 → `giau_lon`=1. (Nhóm có Sacral định nghĩa — Generator/Manifesting Generator — so với nhóm không có Sacral.)

### Giả thuyết của đề không kiểm được trên khung này (ghi rõ, không kiểm)
- HD03, HD04, HD05, HD09 (bài toán `lanh_dao`): cột `lanh_dao` trống 213/213 trong khung J0156/J0152.
- HD06, HD08, HD10 (bài toán `ly_hon`): nhãn `ly_hon` theo định nghĩa J0158 (≥2 lần ly hôn vs một hôn nhân ổn định ≥25 năm) chưa được thu thập cho khung này; cột `hon_nhan` cũ của J0156 dùng định nghĩa khác và chỉ có 19 ca có nhãn nên không thay thế.
- Bài toán `nghe_thuat`: chưa thu thập nhãn cho khung này.

## Chia mẫu
Train/test 50/50 phân tầng theo quy tắc J0158: tầng = tổ hợp nhãn (giau_lon/lanh_dao/ly_hon/nghe_thuat, trống tính là một giá trị) + giới tính; trong tầng sắp theo sha256("J0158-20261217|<id>") tăng dần, gán xen kẽ train/test; tầng lẻ thì bên nhận ca dư theo bit cuối của sha256("J0158-20261217|<khóa tầng>"). (Với dữ liệu hiện có, tầng thực tế = giau_lon × gioi_tinh vì các nhãn còn lại đều trống.) Không đổi seed để chọn cách chia đẹp.

## Nền so sánh, phép kiểm, tiêu chí
- Nền = tỷ lệ lớp dự đoán trên test có nhãn; precision, coverage = n_fired/n_test có nhãn, lift = precision − nền.
- Wilson 95% CI của precision; Fisher chính xác một phía theo hướng đăng ký; nhị thức chính xác so với nền; hoán vị nhãn trong test ≥10.000 lần seed `J0158-20261217`; q Benjamini-Hochberg trên toàn bộ phép kiểm chính (3).
- Cổng thăng hạng: precision ≥70%, coverage ≥15%, n_fired ≥15, cận dưới Wilson > nền, q_BH <0,05, vượt ablation. Thiếu một điều → KHÔNG ĐẠT.
- Ablation: Design 45°/135° chạy lại đúng giả thuyết; xáo ngày sinh (hoán vị `utc_datetime` giữa các ca, ≥1.000 lần, giữ nhãn) báo phân vị precision thật. Giả thuyết chỉ dùng yếu tố Personality thì ghi ablation Design không áp dụng — cả 3 giả thuyết đều dùng kênh/trung tâm (có thể kích hoạt từ Design) nên ablation áp dụng.
- Ca thiếu múi giờ (32 ca, `utc_datetime` trống, cờ `co_du_chan_thai_duong=0`): không quy đổi sang UTC được nên loại khỏi mọi thống kê lá số, liệt kê trong `excluded.csv`. Ca có `utc_datetime` được tính lá số dù thiếu tọa độ (HD không dùng tọa độ nơi sinh).
