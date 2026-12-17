# -*- coding: utf-8 -*-
"""J0156 — verify.py: tái tạo số trong KET_QUA.csv/TY_LE.md từ đầu vào đã khóa.

Kiểm: (1) sha256 DANG_KY_TRUOC.md/LUAT_KHOA.md/DU_DOAN_TEST.csv khớp NOTES.md;
(2) DU_DOAN_TEST.csv khớp dự đoán tính lại từ lá số; (3) mọi cột số trong
KET_QUA.csv tái tạo đúng (Fisher/Wilson/BH tất định; hoán vị nhãn và xáo ngày
sinh chạy lại đúng thứ tự tiêu thụ RNG như code/score.py, cùng seed).
Chạy: python3 verify.py  (từ thư mục out/). In VERIFY OK nếu mọi số khớp.
"""
import csv, hashlib, pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "code"))
import laws
from charts import chart_of
from score import stats_for, perm_p, precision_of, bh, SEED_INT
from datetime import datetime

OUT = pathlib.Path(__file__).resolve().parent


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def main():
    errs = []
    notes = (OUT / "NOTES.md").read_text(encoding="utf-8")
    for fn in ["DANG_KY_TRUOC.md", "LUAT_KHOA.md", "DU_DOAN_TEST.csv"]:
        if sha(OUT / fn) not in notes:
            errs.append(f"sha {fn} không khớp NOTES.md")
    rows = list(csv.DictReader(open(OUT / "dataset_n400.csv", encoding="utf-8")))
    by_id = {r["id"]: r for r in rows}
    usable = {r["id"]: r for r in rows if r["co_du_chan_thai_duong"] == "1" and r["ten_mui_gio"]}
    preds = {r["id"]: {k: int(v) for k, v in r.items() if k != "id"}
             for r in csv.DictReader(open(OUT / "DU_DOAN_TEST.csv", encoding="utf-8"))}
    # (2) dự đoán tính lại
    for i, r in usable.items():
        if r["split"] != "test":
            continue
        ch = chart_of(r)
        for code, (fn, _, _) in laws.LAWS.items():
            if (1 if fn(ch) else 0) != preds[i][code]:
                errs.append(f"dự đoán lệch {i} {code}")
    # (3) RNG: xáo ngày sinh trước (như score.py), rồi hoán vị nhãn theo từng luật
    rng = random.Random(SEED_INT)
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
    clock_stats = {}
    for code, (_fn, prob, pred_label) in laws.LAWS.items():
        fm = {}
        for i, r in usable.items():
            if r["split"] == "test":
                fm[i] = bool(laws.LAWS[code][0](chart_of(r, hour_mode="clock")))
        clock_stats[code] = stats_for(fm, by_id, "test", prob, pred_label)
    train_fired = {}
    for i, r in usable.items():
        if r["split"] == "train":
            ch = chart_of(r)
            train_fired[i] = {code: (1 if fn(ch) else 0) for code, (fn, _, _) in laws.LAWS.items()}
    expected = {r["ma_luat"]: r for r in csv.DictReader(open(OUT / "KET_QUA.csv", encoding="utf-8"))}
    fisher_ps, recomputed = [], []
    for code, (_fn, prob, pred_label) in laws.LAWS.items():
        fm_test = {i: bool(preds[i][code]) for i in preds}
        st = stats_for(fm_test, by_id, "test", prob, pred_label)
        st["perm_p"] = perm_p(fm_test, by_id, "test", prob, pred_label, st["precision"], rng)
        fm_train = {i: bool(train_fired[i][code]) for i in train_fired}
        tr = stats_for(fm_train, by_id, "train", prob, pred_label)
        dist = sorted(p for p in shuffle_prec[code] if p is not None)
        pct = (sum(1 for p in dist if p >= st["precision"]) / len(dist)) if dist else None
        p95 = dist[min(len(dist) - 1, int(0.95 * len(dist)))] if dist else None
        recomputed.append({**st, "ma_luat": code,
                           "train_precision": tr["precision"], "train_coverage": tr["coverage"],
                           "train_n_fired": tr["n_fired"], "train_n": tr["n"],
                           "clock_precision": clock_stats[code]["precision"],
                           "clock_coverage": clock_stats[code]["coverage"],
                           "shuffle_pct_ge": pct, "shuffle_p95": p95})
        fisher_ps.append(st["fisher_p"])
    for res, q in zip(recomputed, bh(fisher_ps)):
        res["q_bh"] = q
    num_cols = ["precision", "coverage", "base", "lift", "wilson_lo", "wilson_hi", "fisher_p",
                "binom_p", "perm_p", "q_bh", "train_precision", "train_coverage",
                "clock_precision", "clock_coverage", "shuffle_pct_ge", "shuffle_p95"]
    int_cols = ["n", "n_fired", "hits", "train_n", "train_n_fired"]
    for res in recomputed:
        exp = expected[res["ma_luat"]]
        for c in int_cols:
            if int(exp[c]) != res[c]:
                errs.append(f"{res['ma_luat']} {c}: file={exp[c]} recompute={res[c]}")
        for c in num_cols:
            if abs(float(exp[c]) - res[c]) > 1e-9:
                errs.append(f"{res['ma_luat']} {c}: file={exp[c]} recompute={res[c]}")
    if errs:
        print("VERIFY FAIL"); [print(" -", e) for e in errs[:20]]; sys.exit(1)
    print("VERIFY OK — mọi số trong KET_QUA.csv tái tạo đúng; sha khớp NOTES.md; DU_DOAN_TEST khớp lá số tính lại.")


if __name__ == "__main__":
    main()
