"""Human Design v2 engine bản sửa J0170 (hd_v2_fixed).

Kế thừa nguyên trạng humandesign_v2.py của J0157, chỉ sửa lỗi thật đã
chứng minh ở KIEM_ENGINE.md/THAY_DOI.md: phân loại góc Incarnation Cross
theo Profile (Juxtaposition chỉ 4/1; Left Angle gồm 4/6, 5/1, 5/2, 6/2,
6/3; Right Angle gồm 1/3, 1/4, 2/4, 2/5, 3/5, 3/6). Đồng thời tách hàm
thuần classify_centers()/profile_angle() để kiểm logic bằng ca tổng hợp.
Không đổi thiên văn, mandala, kênh, trung tâm, Type, Authority, Profile,
Definition hay extract_hd_features.

API bắt buộc:
    compute_hd_chart(dt_utc, *, node="true", design_arc_deg=88.0) -> dict
    extract_hd_features(chart) -> dict

Tính thiên văn bằng pyswisseph: kinh độ hoàng đạo biểu kiến, nhiệt đới
(tropical), địa tâm. Personality lúc sinh; Design là thời điểm trước sinh
mà kinh độ Mặt Trời đúng bằng kinh độ Mặt Trời lúc sinh trừ
design_arc_deg (mặc định 88°, mod 360), giải bằng chia đôi tới sai số
< 1 giây cung. KHÔNG dùng cách trừ 88 ngày.
"""
from __future__ import annotations

from datetime import datetime, timezone

import swisseph as swe

# --- Rave Mandala -----------------------------------------------------------
MANDALA_START_DEG = 302.0  # cổng 41 hào 1 bắt đầu tại 2°00'00" Bảo Bình
GATE_ORDER = [
    41, 19, 13, 49, 30, 55, 37, 63, 22, 36, 25, 17, 21, 51, 42, 3, 27, 24,
    2, 23, 8, 20, 16, 35, 45, 12, 15, 52, 39, 53, 62, 56, 31, 33, 7, 4,
    29, 59, 40, 64, 47, 6, 46, 18, 48, 57, 32, 50, 28, 44, 1, 43, 14, 34,
    9, 5, 26, 11, 10, 58, 38, 54, 61, 60,
]
GATE_WIDTH_DEG = 5.625   # 360 / 64
LINE_WIDTH_DEG = 0.9375  # 5.625 / 6

# --- 9 trung tâm và 36 kênh --------------------------------------------------
CENTERS = [
    "Head", "Ajna", "Throat", "G", "Heart", "Spleen",
    "Sacral", "SolarPlexus", "Root",
]
# (cổng_a, cổng_b, trung_tâm_a, trung_tâm_b); nguồn: bảng kênh chuẩn
# (akarion.de/en/knowledge/channels, đối chiếu thescienceofdifferentiation.com/channels)
CHANNELS = [
    (1, 8, "G", "Throat"), (2, 14, "G", "Sacral"), (3, 60, "Sacral", "Root"),
    (4, 63, "Ajna", "Head"), (5, 15, "Sacral", "G"),
    (6, 59, "SolarPlexus", "Sacral"), (7, 31, "G", "Throat"),
    (9, 52, "Sacral", "Root"), (10, 20, "G", "Throat"),
    (10, 34, "G", "Sacral"), (10, 57, "G", "Spleen"),
    (11, 56, "Ajna", "Throat"), (12, 22, "Throat", "SolarPlexus"),
    (13, 33, "G", "Throat"), (16, 48, "Throat", "Spleen"),
    (17, 62, "Ajna", "Throat"), (18, 58, "Spleen", "Root"),
    (19, 49, "Root", "SolarPlexus"), (20, 34, "Throat", "Sacral"),
    (20, 57, "Throat", "Spleen"), (21, 45, "Heart", "Throat"),
    (23, 43, "Throat", "Ajna"), (24, 61, "Ajna", "Head"),
    (25, 51, "G", "Heart"), (26, 44, "Heart", "Spleen"),
    (27, 50, "Sacral", "Spleen"), (28, 38, "Spleen", "Root"),
    (29, 46, "Sacral", "G"), (30, 41, "SolarPlexus", "Root"),
    (32, 54, "Spleen", "Root"), (34, 57, "Sacral", "Spleen"),
    (35, 36, "Throat", "SolarPlexus"), (37, 40, "SolarPlexus", "Heart"),
    (39, 55, "Root", "SolarPlexus"), (42, 53, "Sacral", "Root"),
    (47, 64, "Ajna", "Head"),
]
MOTORS = {"Heart", "Sacral", "SolarPlexus", "Root"}

