# -*- coding: utf-8 -*-
"""J0156 — chấm test khóa (đọc DU_DOAN_TEST.csv, không tính lại dự đoán test),
tính KET_QUA.csv/json + TY_LE.md + ABLATION.md.

- Fisher một phía: đuôi siêu bội chính xác trên bảng 2x2 theo hướng đăng ký.
- Kiểm thêm: nhị thức chính xác một phía so với nền.
- Hoán vị nhãn trong test: 10.000 lần, seed = int(sha256("J0156-20261217")[:8],16).
- BH q trên 8 phép kiểm Fisher.
- Ablation: (a) giờ đồng hồ (hour_mode="clock") trên test; (b) xáo ngày giờ sinh
  giữa các ca test có nhãn (giữ giới tính + nhãn + tọa độ nơi sinh của ca gốc),
  1.000 lần, tính lại lá số + precision từng luật; báo phân vị precision thật.
  "Vượt rõ đối chứng" (cổng): precision thật > phân vị 95 của phân phối xáo.
"""
import csv, hashlib, json, math, pathlib, random, sys
from datetime import datetime
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import laws
from charts import chart_of

OUT = pathlib.Path(__file__).resolve().parent.parent
SEED_INT = int(hashlib.sha256(b"J0156-20261217").hexdigest()[:8], 16)


