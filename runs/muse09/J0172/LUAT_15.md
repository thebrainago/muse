# LUAT_15 — Đặc tả tính được của 15 luật cốt lõi Manh Phái (盲派)

Thể–Dụng (體用) và Tác Công (做功). Mỗi luật gắn **một** bài toán nhị phân
(cột nhãn) và **một** hướng dự đoán. Mọi luật được vận hành hóa sao cho kiểm
định một phía luôn là phía "greater": luật bắn ⇒ xác suất nhãn = 1 cao hơn
nền (base rate). Với luật hướng ngược (MP06, MP10, MP12, MP14) nhãn đã được
định nghĩa theo hướng bất lợi, nên "greater" vẫn đúng chiều dự đoán.

## Quy ước chung

- Vị trí trụ: 0 = năm, 1 = tháng (**khách** 客), 2 = ngày, 3 = giờ (**chủ** 主).
- Thập thần (十神) tính cho can lộ và tàng can (藏干). "Hiện diện" = lộ can
  hoặc tàng can, trừ khi luật nói rõ "lộ can/thấu can".
- Ngũ hợp can (五合): Giáp–Kỷ hóa Thổ, Ất–Canh hóa Kim, Bính–Tân hóa Thủy,
  Đinh–Nhâm hóa Mộc, Mậu–Quý hóa Hỏa.
- Lục hợp chi (六合): Tý–Sửu hóa Thổ, Dần–Hợi hóa Mộc, Mão–Tuất hóa Hỏa,
  Thìn–Dậu hóa Kim, Tỵ–Thân hóa Thủy, Ngọ–Mùi hóa Thổ (quy ước Ngọ–Mùi lấy
  Thổ; một số trường phái lấy Hỏa — ghi nhận ở KHOANG_TRONG.md).
- Lục xung (六沖): hai chi cách nhau 6.
- Xuyên (穿): 6 cặp đề bài cho — Tý–Mùi, Sửu–Ngọ, Dần–Tỵ, Thân–Hợi,
  Mão–Thìn, Dậu–Tuất. Lưu ý trung thực: bộ cặp này trùng đúng lục hại (六害)
  cổ điển; bộ khung giữ tên "xuyên" theo đề và không tách thành hai khái niệm.
- Hình (刑): Dần–Tỵ–Thân, Sửu–Tuất–Mùi, Tý–Mão; tự hình Thìn/Ngọ/Dậu/Hợi.
- Khố (庫): Thìn, Tuất, Sửu, Mùi. "Khố chứa tài" = chi khố mà tàng can có
  thần tài (Chính Tài/Thiên Tài).
- Thông căn (通根): nhật chủ có tàng can cùng hành ở ít nhất một chi.
  "Vượng proxy": thông căn ở ≥ 2 chi, hoặc lộc hiện diện kèm ≥ 1 căn. Đây là
  proxy vận hành hóa, không phải phán đoán vượng suy đầy đủ.
- Lộc (祿) theo can ngày; Nhận (刃) chỉ định nghĩa cho can dương.
- Mộ khố theo hành (墓庫): Mộc→Mùi, Hỏa→Tuất, Thổ→Thìn, Kim→Sửu, Thủy→Thìn.

## 15 luật

