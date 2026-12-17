# TEST_REPORT — J0157

Lệnh chạy (trong thư mục nộp):
```
python3 -m unittest test_humandesign_v2 -v
```
Kết quả: **21/21 test đạt (OK)**, thời gian ~0,1 giây. Cài đặt: `pip install pyswisseph` (2.10.03).

## Bảng đối chiếu lá số tham chiếu công khai (kỳ vọng vs tính được)

| Người | Giờ sinh UTC | Type kỳ vọng → tính được | Authority | Profile | P.Sun | P.Earth | D.Sun | D.Earth | Sai số Design | Ngày Design trước sinh |
|---|---|---|---|---|---|---|---|---|---|---|
| Albert Einstein | 1879-03-14 10:50 | Generator → Generator | Emotional → Emotional | 1/4 → 1/4 | 36.1 → 36.1 | 6 → 6 | 11.4 → 11.4 | 12 → 12 | 0,46″ | 86,92 |
| Marie Curie | 1867-11-07 10:35 | Manifesting Generator → Manifesting Generator | Emotional → Emotional | 2/4 → 2/4 | 1.2 → 1.2 | 2 → 2 | 7.4 → 7.4 | 13 → 13 | −0,08″ | 89,74 |
| Marilyn Monroe | 1926-06-01 17:30 | Projector → Projector | Emotional → Emotional | 6/2 → 6/2 | 16.6 → 16.6 | 9 → 9 | 63.2 → 63.2 | 64 → 64 | 0,22″ | 89,95 |
| Salvador Dalí | 1904-05-11 08:45 | Projector → Projector | Emotional → Emotional | 2/4 → 2/4 | 23.2 → 23.2 | 43 → 43 | 49.4 → 49.4 | 4 → 4 | −0,60″ | 89,02 |
| Ernest Hemingway | 1899-07-21 14:00 | Manifesting Generator → Manifesting Generator | Emotional → Emotional | 3/5 → 3/5 | 56.3 → 56.3 | 60 → 60 | 3.5 → 3.5 | 50 → 50 | 0,54″ | 91,71 |
| Frida Kahlo | 1907-07-06 15:07 | Manifestor → Manifestor | Emotional → Emotional | 5/1 → 5/1 | 39.5 → 39.5 | 38 → 38 | 51.1 → 51.1 | 57 → 57 | −0,49″ | 91,29 |
| Ra Uru Hu | 1948-04-09 05:05 | Manifestor → Manifestor | Splenic → Splenic | 5/1 → 5/1 | 51.5 → 51.5 | 57 → 57 | 61.1 → 61.1 | 62 → 62 | −0,93″ | 87,66 |

Kết quả: **7/7 lá số khớp toàn bộ trường đã công bố** (Type, Authority, Profile, cổng/hào Mặt Trời P và D, cổng Trái Đất P và D). Nguồn từng lá số: `reference_charts.csv`.

## Các kiểm nghiệm khác trong bộ test
- Design: |sai số| < 1 giây cung ở cả 7 ca; khoảng cách 86,9–91,7 ngày (không cố định 88 ngày; Hemingway/Kahlo hơi trên 90 ngày vì tốc độ biểu kiến Mặt Trời thay đổi — đề ghi "khoảng 86–90 ngày" là xấp xỉ).
- Biên mandala: 302,0000° → cổng 41 hào 1; 302+5,625° → cổng 19 hào 1; biên hào 0,9375°; ngay trước 302° → cổng 60 hào 6.
- Trái Đất = Mặt Trời + 180° và Nam Giao Điểm = Bắc Giao Điểm + 180° ở cả P và D.
- Reflector: ca quét được 1990-01-03T12:00Z → Type Reflector, Authority Lunar, Definition None (test khóa ca này).
- Ablation: `design_arc_deg=80` cho JD Design khác 88 và vẫn đạt < 1 giây cung (phục vụ J0158).
- `node="mean"` cho kinh độ nút khác True Node.
- Features: đủ 9 trung tâm, 36 kênh, 64 cổng; cờ nhị phân 0/1.
