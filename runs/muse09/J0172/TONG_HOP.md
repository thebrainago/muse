# TONG_HOP — J0172 (DU_LIEU_MO_PHONG)

## Thiết kế

- Dữ liệu mô phỏng null thuần n=800, seed 20261218: ngày giờ sinh
  ngẫu nhiên 1950–2000 (UTC+7), nhãn Bernoulli độc lập với tứ trụ/luật.
  Mục đích: kiểm thử khung phát hiện đúng 'không có tín hiệu' và các
  cổng thống kê vận hành đúng; không diễn giải như kết quả thật.
- Chia train/test phân tầng (tổng nhãn dương) tất định theo sha256(id):
  train 640,
  test 160; cổng chấm trên test, precision train ghi kèm để đối chiếu.
- Mỗi luật: precision, coverage, nền, lift, bootstrap CI 95% (2.000 lần),
  Wilson 95%, Fisher exact một phía, p hoán vị (10.000 lần), q_BH trên
  15 luật, odds ratio + CI, Cohen's h, (precision−nền)/SE.
- Cổng định sẵn: precision ≥ 0,70, coverage ≥ 0,15, n_fired ≥ 15,
  cận dưới bootstrap CI > nền, q_BH < 0,05.

## Kết quả trên test (số do code tính, nguồn KET_QUA.csv)

| Mã | n_fired | precision | coverage | nền | lift | q_BH | cổng |
|---|---|---|---|---|---|---|---|
| MP01 | 44 | 0.364 | 0.275 | 0.331 | 1.098 | 0.7734 | trượt |
| MP02 | 68 | 0.176 | 0.425 | 0.150 | 1.176 | 0.6969 | trượt |
| MP03 | 105 | 0.314 | 0.656 | 0.331 | 0.949 | 0.9123 | trượt |
| MP04 | 1 | 1.000 | 0.006 | 0.150 | 6.667 | 0.5625 | trượt |
| MP05 | 16 | 0.562 | 0.100 | 0.331 | 1.698 | 0.2964 | trượt |
| MP06 | 20 | 0.300 | 0.125 | 0.388 | 0.774 | 0.9279 | trượt |
| MP07 | 32 | 0.531 | 0.200 | 0.375 | 1.417 | 0.2964 | trượt |
| MP08 | 78 | 0.359 | 0.487 | 0.300 | 1.197 | 0.3921 | trượt |
| MP09 | 120 | 0.117 | 0.750 | 0.150 | 0.778 | 0.9866 | trượt |
| MP10 | 16 | 0.250 | 0.100 | 0.256 | 0.976 | 0.8551 | trượt |
| MP11 | 54 | 0.407 | 0.338 | 0.400 | 1.019 | 0.8255 | trượt |
| MP12 | 57 | 0.333 | 0.356 | 0.356 | 0.936 | 0.9123 | trượt |
| MP13 | 109 | 0.339 | 0.681 | 0.331 | 1.025 | 0.8255 | trượt |
| MP14 | 17 | 0.294 | 0.106 | 0.281 | 1.046 | 0.8255 | trượt |
| MP15 | 46 | 0.348 | 0.287 | 0.287 | 1.210 | 0.5678 | trượt |

Luật qua cổng: 0/15. Với nhãn null độc lập, kỳ vọng đúng của khung là không luật nào
qua cổng một cách hệ thống; bất kỳ luật nào 'đạt' đơn lẻ ở đây cũng
chỉ là nhiễu mô phỏng và phải đọc kèm q_BH, không phải phát hiện thật.

## Đọc kết quả đúng cách

- Precision quanh nền và lift quanh 1 là dấu hiệu khung hoạt động đúng
  trên null, không phải kết luận về Manh Phái.
- Muốn kết luận về luật thật cần dữ liệu thật: nhân vật công khai có giờ
  sinh tin cậy (vd Astro-Databank hạng AA/A) + nhãn khách quan có URL,
  đăng ký trước rồi mới chấm (xem KHOANG_TRONG.md).
- Tín hiệu cấy chỉ có trong unit test riêng để chứng minh pipeline
  phát hiện được tín hiệu khi nó tồn tại; không nằm trong dataset này.
