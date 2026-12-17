# manhphai_v2 — hướng dẫn dùng nhanh (J0151, muse05)

Engine Manh Phái đợt 2, chỉ dùng thư viện chuẩn Python ≥3.9 (zoneinfo).
Quy ước đầy đủ: `runs/muse05/J0151/QUY_UOC.md`. Đăng ký trước:
`runs/muse05/J0151/DANG_KY_TRUOC.md` + `DANG_KY_BO_SUNG.md`.

```python
import sys; sys.path.insert(0, "shared")
from datetime import datetime
from zoneinfo import ZoneInfo
import manhphai_v2 as mp

# 1) Tứ trụ từ giờ sinh địa phương + kinh độ nơi sinh (đông dương, tây âm)
r = mp.pillars_from_datetime(
    datetime(1990, 5, 15, 9, 30, tzinfo=ZoneInfo("Asia/Shanghai")), 116.4)
print([t["ten"] for t in r["tru"]], r["chan_thai_duong_thoi"], r["near_jie"])

# 2) Phân tích từ tứ trụ dạng chỉ số (can 0-9 Giáp..Quý, chi 0-11 Tý..Hợi)
a = mp.analyze(r["can"], r["chi"])
print(a["nhan_chu_tan"]["can"])      # nhãn Chủ/Tân từng can
print(a["the_dung"])                 # Thể/Dụng theo định nghĩa đã đăng ký
print(a["che_cong"], a["hop_cong"], a["hoa_cong"], a["khai_kho"], a["phan_cuc"])

# 3) Vector đặc trưng phẳng cố định cho J0153
f = mp.to_features(a)                # khóa đúng FEATURE_NAMES (30 cột)
```

Chạy test: `cd shared && python3 -m unittest test_manhphai_v2` (16 tests).
Lưu ý: 23:00–23:59 tính là Tý của ngày hôm sau (quy ước cố định của engine);
ca sinh trong ±30 phút quanh giao tiết có cờ `near_jie=True`.
