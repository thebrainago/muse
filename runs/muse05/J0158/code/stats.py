"""Thống kê J0158: chấm test khóa một lần + ablation. Chạy sau khi đã khóa luật.

python3 code/stats.py charts_features.csv
Xuất: KET_QUA.csv, KET_QUA.json, TY_LE.md, ABLATION.md (thư mục hiện tại)
"""
import csv
import json
import math
import random
import sys

SEED = "J0158-20261217"
HYPOTHESES = [
    ("HD01", "center_Heart"),
    ("HD02", "channel_21_45"),
    ("HD07", "center_Sacral"),
]


def wilson(k, n, z=1.959964):
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def hypergeom_sf(k, K, n, N):
    """P(X>=k) với X~Hypergeometric(N,K,n)."""
    def pmf(x):
        return math.comb(K, x) * math.comb(N - K, n - x) / math.comb(N, n)
    return sum(pmf(x) for x in range(k, min(K, n) + 1))


def binom_sf(k, n, p):
    if n == 0:
        return 1.0
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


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


def metrics(rows, feat):
    lab = [r for r in rows if r["giau_lon"] in ("0", "1")]
    n = len(lab)
    fired = [r for r in lab if r[feat] == "1"]
    nf = len(fired)
    hits = sum(1 for r in fired if r["giau_lon"] == "1")
    prec = hits / nf if nf else 0.0
    base = sum(1 for r in lab if r["giau_lon"] == "1") / n if n else 0.0
    lo, hi = wilson(hits, nf)
    # Fisher một phía (fired giàu hơn không fired): bảng [[hit, fired-hit],[pos-hit, neg-(fired-hit)]]
    pos = sum(1 for r in lab if r["giau_lon"] == "1")
    fisher = hypergeom_sf(hits, pos, nf, n) if nf and n else 1.0
    binom = binom_sf(hits, nf, base) if nf else 1.0
    return {"n": n, "n_fired": nf, "hits": hits, "precision": prec,
            "coverage": nf / n if n else 0.0, "base": base, "lift": prec - base,
            "wilson_lo": lo, "wilson_hi": hi, "fisher_p": fisher, "binom_p": binom}


def perm_p(rows, feat, obs_prec, nperm=10000, seed=SEED):
    lab = [r for r in rows if r["giau_lon"] in ("0", "1")]
    labels = [int(r["giau_lon"]) for r in lab]
    fired_idx = [i for i, r in enumerate(lab) if r[feat] == "1"]
    if not fired_idx:
        return 1.0
    rng = random.Random(seed)
    ge = 0
    lab2 = labels[:]
    for _ in range(nperm):
        rng.shuffle(lab2)
        p = sum(lab2[i] for i in fired_idx) / len(fired_idx)
        if p >= obs_prec:
            ge += 1
    return (ge + 1) / (nperm + 1)


