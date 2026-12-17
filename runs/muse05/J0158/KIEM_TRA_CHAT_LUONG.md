# KIEM_TRA_CHAT_LUONG — J0158

- Khung tái dùng từ J0156/J0152: J0156 đã đối chiếu 25 dòng mẫu (seed 20261217) với `adb_master_400.csv` trên 19 trường — khớp 25/25; tính lại `utc_datetime` bằng zoneinfo cho 181 dòng có múi giờ — khớp 181/181 (ghi tại runs/muse05/J0156/KIEM_TRA_CHAT_LUONG.md).
- Lượt này kiểm lại nội bộ trên 213 dòng: mọi dòng có `utc_datetime` đều phân tích được bằng `datetime.fromisoformat` (181/181), 32 dòng trống `utc_datetime` trùng đúng danh sách thiếu múi giờ trong `excluded.csv` của J0156.
- Nhãn `giau_lon` giữ nguyên URL nguồn từng ca từ khung (`url_giau_lon`); không thêm nhãn mới nào trong lượt này.
- Không đối chiếu trực tiếp với astro.com (site chặn client tự động bằng Cloudflare, như J0152/J0156 đã ghi); nguồn gốc khung là các file KHUNG_MAU J0142/J0146 đã được J0152 đối chiếu toàn bộ.
- Lá số: engine đã kiểm chứng ở J0157 (21/21 unit test, 7/7 lá số tham chiếu công khai khớp Type/Authority/Profile/cổng Mặt Trời-Trái Đất P-D, sai số Design < 1 giây cung).
