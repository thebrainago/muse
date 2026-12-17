# J0151 — QUY ƯỚC của engine manhphai_v2 (mọi quy ước + nguồn)

Alias: muse05. Engine: `shared/manhphai_v2.py` (chỉ thư viện chuẩn Python, zoneinfo).
Đăng ký trước: DANG_KY_TRUOC.md (commit fe3ec886a8603657c434bc941ba3631d565fb0c6),
bổ sung Hóa công: DANG_KY_BO_SUNG.md.

## 1. Chân Thái Dương Thời (真太阳时)

- Công thức: `TST = giờ đồng hồ địa phương + 4×(kinh_độ − 15×múi_giờ_chuẩn) phút + EoT`.
  Kinh độ đông dương, tây âm. 4 phút/độ là tốc độ quay biểu kiến của Mặt Trời.
- Múi giờ chuẩn: offset **không DST** của zoneinfo tại năm sinh, lấy giá trị nhỏ hơn
  trong hai mốc 15/1 và 15/7 (DST làm offset lớn hơn; lấy min để đúng ở cả hai bán cầu).
  Giờ đồng hồ đưa vào đã chứa DST nếu có, nên không cộng DST hai lần.
  Ca biên: vùng dùng giờ địa phương trung bình (LMT) trước khi có múi giờ chuẩn
  (ví dụ Paris trước 1911, offset +0:09:21) — zoneinfo cho offset lịch sử đó, engine
  dùng thẳng; kinh độ chuẩn suy ra = 15×offset, lệch tối đa vài phút so với múi hiện đại.
- EoT: công thức NOAA `B = 360/365×(N−81)`, `EoT = 9.87 sin2B − 7.53 cosB − 1.5 sinB` (phút,
  dương = Mặt Trời sớm hơn đồng hồ trung bình). Kết quả kiểm 4 mốc (2023):
  11/2: −14,58 (mốc −14,2); 15/5: +3,76 (+3,7); 26/7: −6,19 (−6,5); 3/11: +16,38 (+16,4).
  Sai số lớn nhất 0,38 phút < ngưỡng 0,5 đã đăng ký.

## 2. Tiết khí và tứ trụ

- Kinh độ hoàng đạo Mặt Trời: Meeus độ chính xác thấp (L0, M, e, phương trình tâm C,
  hiệu chính nutation −0.00569 −0.00478 sin Ω). Sai số kỳ vọng ~0,01–0,03°.
- 12 Tiết đổi tháng cách nhau **30°** từ Lập Xuân 315°: 315 Lập Xuân, 345 Kinh Trập,
  15 Thanh Minh, 45 Lập Hạ, 75 Mang Chủng, 105 Tiểu Thử, 135 Lập Thu, 165 Bạch Lộ,
  195 Hàn Lộ, 225 Lập Đông, 255 Đại Tuyết, 285 Tiểu Hàn. Tháng bắt đầu từ chi Dần
  tại Lập Xuân; can tháng theo quy tắc "Giáp/Kỷ năm Bính khởi Dần" (bảng
  MONTH_STEM_AT_DAN). Năm Bát Tự đổi tại Lập Xuân (315°), không đổi ngày 1/1.
- Giao tiết tìm bằng phân đôi nhị phân quanh mốc ngày xấp xỉ từng Tiết.
  Độ chính xác thực đo so với sxtwl: Lập Xuân 2024 engine 08:21 UTC vs sxtwl
  08:27 UTC (sai −6 phút); Lập Xuân 2025 engine 14:08 UTC vs sxtwl 14:10 UTC (−2 phút).
  Sai số chấp nhận quanh giao tiết ~±15 phút: ca sinh trong ±30 phút quanh giao tiết
  được gắn cờ `near_jie=True` thay vì khẳng định trụ tháng/năm tuyệt đối.
- Trụ Ngày: JDN Gregorian, gz = (JDN + 49) mod 60; neo 2024-02-04 = Mậu Tuất đối
  chiếu sxtwl. Trụ Giờ: chi theo TST (23–01 Tý, 01–03 Sửu, …), can theo
  "Giáp/Kỷ ngày Giáp Tý khởi" ((ngày can mod 5)×2 + giờ chi).
- **Giờ Tý sớm/muộn**: cố định **23:00–23:59 thuộc ngày hôm sau** (muộn Tý đổi ngày),
  00:00–00:59 là Tý của ngày hiện tại. Đây là một lựa chọn; sách và phần mềm khác
  nhau (có trường phái không đổi ngày ở 23h). Engine không trộn hai quy ước.

## 3. Tân–Chủ (宾主) và Thể–Dụng (体用)

- Tân–Chủ: **Chủ (主) = Nhật trụ + Thời trụ; Tân (宾) = Niên trụ + Nguyệt trụ.**
  Gắn cho từng can, chi và từng tàng can (`label_pillars`).
- Thể–Dụng (định nghĩa đã chọn, không trộn): **Thể** = Tỷ Kiếp (比肩/劫财), Ấn
  (chính ấn/thiên ấn) theo nhật can, cộng Lộc (禄) của nhật can;
  **Dụng** = can còn lại, xếp theo lục thân (Tài, Quan Sát, Thực Thương).
  Chi thuộc Thể nếu là chi Lộc hoặc ngũ hành chi bằng hành Tỷ/Ấn.
