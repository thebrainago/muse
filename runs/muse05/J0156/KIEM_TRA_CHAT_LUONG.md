# J0156 — Kiểm tra chất lượng dữ liệu

- Đối chiếu 25 dòng lấy mẫu ngẫu nhiên (seed 20261217) từ `dataset_n400.csv` với file nguồn gốc `adb_master_400.csv` (J0152) trên 19 trường: ten, adb_url, rodden, gioi_tinh, ngay_sinh, gio_sinh_dong_ho, mui_gio_lech_chuan, ten_mui_gio, noi_sinh, vi_do, kinh_do, giau_lon, hon_nhan, tho, url_giau_lon, url_hon_nhan, url_tho, wikidata_qid, ngay_mat.
- Kết quả: 25/25 dòng khớp toàn bộ 19 trường, 0 sai lệch.
- Kiểm tra `utc_datetime`: tính lại bằng zoneinfo cho toàn bộ 181 dòng có múi giờ → khớp 181/181.
- 32/213 dòng thiếu tọa độ nơi sinh trên Wikidata (cờ `co_du_chan_thai_duong=0`): giữ trong dataset, loại khỏi thống kê lá số.
- Không đối chiếu trực tiếp với astro.com (site chặn client tự động bằng Cloudflare, như J0152 đã ghi); nguồn gốc của khung là các file KHUNG_MAU J0142/J0146 đã được J0152 đối chiếu toàn bộ.
