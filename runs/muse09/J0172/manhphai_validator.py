#!/usr/bin/env python3
"""Pipeline kiểm định định lượng 15 luật Manh Phái (J0172).

Chế độ:
  python3 manhphai_validator.py --register   # sinh DANG_KY_TRUOC.md (trước khi chấm)
  python3 manhphai_validator.py              # kiểm sha256 đăng ký, sinh dữ liệu
                                             # mô phỏng (nếu cần), chấm 15 luật,
                                             # ghi dataset.csv/KET_QUA.*/báo cáo

Dữ liệu lần chạy này: DU_LIEU_MO_PHONG (null thuần, nhãn độc lập với luật,
seed cố định) — chỉ kiểm thử khung, không diễn giải như kết quả thật.
Chỉ dùng thư viện chuẩn Python.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from code.bazi import four_pillars          # noqa: E402
from code.laws import LAWS, evaluate_all    # noqa: E402
from code.stats import apply_gate, benjamini_hochberg, evaluate_law  # noqa: E402

SEED = 20261218
N_SIM = 800
OUTCOME_BASE_RATES = {   # xác suất nhãn = 1 trong mô phỏng null (độc lập luật)
    "y_giau_dia_vi": 0.30,
    "y_quyen_lanh_dao": 0.25,
    "y_tai_kho_phat": 0.35,
    "y_ung_ky_muon": 0.40,
    "y_giau_on_dinh": 0.30,
    "y_bien_dong": 0.30,
    "y_doi_huong": 0.35,
    "y_trac_tro": 0.35,
    "y_the_yeu_kho_thanh": 0.35,
    "y_su_kien": 0.30,
}
REGISTERED_FILES = ["LUAT_15.md", "code/laws.py"]


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# ---------------------------------------------------------------- đăng ký trước
def register(root: Path = ROOT) -> Path:
    lines = [
        "# DANG_KY_TRUOC — Đăng ký trước (pre-registration) J0172",
        "",
        "Sinh tự động từ đặc tả luật TRƯỚC khi chấm. Pipeline từ chối chạy nếu",
        "sha256 của bất kỳ file đăng ký nào dưới đây thay đổi sau đăng ký.",
        "",
        f"- Seed mô phỏng: {SEED}",
        f"- Cỡ mẫu mô phỏng: {N_SIM} (DU_LIEU_MO_PHONG, null thuần)",
        "- Chia train/test: phân tầng theo tổng số nhãn dương, thứ tự tất định",
        "  theo sha256(id), ~20% vào test (test là tập chính để chấm cổng).",
        "- Cổng: precision >= 0,70; coverage >= 0,15; n_fired >= 15;",
        "  cận dưới bootstrap CI 95% > nền; q_BH < 0,05 (BH trên 15 luật,",
        "  p đầu vào Fisher exact một phía 'greater').",
        "- Bootstrap 2.000 lần, hoán vị 10.000 lần, seed cố định theo luật.",
        "",
        "## Hash file đặc tả",
        "",
    ]
    for rel in REGISTERED_FILES:
        lines.append(f"- `{rel}` sha256: `{sha256_of(root / rel)}`")
    lines += ["", "## Luật và bài toán nhị phân", ""]
    for law in LAWS:
        lines.append(f"- {law.code} — {law.name}; nhãn `{law.outcome}`; "
                     f"hướng: {law.direction}")
    lines.append("")
    out = root / "DANG_KY_TRUOC.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


def verify_registration(root: Path = ROOT) -> None:
    """Từ chối chạy (SystemExit) nếu file luật đổi sau đăng ký."""
    reg = root / "DANG_KY_TRUOC.md"
    if not reg.exists():
        raise SystemExit("LỖI: chưa có DANG_KY_TRUOC.md — chạy --register trước khi chấm.")
    text = reg.read_text(encoding="utf-8")
    for rel in REGISTERED_FILES:
        current = sha256_of(root / rel)
        if current not in text:
            raise SystemExit(
                f"LỖI ĐĂNG KÝ TRƯỚC: {rel} đã thay đổi sau đăng ký "
                f"(sha256 hiện tại {current} không khớp DANG_KY_TRUOC.md). "
                "Pipeline từ chối chấm. Nếu thay đổi là chủ ý, đăng ký lại "
                "bằng --register và ghi rõ lý do trong NOTES.md.")


# ---------------------------------------------------------------- dữ liệu mô phỏng
def simulate(n: int = N_SIM, seed: int = SEED) -> list[dict]:
    """DU_LIEU_MO_PHONG null thuần: ngày giờ sinh ngẫu nhiên 1950–2000,
    nhãn Bernoulli độc lập với tứ trụ/luật. Không phải ca thật."""
    rng = random.Random(seed)
    start = datetime(1950, 1, 1)
    span_days = (datetime(2000, 12, 31) - start).days
    rows = []
    for i in range(n):
        birth = start + timedelta(days=rng.randrange(span_days),
                                  hours=rng.randrange(24),
                                  minutes=rng.randrange(60))
        fp = four_pillars(birth, tz_offset_hours=7)
        event_year = birth.year + rng.randint(30, 50)
        row = {
            "id": f"SIM{i:04d}",
            "du_lieu": "DU_LIEU_MO_PHONG",
            "birth_local": birth.strftime("%Y-%m-%d %H:%M"),
            "tz_offset_hours": 7,
            "tu_tru": str(fp),
            "event_year": event_year,
        }
        for col, p in OUTCOME_BASE_RATES.items():
            row[col] = 1 if rng.random() < p else 0
        fired = evaluate_all(fp, {"event_year": event_year})
        for law in LAWS:
            row[f"fired_{law.code}"] = 1 if fired[law.code].fired else 0
        rows.append(row)
    return rows


def stratified_split(rows: list[dict], outcome_cols: list[str]) -> dict[str, str]:
    """Chia train/test phân tầng tất định: tầng = tổng số nhãn dương của ca
    (phân tầng đồng thời theo mọi cột nhãn là không khả thi với 10 cột nhị
    phân; tổng nhãn là proxy cân bằng nhãn tổng thể, ghi rõ giới hạn này).
    Trong mỗi tầng, sắp xếp theo sha256(id) và lấy round(len/5) ca đầu vào
    test (~20%)."""
    strata: dict[int, list[dict]] = {}
    for r in rows:
        key = sum(r[c] for c in outcome_cols)
        strata.setdefault(key, []).append(r)
    assignment: dict[str, str] = {}
    for members in strata.values():
        ordered = sorted(members,
                         key=lambda r: hashlib.sha256(r["id"].encode()).hexdigest())
        n_test = round(len(ordered) / 5)
        for k, r in enumerate(ordered):
            assignment[r["id"]] = "test" if k < n_test else "train"
    return assignment


# ---------------------------------------------------------------- chấm
def score(rows: list[dict]) -> list[dict]:
    outcome_cols = list(OUTCOME_BASE_RATES)
    split = stratified_split(rows, outcome_cols)
    for r in rows:
        r["split"] = split[r["id"]]
    test = [r for r in rows if r["split"] == "test"]
    train = [r for r in rows if r["split"] == "train"]

    results = []
    for idx, law in enumerate(LAWS):
        fired = [r[f"fired_{law.code}"] for r in test]
        y = [r[law.outcome] for r in test]
        s = evaluate_law(fired, y, seed=SEED + idx * 1000,
                         n_boot=2000, n_perm=10000)
        fired_tr = [r[f"fired_{law.code}"] for r in train]
        y_tr = [r[law.outcome] for r in train]
        n_fired_tr = sum(fired_tr)
        prec_tr = (sum(yy for fr, yy in zip(fired_tr, y_tr) if fr) / n_fired_tr
                   if n_fired_tr else 0.0)
        results.append({"law": law, "stats": s,
                        "train_n_fired": n_fired_tr, "train_precision": prec_tr})
    qvals = benjamini_hochberg([r["stats"].fisher_p for r in results])
    for r, q in zip(results, qvals):
        r["stats"].q_bh = q
        apply_gate(r["stats"])
    return results


def fmt(x: float, digits: int = 4) -> str:
    return f"{x:.{digits}f}"


def write_outputs(rows: list[dict], results: list[dict], root: Path = ROOT) -> None:
    # dataset.csv
    cols = list(rows[0].keys())
    with open(root / "dataset.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    n_test = sum(1 for r in rows if r["split"] == "test")
    n_train = len(rows) - n_test

    # KET_QUA.csv / .json
    ket_rows = []
    for r in results:
        law, s = r["law"], r["stats"]
        ket_rows.append({
            "ma_luat": law.code, "ten_luat": law.name, "cot_nhan": law.outcome,
            "du_lieu": "DU_LIEU_MO_PHONG", "tap": "test",
            "n": s.n, "n_fired": s.n_fired, "tp": s.tp,
            "precision": round(s.precision, 6), "coverage": round(s.coverage, 6),
            "base_rate": round(s.base_rate, 6), "lift": round(s.lift, 6),
            "bootstrap_ci_low": round(s.bootstrap_ci_low, 6),
            "bootstrap_ci_high": round(s.bootstrap_ci_high, 6),
            "wilson_low": round(s.wilson_low, 6),
            "wilson_high": round(s.wilson_high, 6),
            "fisher_p_greater": round(s.fisher_p, 6),
            "permutation_p": round(s.permutation_p, 6),
            "q_bh": round(s.q_bh, 6),
            "odds_ratio": round(s.odds_ratio, 6),
            "or_ci_low": round(s.or_ci_low, 6), "or_ci_high": round(s.or_ci_high, 6),
            "cohens_h": round(s.cohens_h, 6),
            "lift_per_se": round(s.lift_per_se, 6),
            "train_n_fired": r["train_n_fired"],
            "train_precision": round(r["train_precision"], 6),
            "gate_pass": int(s.gate_pass), "gate_detail": s.gate_detail,
        })
    with open(root / "KET_QUA.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(ket_rows[0].keys()))
        w.writeheader()
        w.writerows(ket_rows)
    payload = {
        "job_id": "J0172", "du_lieu": "DU_LIEU_MO_PHONG",
        "ghi_chu": "Nhãn mô phỏng null thuần, độc lập với luật; chỉ kiểm thử "
                   "khung, không phải bằng chứng về luật thật.",
        "seed": SEED, "n_total": len(rows), "n_train": n_train, "n_test": n_test,
        "bootstrap_reps": 2000, "permutation_reps": 10000,
        "gate": {"precision_min": 0.70, "coverage_min": 0.15, "n_fired_min": 15,
                 "bootstrap_ci_low_gt_base": True, "q_bh_max": 0.05},
        "results": ket_rows,
    }
    (root / "KET_QUA.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    passed = [r for r in ket_rows if r["gate_pass"]]
    table = ["| Mã | n_fired | precision | coverage | nền | lift | q_BH | cổng |",
             "|---|---|---|---|---|---|---|---|"]
    for r in ket_rows:
        table.append(f"| {r['ma_luat']} | {r['n_fired']} | {fmt(r['precision'],3)} "
                      f"| {fmt(r['coverage'],3)} | {fmt(r['base_rate'],3)} "
                      f"| {fmt(r['lift'],3)} | {fmt(r['q_bh'],4)} "
                      f"| {'ĐẠT' if r['gate_pass'] else 'trượt'} |")

    summary = [
        "# SUMMARY — J0172 (DU_LIEU_MO_PHONG)",
        "",
        f"- Bộ khung kiểm định 15 luật Manh Phái, dữ liệu mô phỏng null thuần",
        f"  n={len(rows)} (train {n_train}, test {n_test}), seed {SEED}.",
        "- Nhãn độc lập với luật: kết quả chỉ kiểm thử khung, KHÔNG phải",
        "  bằng chứng về luật thật.",
        f"- Luật qua cổng định sẵn trên test: {len(passed)}/15"
        + (f" ({', '.join(r['ma_luat'] for r in passed)})" if passed else "") + ".",
        "- Precision/coverage/q từng luật: xem KET_QUA.csv và TONG_HOP.md.",
        "- Đăng ký trước: DANG_KY_TRUOC.md (sha256 đặc tả, pipeline từ chối",
        "  chạy nếu file luật đổi sau đăng ký).",
        "- Chạy: python3 manhphai_validator.py --register rồi",
        "  python3 manhphai_validator.py; tests: python3 -m unittest discover -s tests",
        "- Khoảng trống chính: chưa có dữ liệu thật có giờ sinh + nhãn khách",
        "  quan; đại vận chưa mô hình hóa (KHOANG_TRONG.md).",
    ]
    assert len(summary) <= 30, "SUMMARY vượt 30 dòng"
    (root / "SUMMARY.md").write_text("\n".join(summary) + "\n", encoding="utf-8")

    tong_hop = [
        "# TONG_HOP — J0172 (DU_LIEU_MO_PHONG)",
        "",
        "## Thiết kế",
        "",
        f"- Dữ liệu mô phỏng null thuần n={len(rows)}, seed {SEED}: ngày giờ sinh",
        "  ngẫu nhiên 1950–2000 (UTC+7), nhãn Bernoulli độc lập với tứ trụ/luật.",
        "  Mục đích: kiểm thử khung phát hiện đúng 'không có tín hiệu' và các",
        "  cổng thống kê vận hành đúng; không diễn giải như kết quả thật.",
        f"- Chia train/test phân tầng (tổng nhãn dương) tất định theo sha256(id):",
        f"  train {n_train},",
        f"  test {n_test}; cổng chấm trên test, precision train ghi kèm để đối chiếu.",
        "- Mỗi luật: precision, coverage, nền, lift, bootstrap CI 95% (2.000 lần),",
        "  Wilson 95%, Fisher exact một phía, p hoán vị (10.000 lần), q_BH trên",
        "  15 luật, odds ratio + CI, Cohen's h, (precision−nền)/SE.",
        "- Cổng định sẵn: precision ≥ 0,70, coverage ≥ 0,15, n_fired ≥ 15,",
        "  cận dưới bootstrap CI > nền, q_BH < 0,05.",
        "",
        "## Kết quả trên test (số do code tính, nguồn KET_QUA.csv)",
        "",
        *table,
        "",
        f"Luật qua cổng: {len(passed)}/15"
        + (f" ({', '.join(r['ma_luat'] for r in passed)})" if passed else "")
        + ". Với nhãn null độc lập, kỳ vọng đúng của khung là không luật nào",
        "qua cổng một cách hệ thống; bất kỳ luật nào 'đạt' đơn lẻ ở đây cũng",
        "chỉ là nhiễu mô phỏng và phải đọc kèm q_BH, không phải phát hiện thật.",
        "",
        "## Đọc kết quả đúng cách",
        "",
        "- Precision quanh nền và lift quanh 1 là dấu hiệu khung hoạt động đúng",
        "  trên null, không phải kết luận về Manh Phái.",
        "- Muốn kết luận về luật thật cần dữ liệu thật: nhân vật công khai có giờ",
        "  sinh tin cậy (vd Astro-Databank hạng AA/A) + nhãn khách quan có URL,",
        "  đăng ký trước rồi mới chấm (xem KHOANG_TRONG.md).",
        "- Tín hiệu cấy chỉ có trong unit test riêng để chứng minh pipeline",
        "  phát hiện được tín hiệu khi nó tồn tại; không nằm trong dataset này.",
    ]
    (root / "TONG_HOP.md").write_text("\n".join(tong_hop) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--register", action="store_true",
                    help="sinh DANG_KY_TRUOC.md từ đặc tả hiện tại rồi thoát")
    ap.add_argument("--n", type=int, default=N_SIM, help="cỡ mẫu mô phỏng")
    args = ap.parse_args(argv)
    if args.register:
        out = register()
        print(f"Đã đăng ký trước: {out}")
        return 0
    verify_registration()
    rows = simulate(n=args.n)
    results = score(rows)
    write_outputs(rows, results)
    passed = [r["law"].code for r in results if r["stats"].gate_pass]
    print(f"DU_LIEU_MO_PHONG n={len(rows)}; luật qua cổng: "
          f"{len(passed)}/15 {passed}")
    for r in results:
        s = r["stats"]
        print(f"{r['law'].code}: n_fired={s.n_fired} precision={s.precision:.3f} "
              f"coverage={s.coverage:.3f} base={s.base_rate:.3f} "
              f"q_BH={s.q_bh:.4f} gate={'ĐẠT' if s.gate_pass else 'trượt'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
