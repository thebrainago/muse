# J0151 — ĐĂNG KÝ TRƯỚC: engine manhphai_v2.py (Chân Thái Dương Thời, Thể–Dụng, Tân–Chủ, Tác Công)

- Job: J0151 (đợt 2 Manh Phái J0151–J0154). Alias: muse05. Ngày đăng ký (UTC): 2026-12-17T10:06Z.
- Loại: xây công cụ + unit test. **Không** chấm độ chính xác luận đoán, không kiểm luật ≥70% (việc của J0153).
- File này được commit/push riêng trước khi viết code tính toán và trước khi chạy bất kỳ thống kê/test nào.

## 1. Câu hỏi / mục tiêu

Dựng một engine Python dùng lại được (`shared/manhphai_v2.py`, chỉ dùng thư viện chuẩn
Python 3.12) tính thống nhất: (a) tứ trụ theo Chân Thái Dương Thời (真太阳时) với hiệu
chỉnh kinh độ + phương trình thời gian (EoT), Năm theo Lập Xuân, Tháng theo 12 Tiết bằng
vị trí Mặt Trời; (b) nhãn Tân–Chủ (宾主) và Thể–Dụng (体用); (c) các hàm Tác Công
(做功/作功): Chế công, Hợp công, Hóa công, Khai Mộ/Khố (开库), Phản Cục/Phá Công;
(d) `analyze(pillars)` và `to_features()` với vector đặc trưng phẳng cố định cho J0153.

## 2. API đã đăng ký (cố định trước khi cài đặt)

| Hàm | Đầu vào | Đầu ra |
|---|---|---|
| `equation_of_time_minutes(dt)` | datetime (ngày giờ, múi nào cũng được, chỉ lấy ngày trong năm) | EoT phút (NOAA), dương = Mặt Trời sớm hơn đồng hồ trung bình |
| `true_solar_time(dt_local, longitude_deg)` | datetime có tzinfo (giờ địa phương) + kinh độ (đông +, tây −) | datetime Chân Thái Dương Thời (naive, thang giờ địa phương thật) + dict hiệu chỉnh |
| `sun_longitude_deg(dt_utc)` | datetime UTC | kinh độ hoàng đạo Mặt Trời thật, độ [0,360) (Meeus độ chính xác thấp) |
| `jie_moment_utc(year, target_longitude_deg)` | năm + góc tiết (315, 345, …) | thời điểm UTC Mặt Trời đạt góc đó (phân đôi nhị phân) |
| `pillars_from_datetime(dt_local, longitude_deg)` | giờ địa phương có tz + kinh độ | dict: 4 trụ (can/chi dạng ký tự + chỉ số), Chân Thái Dương Thời, các mốc tiết gần nhất |
| `label_pillars(stems, branches)` | 4 can + 4 chi (chỉ số) | nhãn chủ/tân cho từng can, chi, tàng can |
| `the_dung(stems, branches)` | như trên | danh sách phần tử thuộc Thể / Dụng theo định nghĩa đã chọn ở §3 |
| `che_cong(...)`, `hop_cong(...)`, `hoa_cong(...)`, `khai_kho(...)`, `phan_cuc(...)` | tứ trụ chỉ số | list[dict] công có cấu trúc: loại, chủ thể, đối tượng, vị trí (chủ/tân), điểm lực (nếu có), lý do |
| `analyze(stems, branches)` | tứ trụ chỉ số | dict đầy đủ: trụ, chủ/tân, thể/dụng, từng loại tác công |
| `to_features(analysis)` | kết quả analyze | dict vector phẳng, khóa cố định trong `FEATURE_NAMES` |

Quy ước biểu diễn: can/chi dùng chỉ số 0–9 / 0–11 (thứ tự Giáp→Quý, Tý→Hợi) và ký tự Hán.

## 3. Quy ước sẽ cài (cố định trước) + nguồn

1. **Chân Thái Dương Thời**: `TST = giờ đồng hồ địa phương + 4×(kinh_độ − 15×múi_giờ_chuẩn) phút + EoT`.
   Múi giờ chuẩn lấy theo `zoneinfo` tại ngày sinh, **không tính DST** trong kinh độ chuẩn
   (DST đã nằm trong giờ đồng hồ). Ca biên ghi trong QUY_UOC.md.
   EoT theo công thức NOAA (B = 360/365×(N−81); EoT = 9.87 sin2B − 7.53 cosB − 1.5 sinB).
   Mốc kiểm: 11/2 ≈ −14,2′; 15/5 ≈ +3,7′; 26/7 ≈ −6,5′; 3/11 ≈ +16,4′ (sai số cho phép ≤ 0,5′).