# --- Thiên thể ---------------------------------------------------------------
def _body_ids(node: str):
    return {
        "Sun": swe.SUN, "Moon": swe.MOON, "Mercury": swe.MERCURY,
        "Venus": swe.VENUS, "Mars": swe.MARS, "Jupiter": swe.JUPITER,
        "Saturn": swe.SATURN, "Uranus": swe.URANUS, "Neptune": swe.NEPTUNE,
        "Pluto": swe.PLUTO,
        "NorthNode": swe.TRUE_NODE if node == "true" else swe.MEAN_NODE,
    }

BODY_NAMES = ["Sun", "Earth", "NorthNode", "SouthNode", "Moon", "Mercury",
              "Venus", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]


def _lon(jd_ut: float, planet_id: int) -> float:
    res, _ = swe.calc_ut(jd_ut, planet_id, swe.FLG_SWIEPH)
    return res[0] % 360.0


def _wrap180(x: float) -> float:
    return (x + 180.0) % 360.0 - 180.0


def gate_line(lon_deg: float):
    """(cổng, hào) theo Rave Mandala cho kinh độ hoàng đạo."""
    rel = (lon_deg - MANDALA_START_DEG) % 360.0
    gate_idx = int(rel // GATE_WIDTH_DEG) % 64
    within = rel - gate_idx * GATE_WIDTH_DEG
    line = int(within // LINE_WIDTH_DEG) + 1
    if line > 6:  # biên số học
        line = 6
    return GATE_ORDER[gate_idx], line


def _solve_design_jd(jd_birth: float, sun_lon_birth: float, arc_deg: float):
    """Chia đôi tìm JD trước sinh có kinh độ Mặt Trời = sun_lon_birth − arc."""
    target = (sun_lon_birth - arc_deg) % 360.0

    def f(jd):
        return _wrap180(_lon(jd, swe.SUN) - target)

    # Mặt Trời đi ~0,9856°/ngày; 88° ≈ 89,3 ngày. Khung ±20 ngày quanh đó.
    approx_days = arc_deg / 0.9856
    lo = jd_birth - approx_days - 20.0
    hi = jd_birth - approx_days + 20.0
    flo, fhi = f(lo), f(hi)
    if flo == 0.0:
        return lo, 0.0
    if flo * fhi > 0:
        # Mở rộng khung dần (tối đa ~200 ngày) cho tới khi đổi dấu.
        for _ in range(40):
            lo -= 5.0
            hi += 5.0
            flo, fhi = f(lo), f(hi)
            if flo * fhi <= 0:
                break
        else:
            raise ValueError("Không tìm được khung nghiệm Design")
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if abs(fm) < (1.0 / 3600.0):  # < 1 giây cung
            return mid, fm * 3600.0
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    mid = 0.5 * (lo + hi)
    return mid, f(mid) * 3600.0  # giây cung


def _positions_at(jd_ut: float, node: str) -> dict:
    ids = _body_ids(node)
    pos = {}
    for name, pid in ids.items():
        pos[name] = _lon(jd_ut, pid)
    pos["Earth"] = (pos["Sun"] + 180.0) % 360.0
    pos["SouthNode"] = (pos["NorthNode"] + 180.0) % 360.0
    return pos


def _gate_line_map(pos: dict) -> dict:
    out = {}
    for name in BODY_NAMES:
        g, l = gate_line(pos[name])
        out[name] = {"gate": g, "line": l, "lon_deg": pos[name]}
    return out



def profile_angle(profile: str) -> str:
    """Góc Incarnation Cross theo Profile (12 profile chuẩn).

    Right Angle: 1/3, 1/4, 2/4, 2/5, 3/5, 3/6.
    Juxtaposition: chỉ 4/1.
    Left Angle: 4/6, 5/1, 5/2, 6/2, 6/3.
    (Bản v2 xếp nhầm 5/1, 5/2, 6/2 vào Juxtaposition và 3/6 vào Left Angle.)
    """
    if profile in {"1/3", "1/4", "2/4", "2/5", "3/5", "3/6"}:
        return "Right Angle"
    if profile == "4/1":
        return "Juxtaposition"
    return "Left Angle"


def classify_centers(defined_centers, components):
    """(Type, Authority) từ tập trung tâm định nghĩa + thành phần liên thông.

    Hàm thuần tách ra ở J0170 để kiểm mọi nhánh Authority bằng ca tổng hợp
    (ghi rõ là ca tổng hợp kiểm logic, không phải lá số tham chiếu thật).
    Logic giữ nguyên bản v2.
    """
    defined = set(defined_centers)
    throat_comp = set()
    for comp in components:
        if "Throat" in comp:
            throat_comp = set(comp)
    motor_to_throat = bool(throat_comp & MOTORS)
    heart_to_throat = "Heart" in throat_comp
    sacral_defined = "Sacral" in defined
    if not defined:
        typ = "Reflector"
    elif sacral_defined and motor_to_throat:
        typ = "Manifesting Generator"
    elif sacral_defined:
        typ = "Generator"
    elif motor_to_throat:
        typ = "Manifestor"
    else:
        typ = "Projector"
    if "SolarPlexus" in defined:
        authority = "Emotional"
    elif sacral_defined:
        authority = "Sacral"
    elif "Spleen" in defined:
        authority = "Splenic"
    elif "Heart" in defined:
        authority = "Ego (Manifested)" if heart_to_throat else "Ego (Projected)"
    elif "G" in defined:
        authority = "Self-Projected"
    elif defined:
        authority = "Mental/Environmental"
    else:
        authority = "Lunar"
    return typ, authority


def compute_hd_chart(dt_utc, *, node="true", design_arc_deg=88.0) -> dict:
    if dt_utc.tzinfo is None:
        dt_utc = dt_utc.replace(tzinfo=timezone.utc)
    dt_utc = dt_utc.astimezone(timezone.utc)
    jd_birth = swe.julday(dt_utc.year, dt_utc.month, dt_utc.day,
                           dt_utc.hour + dt_utc.minute / 60.0
                           + dt_utc.second / 3600.0 + dt_utc.microsecond / 3.6e9)
    p_pos = _positions_at(jd_birth, node)
    jd_design, err_arcsec = _solve_design_jd(jd_birth, p_pos["Sun"], design_arc_deg)
    d_pos = _positions_at(jd_design, node)

    p_gl = _gate_line_map(p_pos)
    d_gl = _gate_line_map(d_pos)

    activated = set()
    for gl in (p_gl, d_gl):
        for v in gl.values():
            activated.add(v["gate"])

    defined_channels = []
    defined_centers = set()
    adj = {c: set() for c in CENTERS}
    for (ga, gb, ca, cb) in CHANNELS:
        if ga in activated and gb in activated:
            defined_channels.append([ga, gb])
            defined_centers.add(ca)
            defined_centers.add(cb)
            adj[ca].add(cb)
            adj[cb].add(ca)

    # Thành phần liên thông của các trung tâm định nghĩa
    seen = set()
    components = []
    for c in defined_centers:
        if c in seen:
            continue
        stack, comp = [c], []
        while stack:
            x = stack.pop()
            if x in seen:
                continue
            seen.add(x)
            comp.append(x)
            stack.extend(adj[x] - seen)
        components.append(sorted(comp))

    definition = {0: "None", 1: "Single", 2: "Split",
                  3: "Triple Split", 4: "Quadruple Split"}.get(len(components), "Quadruple Split")

    typ, authority = classify_centers(defined_centers, components)
    profile = f"{p_gl['Sun']['line']}/{d_gl['Sun']['line']}"
    angle = profile_angle(profile)

    return {
        "birth_utc": dt_utc.isoformat(),
        "jd_birth": jd_birth,
        "jd_design": jd_design,
        "design_error_arcsec": err_arcsec,
        "design_arc_deg": design_arc_deg,
        "node": node,
        "personality": p_gl,
        "design": d_gl,
        "activated_gates": sorted(activated),
        "defined_channels": defined_channels,
        "defined_centers": sorted(defined_centers),
        "components": components,
        "definition": definition,
        "type": typ,
        "authority": authority,
        "profile": profile,
        "incarnation_cross": {
            "personality_sun": p_gl["Sun"]["gate"],
            "personality_earth": p_gl["Earth"]["gate"],
            "design_sun": d_gl["Sun"]["gate"],
            "design_earth": d_gl["Earth"]["gate"],
            "angle": angle,
            "profile": profile,
        },
    }


def extract_hd_features(chart: dict) -> dict:
    feats = {
        "type": chart["type"],
        "authority": chart["authority"],
        "profile": chart["profile"],
        "definition": chart["definition"],
    }
    defined = set(chart["defined_centers"])
    for c in CENTERS:
        feats[f"center_{c}"] = 1 if c in defined else 0
    dc = {tuple(sorted(ch)) for ch in chart["defined_channels"]}
    for (ga, gb, _ca, _cb) in CHANNELS:
        key = f"channel_{min(ga, gb)}_{max(ga, gb)}"
        feats[key] = 1 if tuple(sorted((ga, gb))) in dc else 0
    for g in range(1, 65):
        feats[f"gate_{g}"] = 1 if g in chart["activated_gates"] else 0
    feats["personality_sun_gate"] = chart["personality"]["Sun"]["gate"]
    feats["personality_sun_line"] = chart["personality"]["Sun"]["line"]
    feats["design_sun_gate"] = chart["design"]["Sun"]["gate"]
    feats["design_sun_line"] = chart["design"]["Sun"]["line"]
    feats["personality_earth_gate"] = chart["personality"]["Earth"]["gate"]
    feats["design_earth_gate"] = chart["design"]["Earth"]["gate"]
    return feats
