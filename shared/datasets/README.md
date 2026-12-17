# adb_master_400.csv — bộ mẫu chuẩn Manh Phái đợt 2 (J0152, muse05)

- Trạng thái: **partial** — n=213 người (mục tiêu ≥400), xem `runs/muse05/J0152/SUMMARY.md` và `THONG_KE_SPLIT.md`.
- Nguồn ca: khung AA/A đã kiểm `runs/muse02/J0142/KHUNG_MAU.csv` (134 ca, URL astro.com) hợp nhất `runs/muse07/J0146/MAU.csv` (80 ca) theo tên chuẩn hóa + ngày sinh (1 dòng trùng bị gộp). J0145/J0147/J0148 là tập con của khung; J0149 là công ty nên không đưa vào.
- Enrich bằng code (`runs/muse05/J0152/code/build_master.py`): Wikidata (tìm QID khớp đúng ngày sinh P569; P570 ngày mất, P21 giới tính, P19 nơi sinh → P625 tọa độ), Wikipedia EN (extract cho nhãn tai_tieng, rà soát tay mọi hit), timezonefinder theo tọa độ → IANA + offset tại thời điểm sinh (zoneinfo).
- Chạy lại: `PYTHONPATH=$HOME/.local/lib/python3.12/site-packages python3 runs/muse05/J0152/code/build_master.py` (cần timezonefinder cài bằng pip --user).

## Cột

| Cột | Ý nghĩa |
|---|---|
| id | P0001… theo thứ tự tên+ngày sinh |
| ten, adb_url, rodden (AA/A), gioi_tinh (nam/nu/trống) | định danh + hạng Rodden |
| ngay_sinh, gio_sinh_dong_ho (HH:MM giờ đồng hồ địa phương) | dữ kiện sinh |
| mui_gio_lech_chuan | offset so với UTC tại thời điểm sinh theo IANA (giờ, gồm DST nếu có lúc đó) |
| ten_mui_gio | IANA từ timezonefinder theo tọa độ nơi sinh |
| noi_sinh, vi_do, kinh_do | nơi sinh + tọa độ thập phân (Wikidata P625 của địa danh) |
| co_du_chan_thai_duong | 1 nếu đủ tọa độ + múi giờ để tính Chân Thái Dương Thời (真太阳时) |
| giau_lon / hon_nhan / tho / tai_tieng | nhãn 1/0/trống theo định nghĩa trong DANG_KY_TRUOC.md của J0152 |
| url_giau_lon, url_hon_nhan, url_tho, url_tai_tieng | URL nguồn từng nhãn |
| wikidata_qid, wikidata_url, ngay_mat | đối chiếu Wikidata |
| split | train/test theo luật phân tầng đã đăng ký (seed J0152-20261217) |
| tru_chan_thai_duong, tru_gio_dong_ho | tứ trụ (干支) tính bằng shared/manhphai_v2.py: theo Chân Thái Dương Thời và theo giờ đồng hồ (trống khi thiếu dữ kiện) |
| nguon_ca | J0142-KHUNG hoặc J0146 |

## Định nghĩa nhãn (tóm tắt; chi tiết ở DANG_KY_TRUOC.md)

- giau_lon: dùng lại nhãn J0146 (1 = giàu lớn/sáng lập lớn; 0 = đối chứng thường).
- hon_nhan: từ sự kiện J0147 — 1 = một hôn nhân ≥25 năm không ly hôn; 0 = ≥2 lần ly hôn.
- tho: 1 = thọ ≥80; 0 = mất <55 (người còn sống chưa đủ 80 để trống; ngày mất chỉ có năm thì chỉ gán khi cả khoảng tuổi đều qua ngưỡng).
- tai_tieng: 1 = chính người đó bị kết án/giam có hồ sơ (đã rà soát tay 32 hit regex, xem tai_tieng_hits.csv); 0 = extract Wikipedia đã tra không ghi kết án cho người đó; hit yếu (controversy/scandal chung chung) để trống.

## Chia train/test

Tầng = (giau_lon, hon_nhan, tho, tai_tieng, gioi_tinh) với trống = "". Trong tầng xếp theo sha256("J0152-20261217|<id>") tăng dần, gán xen kẽ train/test; tầng lẻ: ca dư về bên xác định bởi bit cuối của sha256("J0152-20261217|<khóa tầng>"). Bảng đếm lớp × split ở `runs/muse05/J0152/THONG_KE_SPLIT.md`.

## Giới hạn

- n=213 < 400; hon_nhan chỉ có 19 ca có nhãn, tai_tieng dương chỉ 10 ca — chưa đủ cho split đạt ≥25 dương/âm mỗi bài (xem THONG_KE_SPLIT.md).
- 32/213 dòng thiếu tọa độ nơi sinh trên Wikidata → co_du_chan_thai_duong=0.
- astro.com chặn client thường (Cloudflare) nên lượt này không đối chiếu trực tiếp ≥20 trang ADB; đã đối chiếu toàn bộ dòng với file nguồn KHUNG/J0146 (0 sai lệch) — xem KIEM_TRA_CHAT_LUONG.md.
