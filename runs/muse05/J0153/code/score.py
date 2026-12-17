# J0153 — Chấm test MỘT lần sau khóa + ablation. Chạy SAU commit khóa a3bec25.
#   python3 runs/muse05/J0153/code/score.py  ->  results.json (+ bảng in ra)
import csv, hashlib, json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "shared"))
import manhphai_v2 as mp
from rules import RULES, analyze_tru, rule_fired, parse_tru

BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REPO = os.path.abspath(os.path.join(BASE, "..", "..", ".."))
MASTER = os.path.join(REPO, "shared", "datasets", "adb_master_400.csv")
SEED = int(hashlib.sha256(b"J0153-20261217").hexdigest()[:8], 16)
NPERM = 10000
Z = 1.959963984540054


def wilson(k, n):
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def bh_q(pvals):
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    q = [1.0] * m
    running = 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        running = min(running, pvals[i] * m / rank)
        q[i] = min(1.0, running)
    return q


def score_split(rows, tru_col, fired_fn):
    """rows: dicts có sẵn nhãn. fired_fn(row)->dict luật bool hoặc None nếu thiếu trụ."""
    out = {}
    for code, (task, direction) in RULES.items():
        lab = [(r, fired_fn(r)) for r in rows if r[task].strip() != "" and fired_fn(r) is not None]
        n_test = len(lab)
        fired = [(r, f) for r, f in lab if f[code]]
        n_fired = len(fired)
        k = sum(1 for r, _ in fired if int(r[task]) == direction)
        prec = k / n_fired if n_fired else None
        base = (sum(1 for r, _ in lab if int(r[task]) == direction) / n_test) if n_test else None
        lo, hi = wilson(k, n_fired)
        # hoán vị: xáo nhãn trong tập có nhãn, giữ nguyên tập bắn
        p = 1.0
        if n_fired and n_test:
            rng = random.Random(SEED + int(hashlib.sha256(code.encode()).hexdigest()[:6], 16))
            labels = [int(r[task]) for r, _ in lab]
            fired_idx = [i for i, (_, f) in enumerate(lab) if f[code]]
            ge = 0
            for _ in range(NPERM):
                rng.shuffle(labels)
                pk = sum(1 for i in fired_idx if labels[i] == direction)
                if pk >= k:
                    ge += 1
            p = (ge + 1) / (NPERM + 1)
        out[code] = {
            "task": task, "direction": direction, "n": n_test, "n_fired": n_fired,
            "k_correct": k, "precision": prec,
            "coverage": (n_fired / n_test if n_test else None),
            "base": base, "wilson_lo": lo, "wilson_hi": hi, "p_perm": p,
        }
    return out


def fired_ctdt(r):
    tru = r["tru_chan_thai_duong"].strip()
    if not tru:
        return None
    a, f = analyze_tru(tru)
    return rule_fired(a, f)


def fired_clock(r):
    tru = r["tru_gio_dong_ho"].strip()
    if not tru:
        return None
    a, f = analyze_tru(tru)
    return rule_fired(a, f)


# ---- ablation v1 thô: cùng quan hệ nhưng bỏ Chủ/Tân và phân loại Tác Công ----
def _kho_mo_tho(stems, branches):
    day = stems[2]
    res = {}
    for i, b in enumerate(branches):
        if b not in mp.KHO:
            continue
        lt = mp.luc_than(mp.KHO_CHINH[b], day)
        opened = any(branches[j] == mp.KHO_XUNG[b] for j in range(4) if j != i)
        res.setdefault(lt, []).append(opened)
    return res


def fired_v1_tho(r):
    tru = r["tru_chan_thai_duong"].strip()
    if not tru:
        return None
    stems, branches = parse_tru(tru)
    day = stems[2]
    day_el = mp.STEM_EL[day]
    thuc_el = mp.SHENG[day_el]
    tai_el = mp.SHENG[thuc_el]
    quan_el = next(e for e in range(5) if mp.KE[e] == day_el)
    # mọi cặp khắc can-can / can-chi (thô, bất kể Chủ/Tân)
    ke_pairs = []
    for i in range(4):
        for j in range(4):
            if i != j and mp.KE[mp.STEM_EL[stems[i]]] == mp.BR_EL[branches[j]]:
                ke_pairs.append((i, j, mp.BR_EL[branches[j]]))
    for i in range(4):
        for j in range(i + 1, 4):
            if mp.KE[mp.STEM_EL[stems[i]]] == mp.STEM_EL[stems[j]]:
                ke_pairs.append((i, j, mp.STEM_EL[stems[j]]))
            if mp.KE[mp.STEM_EL[stems[j]]] == mp.STEM_EL[stems[i]]:
                ke_pairs.append((j, i, mp.STEM_EL[stems[i]]))
    kho = _kho_mo_tho(stems, branches)
    loc = mp.LOC[day]
    hop_any = any(tuple(sorted((stems[i], stems[j]))) in mp.STEM_HE
                  for i in range(4) for j in range(i + 1, 4)) or \
              any(tuple(sorted((branches[i], branches[j]))) in mp.BR_LIUHE
                  for i in range(4) for j in range(i + 1, 4))
    xung_any = any(tuple(sorted((branches[i], branches[j]))) in mp.BR_XUNG
                   for i in range(4) for j in range(i + 1, 4))
    els = [mp.STEM_EL[s] for s in stems] + [mp.BR_EL[b] for b in branches]
    out = {}
    out["MP01"] = any(kho.get(lt, []) and any(kho[lt]) for lt in ("chinh_tai", "thien_tai"))
    out["MP02"] = any(el == quan_el for _, _, el in ke_pairs)
    out["MP03"] = (any(mp.luc_than(stems[i], day) == "cuop_tai" for i in range(4) if i != 2)
                   and len(ke_pairs) == 0)
    out["MP04"] = loc in branches and all(
        tuple(sorted((loc, branches[q]))) not in mp.BR_XUNG
        for q in range(4) if branches[q] != loc)
    out["MP05"] = any(kho.get(lt, []) and any(kho[lt]) for lt in ("chinh_an", "thien_an"))
    out["MP06"] = any(i in (0, 1) and j in (2, 3) for i, j, _ in ke_pairs)
    out["MP07"] = len(ke_pairs) >= 2
    out["MP08"] = hop_any
    out["MP09"] = xung_any
    out["MP10"] = thuc_el in els and tai_el in els and quan_el in els
    return out