| Mã | Luật | Định nghĩa bắn (tính được) | Cột nhãn | Hướng dự đoán |
|---|---|---|---|---|
| MP01 | Tài/Quan khách bị chủ hợp lấy | Can lộ năm/tháng là tài hoặc quan, và hợp can với can ngày hoặc can giờ | `y_giau_dia_vi` | bắn ⇒ giàu/địa vị > nền |
| MP02 | Thực Thương chế Quan Sát | Thực thần/thương quan lộ can và quan/thất sát hiện diện (hành thực thương khắc hành quan sát theo cấu trúc thập thần) | `y_quyen_lanh_dao` | bắn ⇒ quyền/lãnh đạo > nền |
| MP03 | Tỷ Kiếp chế Tài | Nhật chủ vượng proxy, tỷ kiếp hiện diện, tài hiện diện | `y_giau_dia_vi` | bắn ⇒ giàu/địa vị > nền |
| MP04 | Thương quan hợp Sát | Thương quan lộ can hợp can với thất sát lộ can | `y_quyen_lanh_dao` | bắn ⇒ quyền/lãnh đạo > nền |
| MP05 | Khố tài bị xung khai | Khố chứa tài bị một chi khác trong cục lục xung | `y_giau_dia_vi` | bắn ⇒ giàu/địa vị > nền |
| MP06 | Khố tài bị hợp khóa | Khố chứa tài bị lục hợp và không bị xung khai | `y_tai_kho_phat` | bắn ⇒ tài khó phát > nền (ngược MP05) |
| MP07 | Quan/Tài nhập mộ ở giờ | Chi giờ là mộ của hành quan (hoặc hành tài) và quan (hoặc tài) hiện diện | `y_ung_ky_muon` | bắn ⇒ ứng kỳ muộn > nền |
| MP08 | Thực thần sinh Tài | Thực thần và tài cùng hiện diện, ít nhất một lộ can | `y_giau_on_dinh` | bắn ⇒ giàu ổn định > nền |
| MP09 | Quan khách, chế ở chủ | Quan hiện diện ở năm/tháng; thực thương hoặc ấn hiện diện ở ngày/giờ | `y_quyen_lanh_dao` | bắn ⇒ quyền/lãnh đạo > nền |
| MP10 | Lộc/Nhận bị xung/xuyên | Chi lộc hoặc nhận của nhật chủ hiện diện và bị chi khác xung hoặc xuyên | `y_bien_dong` | bắn ⇒ biến động lớn > nền |
| MP11 | Hợp hóa đổi Thể/Dụng | Cặp can hợp hóa thành hành khác hành nhật chủ và hành hóa thuộc tài/quan/thực thương so với nhật chủ | `y_doi_huong` | bắn ⇒ đổi hướng cục > nền |
| MP12 | Xuyên vào cung ngày/giờ | Cặp xuyên chạm trụ ngày hoặc giờ | `y_trac_tro` | bắn ⇒ trắc trở > nền |
| MP13 | Tài/Quan thấu can có gốc | Tài/quan lộ can và có tàng can cùng hành trong cục | `y_giau_dia_vi` | bắn ⇒ giàu/địa vị > nền (lực mạnh hơn) |
| MP14 | Nhật chủ vô căn | Không thông căn ở chi nào | `y_the_yeu_kho_thanh` | bắn ⇒ thể yếu/khó thành > nền |
| MP15 | Lưu niên xung khai khố / hợp động chữ làm công | Năm sự kiện `event_year`: chi lưu niên xung hoặc lục hợp khố chứa tài, hoặc can lưu niên hợp can tài/quan/thực thương trong cục | `y_su_kien` | bắn ⇒ sự kiện trong cửa sổ > nền |

## Ghi chú vận hành hóa (tinh chỉnh so với đề, ghi rõ)

- MP02: quan hệ khắc giữa thực thương và quan sát là hệ quả cấu trúc của
  thập thần (hành được nhật chủ sinh luôn khắc hành khắc nhật chủ), nên điều
  kiện tính được rút gọn thành đồng hiện diện, với thực thương phải lộ can.
- MP03: "nhật chủ vượng" thay bằng proxy thông căn/lộc nêu trên.
- MP06: thêm điều kiện "không bị xung khai" để tách khỏi MP05.
- MP07: "nhập mộ" vận hành hóa theo chi giờ là mộ khố của hành quan/tài;
  không đòi hỏi chính chữ quan/tài nằm trong tàng can giờ.
- MP11: "đổi Thể/Dụng" vận hành hóa thành hành hóa thuộc nhóm dụng
  tài/quan/thực thương và khác hành nhật chủ; không xét điều kiện hóa khí
  thành công đầy đủ (mùa, căn khí) của cổ pháp.
- MP15: chỉ mô hình hóa lưu niên (流年) tại `event_year`; đại vận (大運)
  chưa mô hình hóa (xem KHOANG_TRONG.md). Đây là định nghĩa vận hành hóa
  phục vụ kiểm thử khung trên dữ liệu mô phỏng.

## Cổng đánh giá định sẵn (áp cho mọi luật, trên tập test)

precision ≥ 0,70; coverage ≥ 0,15; n_fired ≥ 15; cận dưới khoảng tin cậy
bootstrap 95% của precision > nền; q_BH < 0,05 (FDR Benjamini–Hochberg trên
15 luật, p đầu vào là Fisher exact một phía "greater").

## Dữ liệu của lần chạy này

`DU_LIEU_MO_PHONG`: nhãn mô phỏng độc lập với luật (mô hình null thuần), seed
cố định. Kết quả chỉ kiểm thử khung, **không** phải bằng chứng về luật thật.
Tín hiệu cấy chỉ xuất hiện trong unit test riêng (kiểm thử pipeline phát hiện
được tín hiệu khi có), không nằm trong dataset chính.
