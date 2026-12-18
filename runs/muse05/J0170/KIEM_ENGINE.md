# Kiểm toán engine Human Design v2 (J0157) — J0170

## Cách kiểm
- Chạy bộ test gốc J0157 trong venv có `pyswisseph`: **21/21 test đạt**.
- Chạy bộ test mới `test_hd_v2_fixed.py`: **22/22 test đạt** (7 lá số tham
  chiếu thật của J0157 kiểm bằng subTest; các nhánh Authority còn lại kiểm
  bằng **ca tổng hợp** trên tập trung tâm tự dựng — ghi rõ không phải lá số
  tham chiếu thật).
- Tính lại 181 lá số của khung J0158 bằng cả v2 và `hd_v2_fixed.py`, so từng
  trường đặc trưng; kiểm `utc_datetime` của 181 dòng so với giờ đồng hồ +
  độ lệch múi giờ đã lưu và so với `zoneinfo` (kể cả DST/LMT lịch sử).

## Từng hạng mục
- **Thiên văn/Design**: chia đôi tìm thời điểm Mặt Trời lùi đúng 88° (cũng
  kiểm 45°/135°), sai số < 1 giây cung ở 7 lá tham chiếu và ca kiểm; khoảng
  cách Design ~87–92 ngày, không cố định 88 ngày. Không lỗi.
- **Mandala**: cổng 41 hào 1 bắt đầu 302,0000°; thứ tự 64 cổng là hoán vị
  đủ 1–64; biên cổng 5,625°, biên hào 0,9375° kiểm tại biên. Không lỗi.
- **36 kênh/9 trung tâm**: đối chiếu độc lập bảng cổng→trung tâm chuẩn
  (Head 61/63/64; Ajna 47/24/4/17/43/11; Throat 62/23/56/35/12/45/33/8/31/
  20/16; G 1/2/7/10/13/15/25/46; Heart 21/26/40/51; Spleen 48/57/44/50/32/
  28/18; Sacral 5/14/29/59/9/3/42/27/34; SolarPlexus 36/22/37/6/49/55/30;
  Root 53/60/52/19/39/41/58/54/38): cả 36 kênh khớp hai đầu trung tâm,
  không kênh trùng. Không lỗi.
- **Type**: Reflector/Generator/MG/Manifestor/Projector theo Sacral định
  nghĩa và motor nối Throat qua thành phần liên thông; khớp 7/7 lá tham
  chiếu và ca tổng hợp. Không lỗi.
- **Authority mọi nhánh**: thứ bậc Emotional > Sacral > Splenic > Ego
  (Manifested/Projected) > Self-Projected > Mental/Environmental > Lunar.
  Lá tham chiếu thật chỉ phủ Emotional (6) và Splenic (1); Sacral,
  Self-Projected, Mental/Environmental, Ego hai nhánh và Lunar được kiểm
  bằng ca tổng hợp kiểm logic `classify_centers()` (tập trung tâm tự dựng,
  không gọi là lá số tham chiếu) — tất cả đúng thứ bậc. Lưu ý lý thuyết:
  Self-Projected chuẩn đòi G nối Throat; trong đồ thị kênh thật, G định
  nghĩa mà không có trung tâm ưu tiên cao hơn (SolarPlexus/Sacral/Spleen/
  Heart) thì kênh định nghĩa G buộc phải là G–Throat, nên nhánh này không
  thể sai trên lá số thật — xếp loại (c) không lỗi, không sửa.
- **Profile**: hào Mặt Trời Personality/Design, khớp 7/7. Không lỗi.
- **Definition**: số thành phần liên thông của trung tâm định nghĩa
  (None/Single/Split/Triple/Quadruple). Không lỗi.
- **Múi giờ/DST**: engine nhận datetime có múi và đổi về UTC đúng (kiểm
  EST UTC−5 tháng 1 vs EDT UTC−4 tháng 7, America/New_York); datetime naive
  hiểu là UTC (quy ước đã ghi trong README J0157 — loại (b) khác biệt quy
  ước, người gọi phải tự cung cấp offset/DST). `utc_datetime` lưu trong
  dataset: 181/181 dòng thỏa utc = giờ đồng hồ − độ lệch đã lưu (sai < 2
  phút) và độ lệch đã lưu khớp `zoneinfo` tại địa điểm/ngày sinh ở cả
  181/181 dòng (gồm LMT thập phân trước 1900 và DST) — không phát hiện lỗi
  DST trong dữ liệu J0158.

## Phát hiện phân loại
- **(a) Lỗi thật duy nhất**: phân loại góc Incarnation Cross theo Profile.
  Bản v2 xếp 5/1, 5/2, 6/2 vào Juxtaposition và 3/6 vào Left Angle; chuẩn
  là Juxtaposition chỉ 4/1, Left Angle gồm 4/6, 5/1, 5/2, 6/2, 6/3, Right
  Angle gồm 1/3, 1/4, 2/4, 2/5, 3/5, 3/6. Chứng minh bằng code: trên 181
  lá của khung, 64 lá đổi góc khi sửa (6/2: 34, 5/1: 24, 5/2: 4, 3/6: 2).
  Trường `angle` không nằm trong `extract_hd_features()` nên **không ảnh
  hưởng bất kỳ đặc trưng/luật nào của J0158** (0/181 lá đổi đặc trưng).
- **(b) Khác quy ước**: True Node mặc định; kinh độ biểu kiến nhiệt đới địa
  tâm `FLG_SWIEPH`; naive = UTC; Earth/SouthNode = +180° theo định nghĩa.
- **(c) Không lỗi**: thiên văn, mandala, kênh/trung tâm, Type, Authority,
  Profile, Definition, xử lý múi giờ như trên.

Kết luận: **có 1 lỗi engine thật nhưng vô hại với J0158**; 0/3 của J0158
không do lỗi engine. `hd_v2_fixed.py` chỉ sửa lỗi góc này và tách hàm thuần
để kiểm logic (xem THAY_DOI.md).
