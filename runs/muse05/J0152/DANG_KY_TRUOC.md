# J0152 — ĐĂNG KÝ TRƯỚC: bộ mẫu chuẩn lớn adb_master_400 (n ≥ 400, AA/A)

- Job: J0152 (đợt 2 Manh Phái). Alias: muse05. Ngày đăng ký (UTC): 2026-12-17.
- Loại: dựng bộ dữ liệu dùng lại được, **không kiểm luật** (J0153 làm việc đó).
- File này commit/push riêng trước khi tính bất kỳ thống kê nhãn/split nào.

## 1. Nguồn (chỉ nguồn công khai hợp pháp)

- Giờ sinh + hạng Rodden + nơi sinh: Astro-Databank (astro.com/astro-databank),
  qua khung đã kiểm của đợt 1 `runs/muse02/J0142/KHUNG_MAU.csv` (134 ca AA/A kèm URL)
  và các file MAU của J0145 (muse05), J0146 (muse07), J0147, J0148, J0149, J0150
  trong repo muse — tái sử dụng ca đã kiểm, không bịa ca mới không nguồn.
- Mở rộng n: chỉ bổ sung ca có trang Astro-Databank hạng AA/A truy cập công khai
  được (ghi URL + hạng từng ca); không đủ điều kiện thì dừng ở số thật và partial.
- Nhãn: Wikidata (P570 ngày mất, P19 nơi sinh, P569 ngày sinh, P21 giới tính,
  P... học vấn/nghề nghiệp khi cần), Wikipedia (tiểu sử, hôn nhân, bê bối),
  SEC EDGAR / hồ sơ công khai cho sáng lập công ty. Mỗi nhãn có `url_nguon_nhan`.
- Tọa độ nơi sinh: Wikidata P625 của địa danh hoặc Wikipedia của địa danh
  (ghi kinh/vĩ độ thập phân); múi giờ: IANA theo nơi sinh + offset chuẩn tại
  thời điểm sinh qua zoneinfo (ghi `ten_mui_gio`, `mui_gio_lech_chuan`).

## 2. Tiêu chí nhận ca

- Người công khai, có giờ sinh Astro-Databank hạng AA hoặc A (ghi `rodden`).
- Đủ ngày sinh + giờ sinh dạng HH:MM; nơi sinh xác định được.
- Thiếu tọa độ/múi giờ chỉ chấp nhận khi `co_du_chan_thai_duong=0`; mục tiêu
  ≥95% dòng đủ dữ kiện Chân Thái Dương Thời.
- Chỉ nhân vật công khai; không có ca riêng tư, không có giờ sinh đoán.

## 3. Định nghĩa nhãn (khách quan, có nguồn; trống nếu không xác định được)

- `giau_lon`: 1 = tỷ phú/nhà sáng lập công ty niêm yết hoặc định giá lớn có nguồn
  công khai (ví dụ hồ sơ tỷ phú/tài sản đỉnh được công bố, hoặc sáng lập công ty
  niêm yết); 0 = nhân vật công khai có nghề nghiệp/tiểu sử bình thường, không có
  dấu hiệu giàu lớn trong hồ sơ công khai đã tra. Không đoán khi thiếu nguồn.
- `hon_nhan`: 1 = một hôn nhân ổn định ≥25 năm hoặc tới khi một bên mất, không
  ly hôn (nguồn tiểu sử/Wikipedia/Wikidata spouse có khoảng thời gian);
  0 = ≥2 lần ly hôn có ghi nhận. Còn lại để trống.
- `tho`: 1 = tuổi thọ ≥80 (ngày sinh/ngày mất nguồn Wikidata/Wikipedia);
  0 = mất trước 55 tuổi. Người còn sống chưa đủ 80 để trống.
- `tai_tieng`: 1 = bê bối lớn hoặc bị kết án tù có hồ sơ công khai;
  0 = hồ sơ công khai sạch (không bê bối/kết án được ghi nhận trong nguồn đã tra).
  Ghi rõ nguồn đã tra cho lớp 0; không khẳng định tuyệt đối ngoài nguồn.

Mỗi bài toán mục tiêu ≥50 ca dương và ≥50 ca âm trên toàn mẫu.

## 4. Khử trùng

Một người một dòng: khớp theo ADB id/URL trước, rồi tên chuẩn hóa + ngày sinh.
Ghi số dòng bị gộp vào excluded.csv/NOTES.

## 5. Chia train/test (tất định, đã đăng ký trước khi xem kết quả nhãn)

- Tầng = tổ hợp nhãn khả dụng của 4 bài toán (mỗi bài 1/0/trống) + giới tính.
- Trong từng tầng: sắp xếp theo sha256("J0152-20261217|<id>") tăng dần,
  gán xen kẽ train, test, train, test…; tầng có số lẻ thì bên nhận ca dư
  được xác định bằng bit cuối của sha256("J0152-20261217|<khóa tầng>").
- Sau chia: mỗi bài toán phải có ≥25 dương và ≥25 âm ở train và ≥25 dương,
  ≥25 âm ở test. Không đạt = lỗi dữ liệu/thuật toán tầng đã đăng ký;
  sửa dữ liệu (thu thêm ca) chứ không đổi seed để chọn cách chia đẹp.
- Cột `split` ∈ {train, test}; code chia trong `code/` của job.

## 6. Kiểm tra chất lượng (đã đăng ký)

- Tính lại tứ trụ bằng `shared/manhphai_v2.py` (J0151, muse05) trên Chân Thái
  Dương Thời; đếm số ca trụ giờ đổi so với giờ đồng hồ.
- Đối chiếu ngẫu nhiên ≥20 dòng với trang ADB gốc (URL trong file), ghi kết quả
  vào KIEM_TRA_CHAT_LUONG.md.

## 7. Tiêu chí đạt

- `done`: n ≥ 400 dòng sau khử trùng, ≥95% đủ Chân Thái Dương Thời, mỗi bài
  toán ≥50 dương/≥50 âm, và sau chia mỗi bài ≥25 dương/≥25 âm ở cả train lẫn test.
- Không đạt một điều kiện nào: `partial` + số thật từng điều kiện trong SUMMARY.
  Không bịa ca/nhãn/tọa độ để đạt ngưỡng.

## 8. Đầu ra đã đăng ký

`shared/datasets/adb_master_400.csv`, `shared/datasets/README.md`;
`runs/muse05/J0152/`: DANG_KY_TRUOC.md, THONG_KE_SPLIT.md, KIEM_TRA_CHAT_LUONG.md,
excluded.csv, code/, KHOANG_TRONG.md, NOTES.md, SUMMARY.md, MANIFEST.json.
Nếu shared/datasets đã có do worker khác: ghi vào shared_candidate/ như NOTES.