2. **Tiết khí**: Năm đổi tại Lập Xuân (kinh độ Mặt Trời 315°), Tháng đổi tại 12 Tiết
   (315° + 15°×k). Kinh độ Mặt Trời tính theo Meeus (độ chính xác thấp, sai số kỳ vọng
   < 0,05° ⇒ sai số thời gian quanh giao tiết < ~15 phút; trường hợp sinh trong ±30 phút
   quanh giao tiết được gắn cờ `near_jie=True` thay vì ép khớp tuyệt đối).
3. **Giờ Tý sớm/muộn**: cố định quy ước **23:00–23:59 thuộc ngày hôm sau** (muộn Tý đổi
   ngày), 00:00–00:59 là Tý của ngày hiện tại. Không trộn hai quy ước trong một engine.
4. **Tân–Chủ (宾主)**: Chủ (主) = Nhật trụ + Thời trụ; Tân (宾) = Niên trụ + Nguyệt trụ.
   Gắn cho can, chi, từng tàng can. (Quy ước phổ biến trong sách Manh Phái hiện đại;
   đối chiếu mục lục manh-phai-trung-cao-cap-giang-nghia, manh-phai-2022-bac-kinh-cao-cap.)
5. **Thể–Dụng (体用)**: chọn định nghĩa: **Thể** = phần thuộc/ngang hàng mệnh chủ theo
   nhật can: Tỷ Kiếp (比肩/劫财), Ấn (印: chính ấn/thiên ấn), và Lộc (禄) của nhật can;
   **Dụng** = phần còn lại được xếp theo lục thân (Tài 财, Quan Sát 官杀, Thực Thương
   食伤). Các định nghĩa khác trong sách (ví dụ Thể theo vị trí chủ, Dụng = công cụ làm
   việc) liệt kê ở QUY_UOC.md, không trộn vào code.
6. **Tác Công**: mỗi loại một hàm (định nghĩa chi tiết ở §4). Nguồn mục lục/đề mục:
   `manh-phai-trung-cao-cap-giang-nghia` mục 作功 (Chế công/Hợp công/Hóa công phân loại
   theo cặp can-chi, mục lục tr.36–38 của bản mục lục); `manh-phai-2022-bac-kinh-cao-cap`
   nhiều ví dụ "穿/沖/合做功". Trích nguyên văn tối đa ≤250 từ/file theo luật repo.
7. **Tứ khố**: Thìn/Tuất/Sửu/Mùi. Mở khố bằng Xung (Thìn–Tuất, Sửu–Mùi) hoặc Hình
   (Sửu–Tuất–Mùi tam hình; tự hình Thìn/Tuất/Sửu/Mùi theo quy ước đã ghi). Loại khố
   (Tài Khố/Quan Sát Khố/Ấn Khố/Thực Thương Khố) xác định theo lục thân của tàng can
   chính của khố so với nhật can.

## 4. Định nghĩa tác công sẽ cài (đủ để viết test tay)

- **Chế công (制功)**: quan hệ khống chế có "bên chế" thuộc Chủ, gồm: can khắc can,
  can khắc chi (theo ngũ hành chi), chi Xung chi. Ghi cả trường hợp bên chế ở Tân
  (đánh dấu `ben_che_o_tan=True`) để J0153 dùng, nhưng chỉ tính là công của chủ khi
  bên chế ∈ Chủ.
- **Hợp công (合功)**: can hợp (5 cặp), chi Lục Hợp, Tam Hợp, Bán Hợp; tính là công
  khi có ít nhất một phía thuộc Chủ ("lấy được đối tượng"). Ghi ngũ hành hợp hóa ứng
  viên (Tam Hợp/Lục Hợp theo cục đã biết), kèm cờ `hoa_co_dieu_kien=True` (hợp hóa
  cần điều kiện mùa/thế, engine không tự khẳng định đã hóa).
