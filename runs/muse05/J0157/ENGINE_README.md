# ENGINE_README — humandesign_v2.py (J0157)

## Cài đặt
- Cần `pyswisseph` (tên gói import là `swisseph`): `pip install pyswisseph` (đã kiểm chứng bản 2.10.03 trên máy worker).
- Không cần file ephemeris ngoài: `pyswisseph` dùng thuật toán nội bộ của Swiss Ephemeris khi không đặt đường dẫn thư mục ephemeris.

## API
```python
from humandesign_v2 import compute_hd_chart, extract_hd_features

chart = compute_hd_chart(dt_utc, node="true", design_arc_deg=88.0)
feats = extract_hd_features(chart)
```
- `dt_utc`: datetime có múi (naive được hiểu là UTC).
- `node`: `"true"` (mặc định, True Node) hoặc `"mean"` (Mean Node).
- `design_arc_deg`: cung Design, mặc định 88.0; giá trị khác phục vụ ablation ở J0158.

## Cách tính
- Kinh độ hoàng đạo **biểu kiến, nhiệt đới (tropical), địa tâm** bằng `swisseph.calc_ut(..., FLG_SWIEPH)`.
- Personality: 13 thiên thể lúc sinh — Sun, Earth (=Sun+180°), NorthNode, SouthNode (=NorthNode+180°), Moon, Mercury, Venus, Mars, Jupiter, Saturn, Uranus, Neptune, Pluto.
- Design: giải bằng **chia đôi (bisection)** tìm thời điểm trước sinh có kinh độ Mặt Trời = kinh độ Mặt Trời lúc sinh − `design_arc_deg` (mod 360), tới sai số **< 1 giây cung** (`design_error_arcsec`). Không trừ 88 ngày. Khoảng cách thật dao động ~86,9–91,7 ngày tùy tốc độ biểu kiến của Mặt Trời.
- Rave Mandala: cổng 41 bắt đầu tại 302,0000°; 64 cổng × 5,625°; 6 hào × 0,9375°; thứ tự cổng lấy theo đề và đã đối chiếu nguồn công khai (docs.rs lxephemeris-core, gethumandesign.com, thehumandesignsystem.com — cả ba khớp). Bảng đầy đủ: `mandala_table.csv`.

## Trung tâm, kênh, Definition, Type, Authority, Profile
- 9 trung tâm: Head, Ajna, Throat, G, Heart (Ego), Spleen, Sacral, Solar Plexus, Root. Trung tâm định nghĩa khi có ít nhất một kênh đủ hai cổng kích hoạt (Personality hoặc Design).
- 36 kênh theo bảng chuẩn (nguồn: akarion.de/en/knowledge/channels, đối chiếu thescienceofdifferentiation.com/channels và humandesignhub.app). Gates 10, 20, 34, 57 thuộc 3 kênh.
- Definition: None / Single / Split / Triple Split / Quadruple Split theo số thành phần liên thông của các trung tâm định nghĩa qua kênh.
- Type: Reflector khi không trung tâm nào định nghĩa; Manifesting Generator khi Sacral định nghĩa và có đường nối motor→Throat; Generator khi Sacral định nghĩa mà không nối motor→Throat; Manifestor khi Sacral không định nghĩa nhưng motor nối Throat; còn lại Projector. Motor = Heart, Sacral, Solar Plexus, Root. "Đường nối" hiểu là **cùng thành phần liên thông** với Throat (nối trực tiếp hoặc qua chuỗi, ví dụ Sacral–G–Throat ở lá số Marie Curie; Heart–G–Throat ở lá số Ra Uru Hu) — cách hiểu nối trực tiếp cho Generator/Projector sai với cả hai lá số tham chiếu này.
- Authority theo thứ bậc: Solar Plexus định nghĩa → Emotional; Sacral → Sacral; Spleen → Splenic; Heart → Ego (Manifested nếu Heart nối Throat, ngược lại Ego Projected); G → Self-Projected; còn trung tâm định nghĩa (Head/Ajna/Throat) → Mental/Environmental; không trung tâm nào định nghĩa → Lunar.
- Profile: hào Mặt Trời Personality / hào Mặt Trời Design.
- Incarnation Cross: 4 cổng (P.Sun, P.Earth, D.Sun, D.Earth) + góc theo Profile (Right Angle: 1/3, 1/4, 2/4, 2/5, 3/5; Juxtaposition: 4/1, 5/1, 5/2, 6/2; Left Angle: còn lại). Job không yêu cầu tên thập tự; engine chỉ trả 4 cổng + góc.

## `extract_hd_features`
Trả dict phẳng: `type`, `authority`, `profile`, `definition`; 9 cờ `center_<tên>` 0/1; 36 cờ `channel_<a>_<b>` 0/1; 64 cờ `gate_<n>` 0/1 cho cổng kích hoạt (13 thiên thể P + 13 D = 26 lần kích hoạt, cổng trùng đếm 1 lần); `personality_sun_gate/line`, `design_sun_gate/line`, `personality_earth_gate`, `design_earth_gate`.
