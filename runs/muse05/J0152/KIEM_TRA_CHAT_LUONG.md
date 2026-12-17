# KIEM_TRA_CHAT_LUONG J0152 — muse05

## 1. Tính lại tứ trụ (đã đăng ký)

- Bằng `shared/manhphai_v2.py` (J0151) trên 181 ca có đủ tọa độ+múi giờ.
- Trụ giờ đổi khi dùng Chân Thái Dương Thời (真太阳时) thay giờ đồng hồ: **32/181 ca**; bất kỳ trụ nào đổi: 32/181 (khớp nhau trong lượt này). Cột `tru_chan_thai_duong` / `tru_gio_dong_ho` trong adb_master_400.csv.
- Cách tính trụ giờ đồng hồ: gọi cùng engine với kinh độ bù sao cho tổng hiệu chỉnh = 0 (kinh độ chuẩn trừ EoT/4) — ghi trong code/build_master.py.

## 2. Đối chiếu ≥20 dòng với trang ADB gốc

- Đã thử trực tiếp astro.com ngày 2026-12-17 bằng client thường và bằng fetch văn bản: đều nhận trang Cloudflare "One moment..." (ví dụ https://www.astro.com/astro-databank/Agee,_James) — không lấy được nội dung trang ADB trong lượt này.
- Thay thế bằng đối chiếu toàn bộ với file nguồn đã kiểm: 134/134 dòng KHUNG (J0142) và 80/80 dòng J0146 khớp ngày/giờ sinh + hạng Rodden (+ URL với KHUNG), 0 sai lệch. Đây là kiểm tra nhất quán nội bộ repo, không phải đối chiếu trực tiếp trang ADB — ghi rõ để lượt sau làm khi truy cập được.

## 3. Kiểm tra khác

- Khớp QID Wikidata theo đúng ngày sinh P569: 188/213 ca; 25 ca còn lại không tìm thấy QID khớp ngày (nhãn tho/tai_tieng để trống hoặc theo nguồn khác khi có).
- Giới tính từ P21: 188/213 (146 nam, 42 nữ, 25 trống).
- Tọa độ nơi sinh từ P625: 144 địa danh phân biệt có tọa độ; 181/213 dòng đủ Chân Thái Dương Thời (85,0%).
- tai_tieng: 32 hit STRONG đã rà soát tay từng đoạn trích (tai_tieng_hits.csv): 10 dương thật, 19 hit về người khác/ẩn dụ → 0, 3 trường hợp không phải kết án tù → trống. 27 hit WEAK (controversy/scandal chung) để trống.
