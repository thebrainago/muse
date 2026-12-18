# Chẩn đoán vì sao J0158 đạt 0/3 (J0170)

Số liệu từ `code/diagnose.py` và `PHAN_BO_DAC_TRUNG.csv` (181 lá có lá số;
80 ca có nhãn `giau_lon` 40/40; test có nhãn 40 ca 20/20).

## Phân bố đặc trưng (toàn mẫu 181 lá)
- Trung tâm định nghĩa: Throat 72,4%, Sacral 67,4%, G 61,3%, Root 56,9%,
  Spleen 51,4%, SolarPlexus 49,2%, Ajna 48,1%, Heart 31,5%, Head 28,7%.
- Type: Generator 37,6%, MG 29,8%, Projector 18,2%, Manifestor 13,8%,
  Reflector 0,6%. Authority: Emotional 49,2%, Sacral 34,3%, Splenic 7,7%,
  Mental 3,3%, Self-Projected 2,8%, Ego Manifested 1,7%, Ego Projected
  0,6%, Lunar 0,6%. Definition: Split 45,9%, Single 40,3%, Triple 12,7%.
- Kênh hiếm nhất: 26–44 (6/181), 11–56 (7), 10–20 (11); phổ biến nhất
  47–64 (30), 23–43 (25). Mọi cổng kích hoạt 42–74/181 (không cổng nào
  vắng/mọi nơi). Chi tiết từng Gate/Channel/Center/Type/Authority/Profile/
  Definition, toàn mẫu và theo nhãn: `PHAN_BO_DAC_TRUNG.csv` (139 dòng).

## Ba luật cũ dưới góc độ tần suất
- HD02 (`channel_21_45`) quá hiếm: bắn 6/40 test (< ngưỡng `n_fired ≥ 15`
  của cổng) nên **không thể qua cổng dù precision 100%**; Wilson của 4/6
  rộng 0,603 ([0,300; 0,903]). Train còn bắn 5 với precision 0,000 — dấu
  hiệu đảo chiều train→test điển hình của luật hiếm + nhiễu.
- HD01 (`center_Heart`) bắn 14/40, vẫn dưới ngưỡng 15; precision test đúng
  bằng nền 0,500 (train 0,286) — không có hiệu ứng quan sát được.
- HD07 (`center_Sacral`) quá phổ biến: bắn 26/40 (65%); precision 0,615,
  Wilson [0,425; 0,776] rộng 0,350, cận dưới dưới nền. Luật phổ biến bị
  chặn bởi trần precision: muốn qua cổng ở fired=26 cần ≥19/26 = 0,731.

## Chọn mẫu và nhãn
- Khung là người nổi tiếng có giờ sinh AA/A (181 lá; nhãn chỉ 80 ca), không
  phải dân số chung; nhãn dương là giàu lớn có nguồn, nhãn âm là "không có
  dấu hiệu giàu lớn" chứ không đo tài sản trực tiếp (J0158 đã ghi).
- Mất cân bằng quan sát được: nhãn dương 30 nam/10 nữ, nhãn âm 26 nam/14
  nữ; năm sinh trung vị nhãn dương 1944 vs nhãn âm 1928 (chênh 16 năm) —
  cơ hội tích lũy tài sản/tư liệu theo thời đại có thể trộn lẫn với mọi
  đặc trưng lá số; 79/80 ca có nhãn từ một nguồn khung (J0146), chỉ 1 ca
  từ khung J0142. `lanh_dao` trống, `nghe_thuat`/`ly_hon` chưa thu thập nên
  7/10 giả thuyết gợi ý không kiểm được.

## Tách nguyên nhân 0/3
1. **Thiếu mẫu/nhãn (chính)**: test có nhãn chỉ 40 ca; power qua cổng đầy
   đủ ở precision thật 70% chỉ 16–51% tùy tỷ lệ bắn (POWER_ANALYSIS.md).
2. **Luật hiếm/quá phổ biến**: HD02 và HD01 trượt ngay điều kiện
   `n_fired ≥ 15`; HD07 phổ biến tới mức precision cần ≥0,731.
3. **Hiệu ứng thật yếu/không có**: HD01 bằng nền, HD02 đảo dấu train→test;
   chỉ HD07 có tín hiệu yếu (lift +0,115, Fisher p 0,048 nhưng q 0,144) —
   không phân biệt được với nhiễu ở cỡ mẫu này.
4. **Lỗi engine**: có 1 lỗi thật (góc Incarnation Cross) nhưng không chạm
   đặc trưng nào của 3 luật; tái lập khớp 100% — không phải nguyên nhân.
5. **Cổng chặt so với cỡ mẫu**: cổng đòi đồng thời precision ≥70%,
   n_fired ≥15, Wilson_lo > nền, q<0,05; ở n_test=40 điều này tương đương
   đòi precision quan sát 0,73–0,80 tùy fired (xem POWER_ANALYSIS.md), và
   với precision thật ≤65% thì tăng mẫu cũng không cứu được vì điều kiện
   precision ≥70% tự nó đã loại hiệu ứng vừa.
