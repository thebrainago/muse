"""Thống kê kiểm định: precision/coverage/nền/lift, bootstrap CI, Wilson 95%,
Fisher exact một phía, p hoán vị, FDR Benjamini–Hochberg, hiệu ứng chuẩn hóa,
cổng đánh giá định sẵn. Chỉ dùng thư viện chuẩn (math, random).
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass

# Cổng đánh giá định sẵn (pre-registered gate)
GATE = {
    "precision_min": 0.70,
    "coverage_min": 0.15,
    "n_fired_min": 15,
    "q_bh_max": 0.05,
    # thêm: cận dưới bootstrap CI của precision > nền
}


@dataclass
class LawStats:
    n: int
    n_fired: int
    tp: int                 # bắn và nhãn = 1
    precision: float
    coverage: float
    base_rate: float
    lift: float
    bootstrap_ci_low: float
    bootstrap_ci_high: float
    wilson_low: float
    wilson_high: float
    fisher_p: float
    permutation_p: float
    odds_ratio: float
    or_ci_low: float
    or_ci_high: float
    cohens_h: float
    lift_per_se: float      # (precision - nền) / SE(precision), hiệu ứng chuẩn hóa
    q_bh: float = float("nan")
    gate_pass: bool = False
    gate_detail: str = ""


def wilson_interval(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def fisher_exact_greater(a: int, b: int, c: int, d: int) -> float:
    """Fisher exact một phía 'greater' cho bảng [[a,b],[c,d]]
    (a = bắn&1, b = bắn&0, c = không bắn&1, d = không bắn&0).
    Tính đuôi siêu hình học bằng math.comb (chính xác, không xấp xỉ)."""
    n = a + b + c + d
    row1 = a + b          # số bắn
    col1 = a + c          # số nhãn 1
    if row1 == 0 or col1 == 0 or n == 0:
        return 1.0
    denom = math.comb(n, row1)
    p = 0.0
    for x in range(a, min(row1, col1) + 1):
        if row1 - x <= n - col1:
            p += math.comb(col1, x) * math.comb(n - col1, row1 - x) / denom
    return min(1.0, p)


def bootstrap_precision_ci(fired: list[int], y: list[int],
                           n_boot: int = 2000, seed: int = 0,
                           alpha: float = 0.05) -> tuple[float, float]:
    """Bootstrap theo hàng (cặp bắn/nhãn), percentile CI cho precision.
    Tái lập được theo seed cố định."""
    n = len(y)
    if n == 0 or sum(fired) == 0:
        return (0.0, 1.0)
    rng = random.Random(seed)
    pairs = list(zip(fired, y))
    vals: list[float] = []
    for _ in range(n_boot):
        tp = nf = 0
        for _ in range(n):
            fr, yy = pairs[rng.randrange(n)]
            if fr:
                nf += 1
                tp += yy
        if nf:
            vals.append(tp / nf)
    vals.sort()
    lo = vals[int((alpha / 2) * len(vals))]
    hi = vals[min(len(vals) - 1, int((1 - alpha / 2) * len(vals)))]
    return (lo, hi)


def permutation_p(fired: list[int], y: list[int],
                  n_perm: int = 10000, seed: int = 0) -> float:
    """p hoán vị một phía: hoán vị nhãn, thống kê = precision khi bắn.
    Cộng 1 vào tử/mẫu (Phipson & Smyth) để p không bằng 0."""
    nf = sum(fired)
    if nf == 0:
        return 1.0
    obs = sum(yy for fr, yy in zip(fired, y) if fr) / nf
    rng = random.Random(seed)
    y_perm = list(y)
    fired_idx = [i for i, fr in enumerate(fired) if fr]
    count = 0
    for _ in range(n_perm):
        rng.shuffle(y_perm)
        stat = sum(y_perm[i] for i in fired_idx) / nf
        if stat >= obs:
            count += 1
    return (count + 1) / (n_perm + 1)


def odds_ratio_ci(a: int, b: int, c: int, d: int,
                  z: float = 1.959963984540054) -> tuple[float, float, float]:
    """Odds ratio + CI 95% (Woolf); hiệu chỉnh Haldane–Anscombe +0,5 khi có ô 0."""
    aa, bb, cc, dd = float(a), float(b), float(c), float(d)
    if 0 in (a, b, c, d):
        aa, bb, cc, dd = aa + 0.5, bb + 0.5, cc + 0.5, dd + 0.5
    or_ = (aa * dd) / (bb * cc)
    se = math.sqrt(1 / aa + 1 / bb + 1 / cc + 1 / dd)
    lo = math.exp(math.log(or_) - z * se)
    hi = math.exp(math.log(or_) + z * se)
    return or_, lo, hi


def cohens_h(p1: float, p2: float) -> float:
    return 2 * math.asin(math.sqrt(max(0.0, min(1.0, p1)))) - \
        2 * math.asin(math.sqrt(max(0.0, min(1.0, p2))))


def benjamini_hochberg(pvals: list[float]) -> list[float]:
    """q-value BH (FDR) theo đúng thứ tự đầu vào."""
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    q = [0.0] * m
    prev = 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        prev = min(prev, pvals[i] * m / rank)
        q[i] = min(1.0, prev)
    return q


def evaluate_law(fired: list[int], y: list[int], seed: int = 0,
                 n_boot: int = 2000, n_perm: int = 10000) -> LawStats:
    n = len(y)
    n_fired = sum(fired)
    tp = sum(yy for fr, yy in zip(fired, y) if fr)
    fp = n_fired - tp
    fn = sum(y) - tp
    tn = n - n_fired - fn
    precision = tp / n_fired if n_fired else 0.0
    coverage = n_fired / n if n else 0.0
    base = sum(y) / n if n else 0.0
    lift = precision / base if base > 0 else float("nan")
    b_lo, b_hi = bootstrap_precision_ci(fired, y, n_boot=n_boot, seed=seed)
    w_lo, w_hi = wilson_interval(tp, n_fired)
    fisher = fisher_exact_greater(tp, fp, fn, tn)
    perm = permutation_p(fired, y, n_perm=n_perm, seed=seed + 1)
    or_, or_lo, or_hi = odds_ratio_ci(tp, fp, fn, tn)
    se = math.sqrt(precision * (1 - precision) / n_fired) if n_fired else float("nan")
    lift_per_se = (precision - base) / se if se and se > 0 else 0.0
    return LawStats(
        n=n, n_fired=n_fired, tp=tp, precision=precision, coverage=coverage,
        base_rate=base, lift=lift, bootstrap_ci_low=b_lo, bootstrap_ci_high=b_hi,
        wilson_low=w_lo, wilson_high=w_hi, fisher_p=fisher, permutation_p=perm,
        odds_ratio=or_, or_ci_low=or_lo, or_ci_high=or_hi,
        cohens_h=cohens_h(precision, base), lift_per_se=lift_per_se)


def apply_gate(s: LawStats) -> LawStats:
    checks = {
        "precision>=0.70": s.precision >= GATE["precision_min"],
        "coverage>=0.15": s.coverage >= GATE["coverage_min"],
        "n_fired>=15": s.n_fired >= GATE["n_fired_min"],
        "bootstrap_CI_low>base": s.bootstrap_ci_low > s.base_rate,
        "q_BH<0.05": s.q_bh < GATE["q_bh_max"],
    }
    s.gate_pass = all(checks.values())
    s.gate_detail = "; ".join(f"{k}={'đạt' if v else 'trượt'}"
                              for k, v in checks.items())
    return s