def wilson(k, n, z=1.959964):
    if n == 0:
        return (0.0, 0.0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def fisher_one_sided(a, b, c, d):
    """Bảng [[a,b],[c,d]]; p(X>=a) siêu bội với biên cố định, hướng OR>1."""
    n = a + b + c + d; r1 = a + b; c1 = a + c
    if n == 0 or r1 == 0 or c1 == 0:
        return 1.0
    def prob(x):
        return math.comb(c1, x) * math.comb(n - c1, r1 - x) / math.comb(n, r1)
    lo = max(0, r1 - (n - c1)); hi = min(r1, c1)
    return min(1.0, sum(prob(x) for x in range(max(a, lo), hi + 1)))


def binom_one_sided(k, n, p0):
    if n == 0:
        return 1.0
    return min(1.0, sum(math.comb(n, i) * p0 ** i * (1 - p0) ** (n - i) for i in range(k, n + 1)))


def bh(pvals):
    m = len(pvals); order = sorted(range(m), key=lambda i: pvals[i]); q = [0.0] * m
    prev = 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        prev = min(prev, pvals[i] * m / rank)
        q[i] = min(1.0, prev)
    return q


def stats_for(fired_map, rows_by_id, split, prob, pred_label):
    lab = [(i, int(r[prob])) for i, r in rows_by_id.items()
           if r["split"] == split and r[prob] in ("0", "1") and i in fired_map]
    n = len(lab)
    fired = [(i, y) for i, y in lab if fired_map[i]]
    nf = len(fired)
    hits = sum(1 for _, y in fired if y == pred_label)
    prec = hits / nf if nf else 0.0
    base = (sum(1 for _, y in lab if y == pred_label) / n) if n else 0.0
    a, b = hits, nf - hits
    c = sum(1 for i, y in lab if not fired_map[i] and y == pred_label)
    d = n - nf - c
    lo, hi = wilson(hits, nf)
    return {"n": n, "n_fired": nf, "hits": hits, "precision": prec,
            "coverage": nf / n if n else 0.0, "base": base, "lift": prec - base,
            "wilson_lo": lo, "wilson_hi": hi,
            "fisher_p": fisher_one_sided(a, b, c, d),
            "binom_p": binom_one_sided(hits, nf, base)}


def perm_p(fired_map, rows_by_id, split, prob, pred_label, obs_prec, rng, nperm=10000):
    lab = [(i, int(rows_by_id[i][prob])) for i in fired_map
           if rows_by_id[i]["split"] == split and rows_by_id[i][prob] in ("0", "1")]
    fired_idx = [j for j, (i, _) in enumerate(lab) if fired_map[i]]
    if not fired_idx:
        return 1.0
    labels = [y for _, y in lab]; ge = 0
    for _ in range(nperm):
        rng.shuffle(labels)
        prec = sum(1 for j in fired_idx if labels[j] == pred_label) / len(fired_idx)
        if prec >= obs_prec:
            ge += 1
    return (1 + ge) / (1 + nperm)


def precision_of(fired_map, rows_by_id, split, prob, pred_label):
    lab = [(i, int(r[prob])) for i, r in rows_by_id.items()
           if r["split"] == split and r[prob] in ("0", "1") and i in fired_map]
    fired = [y for i, y in lab if fired_map[i]]
    if not fired:
        return None
    return sum(1 for y in fired if y == pred_label) / len(fired)


def main():
    rows = list(csv.DictReader(open(OUT / "dataset_n400.csv", encoding="utf-8")))
    by_id = {r["id"]: r for r in rows}
    preds = {r["id"]: {k: int(v) for k, v in r.items() if k != "id"}
             for r in csv.DictReader(open(OUT / "DU_DOAN_TEST.csv", encoding="utf-8"))}
    usable = {r["id"]: r for r in rows if r["co_du_chan_thai_duong"] == "1" and r["ten_mui_gio"]}
    rng = random.Random(SEED_INT)

    # --- ablation (a): giờ đồng hồ trên test ---
    clock_fired = {}
    for i, r in usable.items():
        if r["split"] == "test":
            ch = chart_of(r, hour_mode="clock")
            clock_fired[i] = {code: (1 if fn(ch) else 0) for code, (fn, _, _) in laws.LAWS.items()}
    clock_stats = {}
    for code, (_fn, prob, pred_label) in laws.LAWS.items():
        fm = {i: bool(clock_fired[i][code]) for i in clock_fired}
        clock_stats[code] = stats_for(fm, by_id, "test", prob, pred_label)

    # --- ablation (b): xáo ngày giờ sinh 1.000 lần trên test có nhãn ---
    test_lab_ids = [i for i, r in usable.items() if r["split"] == "test"
                    and any(r[p] in ("0", "1") for p in ("giau_lon", "hon_nhan", "tho"))]
    dts = {i: datetime.strptime(usable[i]["ngay_sinh"] + " " + usable[i]["gio_sinh_dong_ho"], "%Y-%m-%d %H:%M")
           for i in test_lab_ids}
    shuffle_prec = {code: [] for code in laws.LAWS}
    for _ in range(1000):
        perm_ids = test_lab_ids[:]; rng.shuffle(perm_ids)
        fm_all = {code: {} for code in laws.LAWS}
        for dst, src in zip(test_lab_ids, perm_ids):
            ch = chart_of(usable[dst], dt_override=dts[src])
            for code, (fn, _, _) in laws.LAWS.items():
                fm_all[code][dst] = bool(fn(ch))
        for code, (_fn, prob, pred_label) in laws.LAWS.items():
            shuffle_prec[code].append(precision_of(fm_all[code], by_id, "test", prob, pred_label))

    # --- train tương ứng (tính lại lá số train, chỉ để mô tả) ---
    train_fired = {}
    for i, r in usable.items():
        if r["split"] == "train":
            ch = chart_of(r)
            train_fired[i] = {code: (1 if fn(ch) else 0) for code, (fn, _, _) in laws.LAWS.items()}

    results, fisher_ps = [], []
    for code, (_fn, prob, pred_label) in laws.LAWS.items():
        fm_test = {i: bool(preds[i][code]) for i in preds}
        st = stats_for(fm_test, by_id, "test", prob, pred_label)
        st["perm_p"] = perm_p(fm_test, by_id, "test", prob, pred_label, st["precision"], rng)
        fm_train = {i: bool(train_fired[i][code]) for i in train_fired}
        tr = stats_for(fm_train, by_id, "train", prob, pred_label)
        dist = sorted(p for p in shuffle_prec[code] if p is not None)
        pct = (sum(1 for p in dist if p >= st["precision"]) / len(dist)) if dist else None
        p95 = dist[min(len(dist) - 1, int(0.95 * len(dist)))] if dist else None
        beats_shuffle = (p95 is not None and st["precision"] > p95)
        gate = (st["precision"] >= 0.70 and st["coverage"] >= 0.15 and st["n_fired"] >= 15
                and st["wilson_lo"] > st["base"] and beats_shuffle)  # q kiểm sau BH
        results.append({**st, "ma_luat": code, "bai_toan": prob, "huong": pred_label,
                        "train_precision": tr["precision"], "train_coverage": tr["coverage"],
                        "train_n_fired": tr["n_fired"], "train_n": tr["n"],
                        "clock_precision": clock_stats[code]["precision"],
                        "clock_coverage": clock_stats[code]["coverage"],
                        "clock_n_fired": clock_stats[code]["n_fired"],
                        "shuffle_pct_ge": pct, "shuffle_p95": p95,
                        "beats_shuffle": beats_shuffle, "_gate_pre_q": gate})
        fisher_ps.append(st["fisher_p"])
    qs = bh(fisher_ps)
    for res, q in zip(results, qs):
        res["q_bh"] = q
        res["gate_dat"] = bool(res["_gate_pre_q"] and q < 0.05)
        del res["_gate_pre_q"]

    cols = ["ma_luat", "bai_toan", "huong", "n", "n_fired", "hits", "precision", "coverage",
            "base", "lift", "wilson_lo", "wilson_hi", "fisher_p", "binom_p", "perm_p", "q_bh",
            "train_n", "train_n_fired", "train_precision", "train_coverage",
            "clock_precision", "clock_coverage", "shuffle_pct_ge", "shuffle_p95", "gate_dat"]
    with open(OUT / "KET_QUA.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
        for r in results:
            w.writerow({c: r[c] for c in cols})
    (OUT / "KET_QUA.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")

    lines = ["# J0156 — Tỷ lệ từng luật trên test khóa (một lần chấm)", "",
             f"Seed hoán vị: {SEED_INT} (= int(sha256('J0156-20261217')[:8],16)). Hoán vị nhãn 10.000 lần.",
             "Precision tính theo hướng đã đăng ký. Cổng: precision≥70%, coverage≥15%, n_fired≥15, Wilson_lo>nền, q_BH<0,05, vượt phân vị 95 đối chứng xáo ngày sinh.", "",
             "| Luật | Bài | n | fired | precision | coverage | nền | lift | Wilson 95% | Fisher p | binom p | perm p | q BH | ĐẠT cổng? |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in results:
        lines.append(f"| {r['ma_luat']} | {r['bai_toan']}→{r['huong']} | {r['n']} | {r['n_fired']} | {r['precision']:.3f} | {r['coverage']:.3f} | {r['base']:.3f} | {r['lift']:+.3f} | [{r['wilson_lo']:.3f}, {r['wilson_hi']:.3f}] | {r['fisher_p']:.4f} | {r['binom_p']:.4f} | {r['perm_p']:.4f} | {r['q_bh']:.4f} | {'ĐẠT' if r['gate_dat'] else 'KHÔNG'} |")
    lines += ["", "## Số tương ứng trên train (mô tả, để thấy độ co lại)", "",
              "| Luật | train n | train fired | train precision | train coverage | giờ đồng hồ precision (test) | giờ đồng hồ coverage | % xáo ≥ precision thật | phân vị 95 xáo |",
              "|---|---|---|---|---|---|---|---|---|"]
    for r in results:
        lines.append(f"| {r['ma_luat']} | {r['train_n']} | {r['train_n_fired']} | {r['train_precision']:.3f} | {r['train_coverage']:.3f} | {r['clock_precision']:.3f} | {r['clock_coverage']:.3f} | {r['shuffle_pct_ge'] if r['shuffle_pct_ge'] is None else round(r['shuffle_pct_ge'],3)} | {r['shuffle_p95'] if r['shuffle_p95'] is None else round(r['shuffle_p95'],3)} |")
    lines.append("")
    (OUT / "TY_LE.md").write_text("\n".join(lines), encoding="utf-8")

    feats = list(csv.DictReader(open(OUT / "charts_features.csv", encoding="utf-8")))
    ndoi = sum(int(f["doi_cung_menh_clock_vs_tst"]) for f in feats)
    abl = ["# J0156 — Ablation", "",
           f"## (a) Chân Thái Dương Thời vs giờ đồng hồ",
           f"- {ndoi}/{len(feats)} ca có lá số đổi cung Mệnh khi chuyển từ Chân Thái Dương Thời sang giờ đồng hồ.",
           "- Precision/coverage từng luật trên test ở hai cách tính giờ nằm trong TY_LE.md (cột giờ đồng hồ) và KET_QUA.csv (`clock_precision`, `clock_coverage`).",
           "",
           "## (b) Lá số thật vs xáo ngày giờ sinh (1.000 lần)",
           "- Hoán vị (ngày sinh + giờ sinh) giữa các ca test có ít nhất một nhãn (giữ giới tính, tọa độ nơi sinh và nhãn của ca đích); tính lại lá số và precision từng luật.",
           "- Phân vị của precision thật trong phân phối đối chứng: cột `shuffle_pct_ge` trong KET_QUA.csv (tỷ lệ lần xáo có precision ≥ precision thật; càng nhỏ càng tốt).",
           "- Phân vị 95 của precision xáo: `shuffle_p95`. Cổng dùng: precision thật > shuffle_p95.",
           ""]
    (OUT / "ABLATION.md").write_text("\n".join(abl), encoding="utf-8")
    for r in results:
        print(r["ma_luat"], r["bai_toan"], "n=", r["n"], "fired=", r["n_fired"],
              "prec=", round(r["precision"], 3), "cov=", round(r["coverage"], 3),
              "base=", round(r["base"], 3), "fisher=", round(r["fisher_p"], 4),
              "perm=", round(r["perm_p"], 4), "q=", round(r["q_bh"], 4), "gate=", r["gate_dat"])


if __name__ == "__main__":
    main()