- **Hóa công (化功)**: (i) Thực Thương sinh Quan Sát (ngũ hành Thực Thương sinh ngũ
  hành Quan Sát so với nhật can) với một phía thuộc Chủ; (ii) hợp hóa ứng viên mà
  ngũ hành hóa thuộc Dụng và có phía thuộc Chủ.
- **Khai khố**: như §3.7; ghi khố ở Chủ/Tân, ai mở (vị trí + loại quan hệ), loại khố.
- **Phản Cục/Phá Công**: công bị phá khi một phía của quan hệ công tham gia quan hệ
  phá: hợp bị Xung phá, chế bị Hợp phá (bên chế bị hợp đi), bên chế ở Tân khắc vào
  phía Chủ (công làm lợi bên Tân / Tân–Chủ đảo ngược cục bộ). Quy tắc phá liệt kê
  tường minh trong QUY_UOC.md.

Điểm lực: dùng thang nguyên nhỏ có sẵn từ đợt 1 (`runs/muse05/J0145/code/thang_luc.py`,
công thức điểm theo khoảng cách trụ + có gốc + đắc lệnh tháng) — giữ nguyên để J0153
đối chiếu được, ghi rõ là thang của đợt 1, không phải thang mới.

## 5. Danh sách ca kiểm thử dự kiến (≥15, nguồn thật, ghi trước)

Nguồn sinh: `runs/muse02/J0142/KHUNG_MAU.csv` — Astro-Databank hạng AA (URL từng người),
ngày/giờ/nơi sinh công khai. 15 ca đầu đủ điều kiện (giờ sinh dạng HH:MM, nơi sinh xác
định được kinh độ/múi giờ bằng địa lý phổ biến) sẽ lấy theo thứ tự UV001… trong file
khung, ghi kinh độ/múi giờ đã dùng vào CA_KIEM_THU.csv. Đáp án tứ trụ: **đối chiếu độc
lập bằng lịch vạn niên `sxtwl`** chạy trên Chân Thái Dương Thời đã hiệu chỉnh (ghi rõ
phương pháp; không bịa trụ đã công bố). Ca nào nguồn giờ sinh đáng ngờ/không xác định
được múi giờ lịch sử thì loại và ghi lý do trong CA_KIEM_THU.csv/KHOANG_TRONG.md.

Test biên bổ sung (không cần người thật): quanh Lập Xuân 2024, quanh giao tiết tháng,
23:00 (muộn Tý), kinh độ tây (Âm), DST (ví dụ America/New_York tháng 7).

## 6. Tiêu chí pass

- EoT: 4 mốc trên sai số ≤ 0,5 phút.
- Tứ trụ: ≥15 ca, trụ Năm/Tháng/Ngày/Giờ khớp đáp án đối chiếu sxtwl, **trừ** trường hợp
  nằm trong ±30 phút quanh giao tiết/giờ thì phải có cờ biên và được ghi riêng.
- Chủ/Tân, Thể/Dụng, từng loại Tác Công, loại khố/khai khố: kiểm bằng ca tay tính được
  (kỳ vọng viết trong test kèm lý do), không sửa kỳ vọng cho khớp code sau khi chạy.
- Báo số pass/fail thật trong TEST_LOG.txt. MANIFEST `done` chỉ khi bộ test chạy được
  và tỷ lệ pass báo thật; nếu <100% thì `partial` + liệt kê fail (theo đề J0151).

## 7. Ngoài phạm vi

Không luận đoán, không chấm ≥70%, không dùng lại U2/G1 (J0140/J0143). Không dùng
LibGen/Anna's Archive. Repo `thebrainago/huyen-hoc` truy cập 403 (đã thử 2026-12-17)
→ dùng sách trong muse-inbox/books thay thế, ghi vào NOTES.md.

## 8. Đầu ra đã đăng ký

`shared/manhphai_v2.py`, `shared/test_manhphai_v2.py`, `shared/manhphai_v2_README.md`;
`runs/muse05/J0151/`: DANG_KY_TRUOC.md, QUY_UOC.md, CA_KIEM_THU.csv, TEST_LOG.txt,
KHOANG_TRONG.md, NOTES.md, SUMMARY.md, MANIFEST.json. Nếu `shared/` đã có file do
worker khác thì ghi vào `runs/muse05/J0151/shared_candidate/` (kiểm tra lúc làm: chưa có).
