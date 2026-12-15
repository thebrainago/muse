#!/usr/bin/env python3
"""J0132 statistics: U2 hit rate vs cross-base, permutation 1000x seed 20261219,
sensitivities (window shift +-2y, exclude borderline events, per-group, variants),
U1/U4 reference, pooled with J0117 U2 (secondary).

Inputs: sample_final.json, predictions.json (consensus + groups + variants),
facts.json {ma: {tuoi_mat, bien_co: [{tuoi, loai, bien_gioi}], tuoi_dinh, tuoi_dinh_alt}}.
J0117 pooled inputs: j0117_u2.json {windows: {ma: [a,b]}, events: {ma: [ages]}, events_nb: {ma: [ages]}}.
"""
import json, random, statistics, sys

SEED = 20261219
NPERM = 1000

sample = json.load(open("sample_final.json", encoding="utf-8"))
preds = json.load(open("predictions.json", encoding="utf-8"))
facts = json.load(open("facts.json", encoding="utf-8"))
MAS = [p["ma_ca"] for p in sample]


def hit_u2(window, events):
    a, b = window
    return any(a <= e <= b for e in events)


def events_of(ma, exclude_borderline=False):
    evs = facts[ma]["bien_co"]
    return [e["tuoi"] for e in evs if not (exclude_borderline and e.get("bien_gioi"))]


def rate(windows, evmap):
    return sum(1 for ma in windows if hit_u2(windows[ma], evmap[ma])) / len(windows)


def cross_base(windows, evmap):
    mas = list(windows)
    hits = tot = 0
    for i in mas:
        for j in mas:
            if i == j:
                continue
            tot += 1
            hits += 1 if hit_u2(windows[i], evmap[j]) else 0
    return hits / tot


def perm_p(windows, evmap, obs, seed=SEED):
    mas = list(windows)
    wins = [windows[m] for m in mas]
    rng = random.Random(seed)
    rates = []
    for _ in range(NPERM):
        sh = wins[:]
        rng.shuffle(sh)
        r = sum(1 for k, m in enumerate(mas) if hit_u2(sh[k], evmap[m])) / len(mas)
        rates.append(r)
    p = (sum(1 for r in rates if r >= obs) + 1) / (NPERM + 1)
    s = sorted(rates)
    return p, statistics.mean(rates), s[int(0.95 * len(s)) - 1]


def analyse(windows, evmap, label):
    obs = rate(windows, evmap)
    cb = cross_base(windows, evmap)
    p, mean, p95 = perm_p(windows, evmap, obs)
    p2, _, p95b = perm_p(windows, evmap, obs)
    assert p95 == p95b, f"p95 rerun mismatch {label}"
    n_hit = round(obs * len(windows))
    print(f"{label}: {n_hit}/{len(windows)} = {obs:.4f} | cross-base {cb:.4f} | perm mean {mean:.4f} p95 {p95:.4f} p={p:.4f}")
    return {"n_hit": n_hit, "n": len(windows), "rate": obs, "cross_base": cb, "p": p, "perm_mean": mean, "p95": p95}


results = {}
cons = {ma: preds[ma]["U2"]["cua_so"] for ma in MAS}
ev = {ma: events_of(ma) for ma in MAS}
ev_nb = {ma: events_of(ma, exclude_borderline=True) for ma in MAS}
results["U2_main"] = analyse(cons, ev, "U2 consensus (PRIMARY)")
results["U2_no_borderline"] = analyse(cons, ev_nb, "U2 excl. borderline events")
for shift in (-2, 2):
    w = {ma: [cons[ma][0] + shift, cons[ma][1] + shift] for ma in MAS}
    results[f"U2_shift{shift:+d}"] = analyse(w, ev, f"U2 window shift {shift:+d}y")
for g in ("g1", "g2", "g3"):
    w = {ma: preds[ma]["groups"][g]["U2"]["cua_so"] for ma in MAS}
    results[f"U2_{g}"] = analyse(w, ev, f"U2 group {g}")

# variant charts: hit count comparison on variant persons
var_people = [p for p in sample if p["variants"]]
main_hits = var_hits = 0
for p in var_people:
    ma = p["ma_ca"]
    main_hits += 1 if hit_u2(cons[ma], ev[ma]) else 0
    for v in p["variants"]:
        var_hits += 1 if hit_u2(preds[v["ma_ca"]]["U2"]["cua_so"], ev[ma]) else 0
print(f"Variants: main-chart hits {main_hits}/{len(var_people)} persons; variant-chart hits {var_hits} over {sum(len(p['variants']) for p in var_people)} variant charts")
results["variants"] = {"persons": len(var_people), "main_hits": main_hits, "variant_hits": var_hits}

# U1 / U4 reference
for loai, key in (("U1", "tuoi_mat"), ("U4", "tuoi_dinh")):
    w = {ma: preds[ma][loai]["cua_so"] for ma in MAS}
    evm = {ma: [facts[ma][key]] if facts[ma].get(key) is not None else [] for ma in MAS}
    scorable = {ma: w[ma] for ma in MAS if evm[ma]}
    results[loai] = analyse(scorable, {ma: evm[ma] for ma in scorable}, f"{loai} reference")
w = {ma: preds[ma]["U4"]["cua_so"] for ma in MAS}
evm = {ma: [facts[ma]["tuoi_dinh_alt"]] if facts[ma].get("tuoi_dinh_alt") is not None else [] for ma in MAS}
scorable = {ma: w[ma] for ma in MAS if evm[ma]}
results["U4_alt_peak"] = analyse(scorable, {ma: evm[ma] for ma in scorable}, "U4 alt peak")

# pooled with J0117 (secondary)
j17 = json.load(open("j0117_u2.json", encoding="utf-8"))
pw = {**{f"J17-{m}": w for m, w in j17["windows"].items()}, **cons}
pe = {**{f"J17-{m}": e for m, e in j17["events"].items()}, **ev}
results["pooled_57"] = analyse(pw, pe, "POOLED J0117+J0132 U2 (secondary)")
pe_nb = {**{f"J17-{m}": e for m, e in j17["events_nb"].items()}, **ev_nb}
results["pooled_57_nb"] = analyse(pw, pe_nb, "POOLED excl. borderline (secondary)")

crit = results["U2_main"]["rate"] > results["U2_main"]["cross_base"] and results["U2_main"]["p"] < 0.05
print("CRITERION (U2 > cross-base AND p<0.05):", "MET" if crit else "NOT MET")
results["criterion_met"] = crit
json.dump(results, open("stats_output.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