- Định nghĩa khác gặp trong sách Manh Phái hiện đại (không cài): Thể theo vị trí
  (Nhật+Thời tự thân là Thể bất kể ngũ hành, Tân là Dụng); Dụng = bộ phận làm
  "công cụ" trong từng quan hệ Tác Công cụ thể. Hai cách này cho kết quả khác
  nhau trên nhiều lá số — J0153 phải dùng đúng định nghĩa Thể ở trên khi đối
  chiếu, hoặc ghi rõ khi đổi.

## 4. Tác Công (做功/作功)

Nguồn phân loại: mục lục `manh-phai-trung-cao-cap-giang-nghia` mục 作功
(Chế công/Hợp công/Hóa công theo cặp can–chi, tr.36–38 của bản mục lục) và các
ví dụ "穿/沖/合做功" trong `manh-phai-2022-bac-kinh-cao-cap`. Mỗi "công" là một
dict: loại, chủ thể, đối tượng, bên chủ/tân, điểm lực (nếu tính được), lý do.

- **Chế công**: can khắc can, can khắc chi (theo ngũ hành chi), chi Xung mà hai
  hành có quan hệ khắc, chi Hình có khắc. Chỉ tính là công của Chủ khi bên chế
  thuộc Chủ; bên chế ở Tân vẫn liệt kê (`ben_che_o_tan=True`).
- **Hợp công**: can hợp (5 cặp), chi Lục Hợp, Tam Hợp, Bán Hợp; tính là công khi
  có ít nhất một phía thuộc Chủ. Ngũ hành hợp hóa ghi là *ứng viên*
  (`hoa_co_dieu_kien=True`) — hợp hóa thật cần điều kiện mùa/thế, engine không
  tự khẳng định.
- **Hóa công**: (i) chuỗi Thực Thương sinh hành trung gian sinh Quan Sát
  (dạng khả thi duy nhất trong vòng sinh–khắc; xem DANG_KY_BO_SUNG.md);
  (ii) hợp hóa ứng viên thuộc Dụng có phía Chủ. **Chưa thống nhất:** cách hiểu
  Hóa như "biến quan hệ khắc thành sinh" ở từng cặp can cụ thể trong một số
  tài liệu giảng dạy không được cài vì không rút ra được quy tắc kiểm chứng
  được bằng code từ văn bản đọc được.
- **Khai Mộ/Khố (开库)**: khố Thìn/Tuất/Sửu/Mùi; mở bằng Xung (Thìn–Tuất,
  Sửu–Mùi), tam hình Sửu–Tuất–Mùi, hoặc tự hình (khố lặp). Loại khố theo lục
  thân của tàng can chính (Thìn/Tuất: Mậu; Sửu/Mùi: Kỷ) so với nhật can:
  Tài Khố / Quan Sát Khố / Ấn Khố / Thực Thương Khố (và Tỷ Kiếp Khố khi hợp).
- **Phản Cục/Phá Công**: hợp bị Xung phá (một chi trong hợp bị xung bởi chi
  ngoài hợp); chế bị hợp phá (bên chế tham gia quan hệ hợp); Tân chế vào phía
  Chủ mà đối tượng thuộc Thể (đảo ngược Tân–Chủ cục bộ).
- **Điểm lực**: kế thừa thang nguyên nhỏ của đợt 1
  (`runs/muse05/J0145/code/thang_luc.py`): gốc 2 + khoảng cách vị trí + có gốc
  tàng can + đắc lệnh tháng + chạm vị trí Chủ + hỗ trợ từ trụ khác (tối đa 2).
  Đây là thang của đợt 1, giữ nguyên để J0153 đối chiếu; không phải thang mới.

## 5. Tàng can

Bảng HIDDEN (bản khí trước) dùng chung với thang_luc v1 đợt 1:
Tý [Quý], Sửu [Kỷ, Quý, Tân], Dần [Giáp, Bính, Mậu], Mão [Ất],
Thìn [Mậu, Ất, Quý], Tỵ [Bính, Canh, Mậu], Ngọ [Đinh, Kỷ], Mùi [Kỷ, Ất, Quý],
Thân [Canh, Nhâm, Mậu], Dậu [Tân], Tuất [Mậu, Tân, Đinh], Hợi [Nhâm, Giáp].

## 6. Đặc trưng phẳng cho J0153

`to_features()` trả về đúng 30 khóa cố định trong `FEATURE_NAMES`:
đếm Chế/Hợp/Hóa theo Chủ/Tân và theo loại, tổng điểm lực Chế/Hợp của Chủ,
khố (tổng, đã mở, theo loại, theo Chủ/Tân), Phản Cục (tổng, phá hợp, phá chế,
Tân chế Chủ), số can/chi Thể/Dụng. Không thêm khóa mới khi dùng ở J0153;
đổi tập khóa phải là một engine phiên bản mới.