def main():
    rows = list(csv.DictReader(open(MASTER, encoding="utf-8")))
    train = [r for r in rows if r["split"] == "train"]
    test = [r for r in rows if r["split"] == "test"]

    test_ctdt = score_split(test, "tru_chan_thai_duong", fired_ctdt)
    train_ctdt = score_split(train, "tru_chan_thai_duong", fired_ctdt)
    qs = bh_q([test_ctdt[c]["p_perm"] for c in RULES])
    for (code, _), q in zip(RULES.items(), qs):
        test_ctdt[code]["q_bh"] = q
        s = test_ctdt[code]
        s["dat"] = bool(s["precision"] is not None and s["precision"] >= 0.70 and s["n_fired"] >= 15
                        and s["wilson_lo"] > (s["base"] or 0) and q < 0.05)

    # ablation giờ đồng hồ: đếm ca đổi trụ + chấm lại (không hoán vị để gọn; p lấy từ CTDT)
    both = [r for r in rows if r["tru_chan_thai_duong"].strip() and r["tru_gio_dong_ho"].strip()]
    diff = {"nam": 0, "nguyet": 0, "ngay": 0, "gio": 0, "n_both": len(both)}
    for r in both:
        pc = r["tru_chan_thai_duong"].split()
        pk = r["tru_gio_dong_ho"].split()
        for key, idx in (("nam", 0), ("nguyet", 1), ("ngay", 2), ("gio", 3)):
            if pc[idx] != pk[idx]:
                diff[key] += 1
    test_clock = score_split(test, "tru_gio_dong_ho", fired_clock)
    test_v1 = score_split(test, "tru_chan_thai_duong", fired_v1_tho)

    def slim(d):
        return {c: {k: d[c][k] for k in ("task", "direction", "n", "n_fired", "precision", "coverage", "base")}
                for c in d}

    res = {
        "seed": SEED, "nperm": NPERM,
        "n_total": len(rows), "n_train": len(train), "n_test": len(test),
        "n_test_ctdt": sum(1 for r in test if r["tru_chan_thai_duong"].strip()),
        "n_train_ctdt": sum(1 for r in train if r["tru_chan_thai_duong"].strip()),
        "label_counts": {t: {"train_1": sum(1 for r in train if r[t] == "1"),
                             "train_0": sum(1 for r in train if r[t] == "0"),
                             "test_1": sum(1 for r in test if r[t] == "1"),
                             "test_0": sum(1 for r in test if r[t] == "0")} for t in
                         ("giau_lon", "hon_nhan", "tho", "tai_tieng")},
        "test_ctdt": test_ctdt, "train_ctdt": slim(train_ctdt),
        "ablation_clock_diff": diff,
        "test_clock": slim(test_clock), "test_v1tho": slim(test_v1),
    }
    with open(os.path.join(BASE, "results.json"), "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=1)
    print(f"seed={SEED} n_test={len(test)} n_test_ctdt={res['n_test_ctdt']}")
    for c in RULES:
        s = test_ctdt[c]
        t = train_ctdt[c]
        print(f"{c} {s['task']:10s} dir={s['direction']} test n={s['n']} fired={s['n_fired']} "
              f"prec={s['precision']} cov={s['coverage']} base={s['base']} "
              f"wilson=[{s['wilson_lo']:.3f},{s['wilson_hi']:.3f}] p={s['p_perm']:.4f} q={s['q_bh']:.4f} dat={s['dat']} "
              f"| train n={t['n']} fired={t['n_fired']} prec={t['precision']}")
    print("clock diff:", diff)


if __name__ == "__main__":
    main()
