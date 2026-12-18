"""Thống kê dùng chung J0170: Wilson, Fisher một phía, hoán vị, BH, AUC, cổng."""
import math
import random


def wilson(k, n, z=1.959964):
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def hypergeom_sf(k, K, n, N):
    """P(X>=k), X~Hypergeometric(N,K,n) — Fisher một phía."""
    def pmf(x):
        return math.comb(K, x) * math.comb(N - K, n - x) / math.comb(N, n)
    return sum(pmf(x) for x in range(k, min(K, n) + 1))


def bh_q(pvals):
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    q = [0.0] * m
    prev = 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        prev = min(prev, pvals[i] * m / rank)
        q[i] = min(1.0, prev)
    return q


def auc(scores, labels):
    """AUC Mann-Whitney, xử lý hòa bằng hạng trung bình."""
    pairs = sorted(zip(scores, labels))
    ranks = {}
    i = 0
    rank_of = [0.0] * len(pairs)
    while i < len(pairs):
        j = i
        while j + 1 < len(pairs) and pairs[j + 1][0] == pairs[i][0]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for t in range(i, j + 1):
            rank_of[t] = avg
        i = j + 1
    npos = sum(labels)
    nneg = len(labels) - npos
    if npos == 0 or nneg == 0:
        return float("nan")
    sum_rank_pos = sum(r for r, (_, lab) in zip(rank_of, pairs) if lab == 1)
    return (sum_rank_pos - npos * (npos + 1) / 2.0) / (npos * nneg)


def metrics(fired, labels):
    """fired, labels: list 0/1 cùng độ dài (chỉ ca có nhãn)."""
    n = len(labels)
    nf = sum(fired)
    hits = sum(1 for f, y in zip(fired, labels) if f and y)
    pos = sum(labels)
    prec = hits / nf if nf else 0.0
    base = pos / n if n else 0.0
    lo, hi = wilson(hits, nf)
    fisher = hypergeom_sf(hits, pos, nf, n) if nf and n else 1.0
    return {"n": n, "n_fired": nf, "hits": hits, "precision": prec,
            "coverage": nf / n if n else 0.0, "base": base, "lift": prec - base,
            "wilson_lo": lo, "wilson_hi": hi, "fisher_p": fisher}


def perm_p(fired, labels, obs_prec, nperm=10000, seed="J0170"):
    nf = sum(fired)
    if nf == 0:
        return 1.0
    rng = random.Random(seed)
    lab = list(labels)
    ge = 0
    for _ in range(nperm):
        rng.shuffle(lab)
        p = sum(y for f, y in zip(fired, lab) if f) / nf
        if p >= obs_prec:
            ge += 1
    return (ge + 1) / (nperm + 1)


def gate_pass(m, q):
    """Cổng thăng hạng J0158 (5 điều kiện số; ablation xét riêng)."""
    return bool(m["precision"] >= 0.70 and m["coverage"] >= 0.15
                and m["n_fired"] >= 15 and m["wilson_lo"] > m["base"]
                and q < 0.05)
