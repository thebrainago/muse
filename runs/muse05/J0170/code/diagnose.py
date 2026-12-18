"""Chẩn đoán J0170: phân bố đặc trưng + power analysis mô phỏng.

Chạy: python3 code/diagnose.py
Xuất: PHAN_BO_DAC_TRUNG.csv (thư mục J0170) và in số liệu power/diagnosis
để chép vào CHAN_DOAN.md / POWER_ANALYSIS.md (mọi số tính bằng code này).
"""
import csv
import json
import math
import os
import random
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
from stats_hd import hypergeom_sf, wilson  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


def load():
    rows = list(csv.DictReader(open(os.path.join(ROOT, "charts_features.csv"),
                                     encoding="utf-8")))
    ds = list(csv.DictReader(open(os.path.join(ROOT, "dataset.csv"),
                                   encoding="utf-8")))
    return rows, ds


def phan_bo(rows):
    lab = [r for r in rows if r["giau_lon"] in ("0", "1")]
    pos = [r for r in lab if r["giau_lon"] == "1"]
    neg = [r for r in lab if r["giau_lon"] == "0"]
    out = []

    def add(kind, name, pred):
        out.append({
            "loai": kind, "dac_trung": name,
            "n_toan_mau": len(rows), "so_toan_mau": sum(1 for r in rows if pred(r)),
            "ty_le_toan_mau": round(sum(1 for r in rows if pred(r)) / len(rows), 4),
            "n_co_nhan": len(lab), "so_co_nhan": sum(1 for r in lab if pred(r)),
            "ty_le_co_nhan": round(sum(1 for r in lab if pred(r)) / len(lab), 4),
            "so_giau_lon_1": sum(1 for r in pos if pred(r)),
            "ty_le_giau_lon_1": round(sum(1 for r in pos if pred(r)) / len(pos), 4),
            "so_giau_lon_0": sum(1 for r in neg if pred(r)),
            "ty_le_giau_lon_0": round(sum(1 for r in neg if pred(r)) / len(neg), 4),
        })

    for g in range(1, 65):
        add("gate", f"gate_{g}", lambda r, g=g: r[f"gate_{g}"] == "1")
    chan_cols = [c for c in rows[0] if c.startswith("channel_")]
    for c in chan_cols:
        add("channel", c, lambda r, c=c: r[c] == "1")
    for c in [c for c in rows[0] if c.startswith("center_")]:
        add("center", c, lambda r, c=c: r[c] == "1")
    for field in ("type", "authority", "profile", "definition"):
        for val in sorted({r[field] for r in rows}):
            add(field, val, lambda r, f=field, v=val: r[f] == v)
    path = os.path.join(ROOT, "PHAN_BO_DAC_TRUNG.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    return out


def gate_ok(hits, nf, n_test, base=0.5, q_thresh_p=0.05 / 3):
    """Cổng đầy đủ xấp xỉ: Fisher p <= 0,05/3 thay cho q_BH<0,05 (bảo thủ,
    tương đương BH khi luật này là p nhỏ nhất trong 3 luật)."""
    if nf < 15 or nf / n_test < 0.15:
        return False
    prec = hits / nf
    if prec < 0.70:
        return False
    lo, _ = wilson(hits, nf)
    if lo <= base:
        return False
    pos = n_test // 2
    return hypergeom_sf(hits, pos, nf, n_test) <= q_thresh_p


def min_hits(nf, n_test=40):
    for hits in range(nf + 1):
        if gate_ok(hits, nf, n_test):
            return hits
    return None


def power_binom(nf, p_true, n_test=40, full_gate=True):
    """Công suất giải tích: hits ~ Binomial(nf, p_true)."""
    tot = 0.0
    for hits in range(nf + 1):
        ok = gate_ok(hits, nf, n_test) if full_gate else (
            nf >= 15 and wilson(hits, nf)[0] > 0.5
            and hypergeom_sf(hits, n_test // 2, nf, n_test) <= 0.05 / 3)
        if ok:
            tot += math.comb(nf, hits) * p_true ** hits * (1 - p_true) ** (nf - hits)
    return tot


def power_mc(n_test, fire_rate, p_true, nsim=20000, seed="J0170-power"):
    """Mô phỏng Monte Carlo toàn cổng: nf ~ Binomial(n_test, fire_rate),
    hits | nf ~ Binomial(nf, p_true); nền 0,5, Fisher theo bảng n_test/2 dương."""
    rng = random.Random(seed + f"|{n_test}|{fire_rate}|{p_true}")
    ok = 0
    for _ in range(nsim):
        nf = sum(1 for _ in range(n_test) if rng.random() < fire_rate)
        if nf == 0:
            continue
        hits = sum(1 for _ in range(nf) if rng.random() < p_true)
        if gate_ok(hits, nf, n_test):
            ok += 1
    return ok / nsim


def main():
    rows, ds = load()
    pb = phan_bo(rows)
    print(f"PHAN_BO rows={len(pb)}")
    # --- chẩn đoán mẫu/nhãn ---
    lab_ds = [r for r in ds if r["giau_lon"] in ("0", "1")]
    print("dataset", len(ds), "charts", len(rows), "labeled", len(lab_ds))
    print("sex x label", Counter((r["gioi_tinh"], r["giau_lon"]) for r in lab_ds))
    for lab in "01":
        yy = sorted(int(r["ngay_sinh"][:4]) for r in lab_ds if r["giau_lon"] == lab)
        print("label", lab, "n", len(yy), "median birth year", yy[len(yy) // 2],
              "range", yy[0], yy[-1])
    print("source x label", Counter((r["nguon_ca"], r["giau_lon"]) for r in lab_ds))
    print("rodden labeled", Counter(r["rodden"] for r in lab_ds))
    # đặc trưng hiếm/phổ biến trong test có nhãn
    test_lab = [r for r in rows if r["split"] == "test" and r["giau_lon"] in ("0", "1")]
    for feat in ("center_Heart", "channel_21_45", "center_Sacral"):
        print(feat, "test fired", sum(1 for r in test_lab if r[feat] == "1"), "/", len(test_lab))
    # --- power: ngưỡng hits tối thiểu theo nf ở n_test=40 ---
    print("\nmin hits to pass full gate (n_test=40, base=0.5):")
    for nf in (6, 10, 14, 15, 20, 26, 30, 40):
        mh = min_hits(nf)
        print(f" nf={nf}: min_hits={mh}" + (f" precision>={mh/nf:.3f}" if mh else " (không thể: nf<15 hoặc không đạt)"))
    print("\npower (analytic, fixed nf, full gate) n_test=40:")
    for nf in (14, 15, 20, 26):
        print(f" nf={nf}: " + " ".join(
            f"p={p}: {power_binom(nf, p):.3f}" for p in (0.60, 0.65, 0.70, 0.80)))
    print("\npower MC full gate, n_test=40, fire rates of HD01/HD02/HD07:")
    for name, fr in (("HD01", 0.35), ("HD02", 0.15), ("HD07", 0.65)):
        print(f" {name} fire={fr}: " + " ".join(
            f"p={p}: {power_mc(40, fr, p):.3f}" for p in (0.60, 0.65, 0.70, 0.80)))
    print("\nsample size search (MC, full gate, fire=0.35): power by n_test")
    for p in (0.60, 0.65, 0.70, 0.75, 0.80):
        line = []
        for n_test in (40, 80, 120, 200, 400, 800):
            line.append(f"n={n_test}:{power_mc(n_test, 0.35, p, nsim=8000):.3f}")
        print(f" p={p}: " + " ".join(line))
    print("\nsample size search (MC, full gate, fire=0.65, p=0.75/0.80):")
    for p in (0.75, 0.80):
        line = []
        for n_test in (40, 80, 120, 200, 400):
            line.append(f"n={n_test}:{power_mc(n_test, 0.65, p, nsim=8000):.3f}")
        print(f" p={p}: " + " ".join(line))
    # Wilson width illustration
    for hits, nf in ((7, 14), (4, 6), (16, 26)):
        lo, hi = wilson(hits, nf)
        print(f"Wilson {hits}/{nf}: [{lo:.3f},{hi:.3f}] width={hi-lo:.3f}")


if __name__ == "__main__":
    main()
