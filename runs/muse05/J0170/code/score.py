"""Chấm J0170 sau checkpoint đăng ký trước (7af5959).

Chạy: python3 code/score.py   (cần pyswisseph)
Xuất: KET_QUA.csv, KET_QUA.json; in bảng để chép vào SO_SANH_V2_VS_FIXED.md,
ABLATION.md, SUMMARY.md. verify.py dùng lại compute_all() ở đây.
"""
import csv
import json
import os
import random
import sys
from datetime import datetime

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "code"))
sys.path.insert(0, os.path.join(ROOT, "..", "J0157"))  # engine v2 gốc

import hd_v2_fixed as fx  # noqa: E402
import humandesign_v2 as v2  # noqa: E402
from rules import NEW_RULES, OLD_RULES, composite_score  # noqa: E402
from stats_hd import auc, bh_q, gate_pass, metrics, perm_p  # noqa: E402

NPERM = 10000
NSHUFFLE = 10000


def load_rows():
    ds = list(csv.DictReader(open(os.path.join(ROOT, "dataset.csv"), encoding="utf-8")))
    saved = {r["id"]: r for r in csv.DictReader(
        open(os.path.join(ROOT, "charts_features.csv"), encoding="utf-8"))}
    return ds, saved


def compute_charts():
    """Tính lại lá số v2 + fixed (88°) và fixed 45°/135° cho ablation."""
    ds, saved = load_rows()
    rows = {"v2": [], "fixed": []}
    arc_feats = {45: {}, 135: {}}
    feat_diff = angle_diff = saved_diff = arc_saved_diff = 0
    for r in ds:
        if not r["utc_datetime"]:
            continue
        dt = datetime.fromisoformat(r["utc_datetime"].replace("Z", "+00:00"))
        chart_v2 = v2.compute_hd_chart(dt)
        chart_fx = fx.compute_hd_chart(dt)
        f_v2 = v2.extract_hd_features(chart_v2)
        f_fx = fx.extract_hd_features(chart_fx)
        if f_v2 != f_fx:
            feat_diff += 1
        if chart_v2["incarnation_cross"]["angle"] != chart_fx["incarnation_cross"]["angle"]:
            angle_diff += 1
        for name, feats in (("v2", f_v2), ("fixed", f_fx)):
            row = {"id": r["id"], "split": r["split"], "giau_lon": r["giau_lon"]}
            row.update({k: str(v) for k, v in feats.items()})
            rows[name].append(row)
        s = saved[r["id"]]
        for k, v in f_v2.items():
            if str(v) != s[k]:
                saved_diff += 1
        for arc in (45, 135):
            f_arc = fx.extract_hd_features(fx.compute_hd_chart(dt, design_arc_deg=float(arc)))
            arc_feats[arc][r["id"]] = f_arc
            for code, feat in (("HD01", "center_Heart"), ("HD02", "channel_21_45"),
                               ("HD07", "center_Sacral")):
                if str(f_arc[feat]) != s[f"{code}_arc{arc}"]:
                    arc_saved_diff += 1
    meta = {"n_charts": len(rows["fixed"]), "feature_diff_charts": feat_diff,
            "angle_diff_charts": angle_diff, "saved_feature_mismatches": saved_diff,
            "arc_saved_mismatches": arc_saved_diff}
    return rows, arc_feats, meta


def score_rules(rows, rules, family_seed):
    """Chấm một họ luật trên train/test có nhãn; q BH trong họ (test)."""
    out = []
    for code, desc, pred in rules:
        entry = {"code": code, "definition": desc}
        for split in ("train", "test"):
            sub = [r for r in rows if r["split"] == split and r["giau_lon"] in ("0", "1")]
            fired = [1 if pred(r) else 0 for r in sub]
            labels = [int(r["giau_lon"]) for r in sub]
            m = metrics(fired, labels)
            if split == "test":
                m["perm_p"] = perm_p(fired, labels, m["precision"],
                                     nperm=NPERM, seed=f"J0170|{code}")
            entry[split] = m
        out.append(entry)
    qs = bh_q([e["test"]["fisher_p"] for e in out])
    for e, q in zip(out, qs):
        e["test"]["q_bh"] = q
        e["gate_pass"] = gate_pass(e["test"], q)
    return out


