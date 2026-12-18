"""Tính tứ trụ Bát Tự (八字) từ ngày giờ sinh.

Quy ước (ghi rõ để tái lập):
- Năm đổi tại Lập Xuân (立春), tức kinh độ Mặt Trời biểu kiến = 315°.
- Tháng đổi tại các tiết (節), mỗi 30° kể từ 315°; tháng Dần bắt đầu tại Lập Xuân.
- Ngày đổi lúc 23:00 giờ địa phương (giờ Tý đầu ngày hôm sau thuộc ngày hôm sau).
- Can giờ theo ngũ thử độn (五鼠遁) từ can ngày (sau khi đã lăn ngày lúc 23:00).
- Kinh độ Mặt Trời: thuật toán độ chính xác thấp của Meeus (Astronomical
  Algorithms, chương vị trí Mặt Trời), sai số điển hình ~0,01°, tương đương
  khoảng 15 phút thời gian quanh thời điểm tiết khí. Đây là giới hạn đã biết,
  xem NOTES.md / KHOANG_TRONG.md.
- Neo ngày: 2000-01-01 = Mậu Ngọ (戊午); kiểm chứng chéo 1949-10-01 = Giáp Tý
  (甲子) và 2024-01-01 = Giáp Tý trong tests.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone

STEMS = ["Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ", "Canh", "Tân", "Nhâm", "Quý"]
STEMS_HAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
BRANCHES = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi",
            "Thân", "Dậu", "Tuất", "Hợi"]
BRANCHES_HAN = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未",
                "申", "酉", "戌", "亥"]
# Hành: Mộc 木, Hỏa 火, Thổ 土, Kim 金, Thủy 水
ELEMENTS = ["Mộc", "Hỏa", "Thổ", "Kim", "Thủy"]
STEM_ELEMENT = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]          # chỉ số vào ELEMENTS
BRANCH_ELEMENT = [4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4]
# Tàng can (藏干) theo thứ tự bản khí, trung khí, dư khí (quy ước phổ biến).
HIDDEN_STEMS = [
    [9],          # Tý: Quý
    [5, 9, 7],    # Sửu: Kỷ, Quý, Tân
    [0, 2, 4],    # Dần: Giáp, Bính, Mậu
    [1],          # Mão: Ất
    [4, 1, 9],    # Thìn: Mậu, Ất, Quý
    [2, 4, 6],    # Tỵ: Bính, Mậu, Canh
    [3, 5],       # Ngọ: Đinh, Kỷ
    [5, 3, 1],    # Mùi: Kỷ, Đinh, Ất
    [6, 8, 4],    # Thân: Canh, Nhâm, Mậu
    [7],          # Dậu: Tân
    [4, 7, 3],    # Tuất: Mậu, Tân, Đinh
    [8, 0],       # Hợi: Nhâm, Giáp
]


@dataclass(frozen=True)
class Pillar:
    stem: int    # 0..9
    branch: int  # 0..11

    @property
    def name(self) -> str:
        return f"{STEMS[self.stem]} {BRANCHES[self.branch]}"

    @property
    def han(self) -> str:
        return STEMS_HAN[self.stem] + BRANCHES_HAN[self.branch]

    @classmethod
    def from_names(cls, text: str) -> "Pillar":
        parts = text.strip().split()
        if len(parts) != 2:
            raise ValueError(f"Trụ không hợp lệ: {text!r} (cần dạng 'Giáp Tý')")
        return cls(STEMS.index(parts[0]), BRANCHES.index(parts[1]))


@dataclass(frozen=True)
class FourPillars:
    year: Pillar
    month: Pillar
    day: Pillar
    hour: Pillar

    @property
    def pillars(self) -> list[Pillar]:
        return [self.year, self.month, self.day, self.hour]

    @property
    def stems(self) -> list[int]:
        return [p.stem for p in self.pillars]

    @property
    def branches(self) -> list[int]:
        return [p.branch for p in self.pillars]

    @property
    def day_stem(self) -> int:
        return self.day.stem

    def __str__(self) -> str:
        return " | ".join(p.name for p in self.pillars)

    @classmethod
    def from_names(cls, year: str, month: str, day: str, hour: str) -> "FourPillars":
        return cls(*(Pillar.from_names(s) for s in (year, month, day, hour)))


def sun_longitude(dt_utc: datetime) -> float:
    """Kinh độ Mặt Trời biểu kiến (độ, 0..360) theo Meeus độ chính xác thấp."""
    if dt_utc.tzinfo is None:
        raise ValueError("dt_utc phải có tzinfo")
    dt_utc = dt_utc.astimezone(timezone.utc)
    # Julian Day
    y, m = dt_utc.year, dt_utc.month
    d = dt_utc.day + (dt_utc.hour + dt_utc.minute / 60 + dt_utc.second / 3600) / 24
    if m <= 2:
        y -= 1
        m += 12
    a = y // 100
    b = 2 - a + a // 4
    jd = int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + b - 1524.5
    n = jd - 2451545.0
    mean_long = (280.460 + 0.9856474 * n) % 360
    anomaly = math.radians((357.528 + 0.9856003 * n) % 360)
    lam = mean_long + 1.915 * math.sin(anomaly) + 0.020 * math.sin(2 * anomaly)
    return lam % 360


def _angle_diff(a: float, b: float) -> float:
    """Hiệu a-b gói về (-180, 180]."""
    return (a - b + 180) % 360 - 180


def lichun_utc(year: int) -> datetime:
    """Thời điểm Lập Xuân (kinh độ 315°) của năm dương lịch `year`, giờ UTC.

    Tìm bằng chia đôi trong cửa sổ 1-10/2 (Lập Xuân luôn rơi trong khoảng này
    ở thời hiện đại).
    """
    lo = datetime(year, 2, 1, tzinfo=timezone.utc)
    hi = datetime(year, 2, 10, tzinfo=timezone.utc)
    for _ in range(60):
        mid = lo + (hi - lo) / 2
        if _angle_diff(sun_longitude(mid), 315.0) < 0:
            lo = mid
        else:
            hi = mid
    return lo + (hi - lo) / 2


# Neo ngày: 2000-01-01 = Mậu Ngọ. Chỉ số lục thập hoa giáp (0 = Giáp Tý):
# Mậu Ngọ: can 4, chi 6 -> chỉ số 54.
_DAY_ANCHOR_DATE = date(2000, 1, 1)
_DAY_ANCHOR_INDEX = 54


def day_pillar(d: date) -> Pillar:
    idx = (_DAY_ANCHOR_INDEX + (d - _DAY_ANCHOR_DATE).days) % 60
    return Pillar(idx % 10, idx % 12)


def year_pillar_of(solar_year: int) -> Pillar:
    """Trụ năm cho năm tiết khí (1984 = Giáp Tý)."""
    idx = (solar_year - 1984) % 60
    return Pillar(idx % 10, idx % 12)


def four_pillars(dt_local: datetime, tz_offset_hours: float) -> FourPillars:
    """Tứ trụ từ datetime địa phương (naive) và độ lệch múi giờ (giờ, vd +7).

    Không xử lý giờ mùa hè (DST) hay hiệu chỉnh kinh độ địa phương / giờ
    Mặt Trời thật; người dùng phải tự quy đổi trước nếu cần. Xem KHOANG_TRONG.md.
    """
    if dt_local.tzinfo is not None:
        raise ValueError("dt_local phải là naive (giờ địa phương), kèm tz_offset_hours")
    dt_utc = (dt_local - timedelta(hours=tz_offset_hours)).replace(tzinfo=timezone.utc)

    # --- Năm: đổi tại Lập Xuân ---
    solar_year = dt_local.year
    if dt_utc < lichun_utc(dt_local.year):
        solar_year -= 1
    yp = year_pillar_of(solar_year)

    # --- Tháng: mỗi tiết 30° kể từ 315° (Dần) ---
    lam = sun_longitude(dt_utc)
    month_idx = int(((lam - 315.0) % 360) // 30)      # 0 = Dần ... 11 = Sửu
    month_branch = (2 + month_idx) % 12
    # Ngũ hổ độn: can tháng Dần theo can năm
    month_stem_start = (yp.stem % 5) * 2 + 2
    mp = Pillar((month_stem_start + month_idx) % 10, month_branch)

    # --- Ngày: đổi lúc 23:00 địa phương ---
    eff_date = dt_local.date() + timedelta(days=1) if dt_local.hour >= 23 else dt_local.date()
    dp = day_pillar(eff_date)

    # --- Giờ: ngũ thử độn ---
    hour_branch = ((dt_local.hour + 1) // 2) % 12
    hour_stem = ((dp.stem % 5) * 2 + hour_branch) % 10
    hp = Pillar(hour_stem, hour_branch)

    return FourPillars(yp, mp, dp, hp)