def main(charts_csv):
    rows = list(csv.DictReader(open(charts_csv, newline="", encoding="utf-8")))
    train = [r for r in rows if r["split"] == "train"]
    test = [r for r in rows if r["split"] == "test"]
    results = []
    for code, feat in HYPOTHESES:
        mt = metrics(train, feat)
        ms = metrics(test, feat)
        ms["perm_p"] = perm_p(test, feat, ms["precision"])
        results.append({"code": code, "feature": feat, "target": "giau_lon=1",
                        "train": mt, "test": ms})
    qs = bh_q([r["test"]["fisher_p"] for r in results])
    for r, q in zip(results, qs):
        r["test"]["q_bh"] = q
        t = r["test"]
        gate = (t["precision"] >= 0.70 and t["coverage"] >= 0.15 and t["n_fired"] >= 15
                and t["wilson_lo"] > t["base"] and q < 0.05)
        r["gate_pass_without_ablation"] = bool(gate)

    # Ablation Design 45/135 (test)
    abl = {}
    for code, feat in HYPOTHESES:
        abl[code] = {}
        for arc in (45, 135):
            m = metrics(test, f"{code}_arc{arc}")
            abl[code][arc] = {"precision": m["precision"], "coverage": m["coverage"], "n_fired": m["n_fired"]}

    # Ablation xáo ngày sinh: hoán vị hàng đặc trưng giữa các ca test có nhãn
    rng = random.Random(SEED + "|shuffle")
    lab_test = [r for r in test if r["giau_lon"] in ("0", "1")]
    shuffle_pct = {}
    for code, feat in HYPOTHESES:
        obs = next(r["test"]["precision"] for r in results if r["code"] == code)
        fired_vals = [r[feat] for r in lab_test]
        labels = [int(r["giau_lon"]) for r in lab_test]
        ge = 0
        N = 1000
        fv = fired_vals[:]
        for _ in range(N):
            rng.shuffle(fv)
            idx = [i for i, v in enumerate(fv) if v == "1"]
            if not idx:
                continue
            p = sum(labels[i] for i in idx) / len(idx)
            if p >= obs:
                ge += 1
        shuffle_pct[code] = {"obs_precision": obs, "pct_ge_obs": ge / N * 100.0, "n_perm": N}

    with open("KET_QUA.json", "w", encoding="utf-8") as f:
        json.dump({"hypotheses": results, "ablation_design": abl, "ablation_shuffle": shuffle_pct}, f, indent=1, ensure_ascii=False)
    with open("KET_QUA.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["code", "feature", "split", "n", "n_fired", "hits", "precision", "coverage", "base", "lift", "wilson_lo", "wilson_hi", "fisher_p", "binom_p", "perm_p", "q_bh"])
        for r in results:
            for split in ("train", "test"):
                m = r[split]
                w.writerow([r["code"], r["feature"], split, m["n"], m["n_fired"], m["hits"],
                            round(m["precision"], 4), round(m["coverage"], 4), round(m["base"], 4), round(m["lift"], 4),
                            round(m["wilson_lo"], 4), round(m["wilson_hi"], 4), round(m["fisher_p"], 4), round(m["binom_p"], 4),
                            round(m.get("perm_p", float("nan")), 4) if split == "test" else "",
                            round(m.get("q_bh", float("nan")), 4) if split == "test" else ""])

    lines = ["# TY_LE — J0158 (test khóa, bài toán giau_lon; partial khung n=213)", "",
             "Cổng thăng hạng gồm cả điều kiện ablation; cột Cổng ở đây chỉ xét 5 điều kiện số (chưa ablation).", "",
             "| Luật | split | n | fired | hits | precision | coverage | nền | lift | Wilson 95% | Fisher p | Nhị thức p | Hoán vị p | q BH | Cổng (số) |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in results:
        for split in ("train", "test"):
            m = r[split]
            lines.append(
                f"| {r['code']} | {split} | {m['n']} | {m['n_fired']} | {m['hits']} | {m['precision']:.3f} | {m['coverage']:.3f} | {m['base']:.3f} | {m['lift']:+.3f} | [{m['wilson_lo']:.3f}, {m['wilson_hi']:.3f}] | {m['fisher_p']:.4f} | {m['binom_p']:.4f} | "
                + (f"{m['perm_p']:.4f}" if split == "test" else "—")
                + (f" | {m['q_bh']:.4f}" if split == "test" else " | —")
                + (" | ĐẠT(5 điều kiện số)" if (split == "test" and r["gate_pass_without_ablation"]) else " | KHÔNG" if split == "test" else " | —")
                + " |")
    lines += ["", "Kết luận: xem SUMMARY.md. Chi tiết ablation: ABLATION.md."]
    open("TY_LE.md", "w", encoding="utf-8").write("\n".join(lines) + "\n")

    alines = ["# ABLATION — J0158", "",
              "## Design 88° thật vs lệch đối chứng (45°/135°) trên test có nhãn giau_lon",
              "", "| Luật | precision 88° | coverage 88° | precision 45° | coverage 45° | precision 135° | coverage 135° |",
              "|---|---|---|---|---|---|---|"]
    for r in results:
        code = r["code"]
        t = r["test"]
        alines.append(f"| {code} | {t['precision']:.3f} | {t['coverage']:.3f} | {abl[code][45]['precision']:.3f} | {abl[code][45]['coverage']:.3f} | {abl[code][135]['precision']:.3f} | {abl[code][135]['coverage']:.3f} |")
    alines += ["", "## Xáo ngày sinh (hoán vị thời điểm sinh giữa các ca test có nhãn, 1.000 lần, giữ nhãn)",
               "Phương pháp: lá số chỉ phụ thuộc `utc_datetime` nên hoán vị thời điểm sinh tương đương hoán vị hàng đặc trưng đã tính giữa các ca; precision từng lần xáo tính lại trên tập fired đã xáo. Báo % lần xáo có precision ≥ precision thật.",
               "", "| Luật | precision thật | % lần xáo ≥ thật |", "|---|---|---|"]
    for code, _feat in HYPOTHESES:
        s = shuffle_pct[code]
        alines.append(f"| {code} | {s['obs_precision']:.3f} | {s['pct_ge_obs']:.1f}% |")
    alines += ["", "Cả 3 giả thuyết đều dùng trung tâm/kênh (có thể kích hoạt từ Design) nên ablation Design áp dụng cho cả ba."]
    open("ABLATION.md", "w", encoding="utf-8").write("\n".join(alines) + "\n")
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