def shuffle_ablation(rows, rules):
    """Xáo ngày sinh: hoán vị hàng đặc trưng giữa ca test có nhãn (tương
    đương hoán vị utc_datetime vì lá số chỉ phụ thuộc thời điểm sinh)."""
    sub = [r for r in rows if r["split"] == "test" and r["giau_lon"] in ("0", "1")]
    labels = [int(r["giau_lon"]) for r in sub]
    out = {}
    for code, _desc, pred in rules:
        fired = [1 if pred(r) else 0 for r in sub]
        nf = sum(fired)
        obs = sum(y for f, y in zip(fired, labels) if f) / nf if nf else 0.0
        rng = random.Random(f"J0170|shuffle|{code}")
        fv = list(fired)
        ge = 0
        for _ in range(NSHUFFLE):
            rng.shuffle(fv)
            p = sum(y for f, y in zip(fv, labels) if f) / nf if nf else 0.0
            if p >= obs:
                ge += 1
        out[code] = {"obs_precision": obs, "pct_ge_obs": ge / NSHUFFLE * 100.0,
                     "n_shuffle": NSHUFFLE}
    return out


def compute_all():
    rows, arc_feats, meta = compute_charts()
    old_v2 = score_rules(rows["v2"], OLD_RULES, "old")
    old_fixed = score_rules(rows["fixed"], OLD_RULES, "old")
    new_fixed = score_rules(rows["fixed"], NEW_RULES, "new")
    # AUC điểm tổng hợp N08
    auc_out = {}
    for split in ("train", "test"):
        sub = [r for r in rows["fixed"] if r["split"] == split and r["giau_lon"] in ("0", "1")]
        auc_out[split] = auc([composite_score(r) for r in sub],
                             [int(r["giau_lon"]) for r in sub])
    # Ablation Design 45/135 cho 3 luật cũ (test có nhãn)
    abl = {}
    test_lab = [r for r in rows["fixed"] if r["split"] == "test" and r["giau_lon"] in ("0", "1")]
    labels = [int(r["giau_lon"]) for r in test_lab]
    for code, feat in (("HD01", "center_Heart"), ("HD02", "channel_21_45"),
                       ("HD07", "center_Sacral")):
        abl[code] = {}
        for arc in (45, 135):
            fired = [arc_feats[arc][r["id"]][feat] for r in test_lab]
            m = metrics(fired, labels)
            abl[code][str(arc)] = {"precision": m["precision"],
                                   "coverage": m["coverage"], "n_fired": m["n_fired"]}
    shuffle = shuffle_ablation(rows["fixed"], OLD_RULES + [NEW_RULES[7]])  # + N08
    return {"meta": meta, "old_v2": old_v2, "old_fixed": old_fixed,
            "new_fixed_exploratory": new_fixed, "auc_n08": auc_out,
            "ablation_design": abl, "ablation_shuffle": shuffle,
            "nperm": NPERM, "nshuffle": NSHUFFLE,
            "registration_checkpoint": "7af5959"}


def main():
    res = compute_all()
    with open(os.path.join(ROOT, "KET_QUA.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    with open(os.path.join(ROOT, "KET_QUA.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["family", "engine", "code", "definition", "split", "n", "n_fired",
                    "hits", "precision", "coverage", "base", "lift", "wilson_lo",
                    "wilson_hi", "fisher_p", "perm_p", "q_bh", "gate_pass"])
        for family, engine, entries in (("old", "v2", res["old_v2"]),
                                        ("old", "fixed", res["old_fixed"]),
                                        ("new_exploratory", "fixed", res["new_fixed_exploratory"])):
            for e in entries:
                for split in ("train", "test"):
                    m = e[split]
                    w.writerow([family, engine, e["code"], e["definition"], split,
                                m["n"], m["n_fired"], m["hits"], round(m["precision"], 4),
                                round(m["coverage"], 4), round(m["base"], 4),
                                round(m["lift"], 4), round(m["wilson_lo"], 4),
                                round(m["wilson_hi"], 4), round(m["fisher_p"], 4),
                                round(m["perm_p"], 4) if split == "test" else "",
                                round(m["q_bh"], 4) if split == "test" else "",
                                e["gate_pass"] if split == "test" else ""])
    print(json.dumps(res["meta"], ensure_ascii=False))
    for name in ("old_v2", "old_fixed", "new_fixed_exploratory"):
        print(f"\n== {name} (test) ==")
        for e in res[name]:
            t, tr = e["test"], e["train"]
            print(f"{e['code']} fired={t['n_fired']} hits={t['hits']} prec={t['precision']:.3f} "
                  f"cov={t['coverage']:.3f} lift={t['lift']:+.3f} "
                  f"Wilson=[{t['wilson_lo']:.3f},{t['wilson_hi']:.3f}] "
                  f"Fisher={t['fisher_p']:.4f} perm={t['perm_p']:.4f} q={t['q_bh']:.4f} "
                  f"gate={e['gate_pass']} | train prec={tr['precision']:.3f} fired={tr['n_fired']}")
    print("\nAUC N08", res["auc_n08"])
    print("ablation design", json.dumps(res["ablation_design"]))
    print("ablation shuffle", json.dumps(res["ablation_shuffle"]))


if __name__ == "__main__":
    main()
