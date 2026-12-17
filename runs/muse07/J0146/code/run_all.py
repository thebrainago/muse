#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J0146 pipeline: MAU -> DAC_TRUNG -> chọn luật train -> khóa -> chấm test -> báo cáo.

Thứ tự trong code là thứ tự thực thi: LUAT_KHOA.md + DU_DOAN_TEST.csv được ghi
và hash vào NOTES.md TRƯỚC đoạn chấm test.
Dữ liệu mẫu nằm ở code/sample_data.py (CASES), thu thập từ nguồn công khai.
"""
import csv, hashlib, json, math, os, random, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from features import features, RULES
from sample_data import CASES, SEARCH_NOTES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEED = "J0146-20261217"
PERM_SEED = 1462026
N_PERM = 2000


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def split_of(case_id):
    v = int(hashlib.sha256(f"{SEED}|{case_id}".encode()).hexdigest(), 16)
    return "train" if v % 2 == 0 else "test"


def wilson(k, n, z=1.959964):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, centre - half), min(1.0, centre + half))


def metrics(rows, rule_fn, labels=None):
    """rows: list dict có 'feat' và 'nhan_giau_lon' (hoặc labels song song)."""
    fired = [i for i, r in enumerate(rows) if rule_fn(r["feat"])]
    lab = labels if labels is not None else [r["nhan_giau_lon"] for r in rows]
    tp = sum(1 for i in fired if lab[i] == 1)
    prec = tp / len(fired) if fired else 0.0
    return {"n": len(rows), "fired": len(fired), "tp": tp, "precision": prec,
            "coverage": len(fired) / len(rows) if rows else 0.0,
            "wilson": wilson(tp, len(fired))}


def select_rule(train_rows, labels=None):
    lab = labels if labels is not None else [r["nhan_giau_lon"] for r in train_rows]
    scored = []
    for idx, (rid, desc, fn) in enumerate(RULES):
        m = metrics(train_rows, fn, lab)
        scored.append((idx, rid, desc, m))
    pool = [s for s in scored if s[3]["fired"] >= 5] or [s for s in scored if s[3]["fired"] >= 1]
    if not pool:
        return scored[0], scored, True
    best = sorted(pool, key=lambda s: (-s[3]["precision"], -s[3]["coverage"], s[0]))[0]
    return best, scored, len([s for s in scored if s[3]["fired"] >= 5]) == 0


def fmt_pct(x):
    return f"{100*x:.1f}%"


def main():
    rows = []
    for c in CASES:
        r = dict(c)
        r["split"] = split_of(r["id_ca"])
        r["feat"] = features(r["ngay_sinh"], r["gio_sinh"])
        rows.append(r)
    rows.sort(key=lambda r: (r["nhan_giau_lon"], r["ten"]))
    # id_ca giữ nguyên như đăng ký dữ liệu; sắp xếp hiển thị không đổi split (hash theo id)
    train = [r for r in rows if r["split"] == "train"]
    test = [r for r in rows if r["split"] == "test"]
    n = len(rows)
    cnt_label = Counter(r["nhan_giau_lon"] for r in rows)
    cnt_rodden = Counter(r["rodden"] for r in rows)
    cnt_split_label = Counter((r["split"], r["nhan_giau_lon"]) for r in rows)
    target_met = n >= 80 and cnt_label.get(1, 0) >= 35 and cnt_label.get(0, 0) >= 35
    status = "done" if target_met else "partial"

    # --- MAU.csv ---
    mau_fields = ["id_ca", "ten", "ngay_sinh", "gio_sinh", "noi_sinh", "rodden",
                  "split", "nhan_giau_lon", "kieu_su_nghiep", "ly_do_xep_lop",
                  "url_nguon_sinh", "url_nguon_nhan"]
    with open(os.path.join(ROOT, "MAU.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=mau_fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in mau_fields})

    # --- DAC_TRUNG.csv ---
    feat_keys = list(rows[0]["feat"].keys()) if rows else []
    with open(os.path.join(ROOT, "DAC_TRUNG.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["id_ca", "ten", "split", "nhan_giau_lon"] + feat_keys)
        w.writeheader()
        for r in rows:
            w.writerow({"id_ca": r["id_ca"], "ten": r["ten"], "split": r["split"],
                        "nhan_giau_lon": r["nhan_giau_lon"], **r["feat"]})

    # --- Chọn luật chỉ trên train, rồi KHÓA trước khi chấm test ---
    (b_idx, b_id, b_desc, b_train_m), train_scored, lowered = select_rule(train)
    b_fn = RULES[b_idx][2]
    with open(os.path.join(ROOT, "LUAT_KHOA.md"), "w", encoding="utf-8") as fh:
        fh.write("# J0146 — Luật khóa (chọn chỉ trên train)\n\n")
        fh.write(f"- Luật khóa: **{b_id} — `{b_desc}`**\n")
        fh.write(f"- Quy tắc chọn: precision train cao nhất trong các luật bắn ≥ "
                 f"{'1 (hạ ngưỡng vì không luật nào bắn ≥5)' if lowered else '5'} trên train; "
                 "hòa thì coverage cao hơn, rồi số hiệu nhỏ hơn.\n")
        fh.write(f"- Train: n={b_train_m['n']}, fired={b_train_m['fired']}, "
                 f"precision={fmt_pct(b_train_m['precision'])}, "
                 f"coverage={fmt_pct(b_train_m['coverage'])}.\n")
        fh.write("- Số luật đã thử: 20 (R01–R20 trong DANG_KY_TRUOC.md). "
                 "Không dò thêm ngoài danh sách đăng ký.\n")
        fh.write("- File này và DU_DOAN_TEST.csv được ghi + hash vào NOTES.md "
                 "trước khi chấm test. Không sửa luật sau khi thấy test.\n\n")
        fh.write("## Toàn bộ luật trên train\n\n| Luật | Điều kiện | fired train | precision train | coverage train |\n")
        fh.write("|---|---|---:|---:|---:|\n")
        for _, rid, desc, m in train_scored:
            fh.write(f"| {rid} | `{desc}` | {m['fired']} | {fmt_pct(m['precision'])} | {fmt_pct(m['coverage'])} |\n")
    with open(os.path.join(ROOT, "DU_DOAN_TEST.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id_ca", "ten", "luat_khoa", "du_doan_giau_lon"])
        for r in sorted(test, key=lambda x: x["id_ca"]):
            w.writerow([r["id_ca"], r["ten"], b_id, int(bool(b_fn(r["feat"])))])
    lock_hash_luat = sha256_file(os.path.join(ROOT, "LUAT_KHOA.md"))
    lock_hash_du_doan = sha256_file(os.path.join(ROOT, "DU_DOAN_TEST.csv"))
    notes_path = os.path.join(ROOT, "NOTES.md")
    existing_notes = open(notes_path, encoding="utf-8").read() if os.path.exists(notes_path) else ""
    if lock_hash_luat not in existing_notes or lock_hash_du_doan not in existing_notes:
        with open(notes_path, "a", encoding="utf-8") as fh:
            fh.write("\n## Khóa luật trước khi chấm test\n\n")
            fh.write(f"- Luật khóa: {b_id} — `{b_desc}`\n")
            fh.write(f"- sha256 `LUAT_KHOA.md`: `{lock_hash_luat}`\n")
            fh.write(f"- sha256 `DU_DOAN_TEST.csv`: `{lock_hash_du_doan}`\n")
            fh.write("- Hai hash trên ghi trước đoạn chấm test trong `code/run_all.py`; "
                     "test chấm một lần sau khóa.\n")

    # --- Chấm test một lần ---
    test_m = metrics(test, b_fn)
    base_test = max(Counter(r["nhan_giau_lon"] for r in test).values()) / len(test) if test else 0
    base_all = max(cnt_label.values()) / n if n else 0
    all_rule_test = [(rid, desc, metrics(test, fn)) for rid, desc, fn in RULES]
    best_test_desc = max(all_rule_test, key=lambda x: (x[2]["precision"], x[2]["coverage"]))
    curve = []
    for k in range(0, 7):
        curve.append((k, metrics(test, lambda f, k=k: f["diem_giau"] >= k)))

    # Hoán vị: xáo nhãn toàn mẫu, lặp lại chọn luật trên train, chấm precision test
    rng = random.Random(PERM_SEED)
    all_labels = [r["nhan_giau_lon"] for r in rows]
    train_idx = [i for i, r in enumerate(rows) if r["split"] == "train"]
    test_idx = [i for i, r in enumerate(rows) if r["split"] == "test"]
    ge = 0
    for _ in range(N_PERM):
        perm = all_labels[:]
        rng.shuffle(perm)
        perm_train_labels = [perm[i] for i in train_idx]
        perm_test_labels = [perm[i] for i in test_idx]
        (p_idx, *_), _, _ = select_rule(train, perm_train_labels)
        p_m = metrics(test, RULES[p_idx][2], perm_test_labels)
        if p_m["precision"] >= test_m["precision"]:
            ge += 1
    p_perm = (1 + ge) / (N_PERM + 1)

    fired_needed = max(math.ceil(0.20 * len(test)), 10) if test else 10
    passed = (test_m["precision"] >= 0.70 and test_m["wilson"][0] > base_test
              and p_perm < 0.05 and test_m["fired"] >= fired_needed)
    verdict = "ĐẠT" if passed else "KHÔNG ĐẠT"

    results = {
        "n": n, "label_counts": dict(cnt_label), "rodden_counts": dict(cnt_rodden),
        "split_label_counts": {f"{k[0]}_{k[1]}": v for k, v in sorted(cnt_split_label.items())},
        "locked_rule": b_id, "locked_desc": b_desc,
        "train_metrics": {k: v for k, v in b_train_m.items() if k != "wilson"},
        "test_metrics": {k: v for k, v in test_m.items() if k != "wilson"},
        "test_wilson": test_m["wilson"], "base_test": base_test, "base_all": base_all,
        "p_perm": p_perm, "n_perm": N_PERM, "fired_needed": fired_needed,
        "passed_70": passed, "status": status,
        "best_test_rule_descriptive": {"rule": best_test_desc[0], "desc": best_test_desc[1],
                                       "precision": best_test_desc[2]["precision"],
                                       "coverage": best_test_desc[2]["coverage"],
                                       "fired": best_test_desc[2]["fired"]},
    }
    with open(os.path.join(ROOT, "code", "results.json"), "w", encoding="utf-8") as fh:
        json.dump(results, fh, ensure_ascii=False, indent=2)

    # --- CHAM_DIEM.md / TY_LE.md ---
    with open(os.path.join(ROOT, "CHAM_DIEM.md"), "w", encoding="utf-8") as fh:
        fh.write("# J0146 — Chấm điểm test (một lần, sau khóa luật)\n\n")
        fh.write(f"- Mẫu: n={n} (giàu lớn={cnt_label.get(1,0)}, đối chứng={cnt_label.get(0,0)}); "
                 f"train={len(train)} (giàu {cnt_split_label.get(('train',1),0)}/"
                 f"đối chứng {cnt_split_label.get(('train',0),0)}), "
                 f"test={len(test)} (giàu {cnt_split_label.get(('test',1),0)}/"
                 f"đối chứng {cnt_split_label.get(('test',0),0)}).\n")
        fh.write(f"- Rodden: {dict(cnt_rodden)}.\n")
        fh.write(f"- Luật khóa {b_id} `{b_desc}`: train precision {fmt_pct(b_train_m['precision'])} "
                 f"({b_train_m['tp']}/{b_train_m['fired']}), coverage {fmt_pct(b_train_m['coverage'])}.\n")
        fh.write(f"- **Test: precision {fmt_pct(test_m['precision'])} ({test_m['tp']}/{test_m['fired']}), "
                 f"coverage {fmt_pct(test_m['coverage'])}, Wilson 95% "
                 f"[{fmt_pct(test_m['wilson'][0])}, {fmt_pct(test_m['wilson'][1])}], "
                 f"nền lớp đa số test {fmt_pct(base_test)}, p hoán vị {p_perm:.4f} "
                 f"({N_PERM} lần, lặp lại chọn luật trên train mỗi lần).**\n")
        fh.write(f"- Tiêu chí ≥70%: precision ≥70%, cận dưới Wilson > nền, p<0,05, "
                 f"fired test ≥ {fired_needed} (=max(20% n_test, 10)). Kết luận: **{verdict}**.\n")
        fh.write(f"- Luật precision test cao nhất (chỉ mô tả, không phải luật khóa): "
                 f"{best_test_desc[0]} `{best_test_desc[1]}` precision "
                 f"{fmt_pct(best_test_desc[2]['precision'])} "
                 f"({best_test_desc[2]['tp']}/{best_test_desc[2]['fired']}), "
                 f"coverage {fmt_pct(best_test_desc[2]['coverage'])}.\n")
        fh.write("- Số luật đã thử: 20. Không sửa luật sau khi thấy test.\n")
    with open(os.path.join(ROOT, "TY_LE.md"), "w", encoding="utf-8") as fh:
        fh.write("# J0146 — Tỷ lệ mọi luật trên test + đường cong precision–coverage\n\n")
        fh.write(f"Nền lớp đa số: toàn mẫu {fmt_pct(base_all)}, test {fmt_pct(base_test)}. "
                 "Bảng dưới là mô tả sau khóa; chỉ luật khóa mới là kiểm chứng chính.\n\n")
        fh.write("| Luật | Điều kiện | fired test | TP | precision test | coverage test | Wilson 95% |\n")
        fh.write("|---|---|---:|---:|---:|---:|---|\n")
        for rid, desc, m in all_rule_test:
            mark = " **(khóa)**" if rid == b_id else ""
            fh.write(f"| {rid}{mark} | `{desc}` | {m['fired']} | {m['tp']} | "
                     f"{fmt_pct(m['precision'])} | {fmt_pct(m['coverage'])} | "
                     f"[{fmt_pct(m['wilson'][0])}, {fmt_pct(m['wilson'][1])}] |\n")
        fh.write("\n## Đường cong precision–coverage theo diem_giau (test)\n\n")
        fh.write("| Ngưỡng diem_giau ≥ | fired | TP | precision | coverage |\n|---:|---:|---:|---:|---:|\n")
        for k, m in curve:
            fh.write(f"| {k} | {m['fired']} | {m['tp']} | {fmt_pct(m['precision'])} | {fmt_pct(m['coverage'])} |\n")
        fh.write(f"\nLuật một đặc trưng đơn để so: R02 tai_kho_co, R05 che_sach, R13 tai_count>=2 "
                 f"(xem bảng trên). p hoán vị của quy trình chọn luật: {p_perm:.4f}.\n")

    # --- Các file báo cáo còn lại ---
    with open(os.path.join(ROOT, "KHOANG_TRONG.md"), "w", encoding="utf-8") as fh:
        fh.write("# J0146 — Khoảng trống và giới hạn\n\n")
        fh.write(f"- Trạng thái: **{status}**. n={n}, giàu lớn={cnt_label.get(1,0)}, "
                 f"đối chứng={cnt_label.get(0,0)}; mục tiêu n≥80, mỗi lớp ≥35, AA/A.\n")
        fh.write(f"- Phân bố Rodden: {dict(cnt_rodden)}. Hạng B/C/DD/X bị loại khỏi phân tích chính.\n")
        for line in SEARCH_NOTES:
            fh.write(f"- {line}\n")
        fh.write("- Giờ sinh lấy giờ đồng hồ địa phương trong nguồn; không hiệu chỉnh giờ mặt trời thật, "
                 "không đổi ngày lúc 23:00, tiết khí xấp xỉ cố định theo code J0127. Ca sinh sát "
                 "ranh tiết/giờ có thể lệch trụ tháng/giờ so với lịch thực chính xác.\n")
        fh.write("- Đếm thập thần chỉ dùng hành chính của chi, không tàng can; Tài Khố/chế/chủ-tân "
                 "là định nghĩa vận hành rút gọn trong đăng ký, không phải toàn bộ luận Manh Phái.\n")
        fh.write("- Mẫu người công khai có giờ sinh AA/A không phải mẫu dân số; lớp đối chứng "
                 "“không giàu lớn” dựa vắng mặt bằng chứng giàu lớn/sở hữu lớn trong nguồn công khai, "
                 "không phải đo tài sản trực tiếp cho mọi ca. Thiên lệch chọn mẫu theo độ nổi tiếng còn nguyên.\n")
        fh.write("- Chia hash 50/50 không ép cân bằng tuyệt đối; số train/test theo lớp báo cáo thật ở CHAM_DIEM.md.\n")
    with open(os.path.join(ROOT, "THONG_TIN_NGUON.md"), "w", encoding="utf-8") as fh:
        fh.write("# J0146 — Thông tin nguồn\n\n")
        fh.write("Nguồn sinh: Astro-Databank (trực tiếp hoặc trang công khai ghi rõ dữ kiện "
                 "Astro-Databank + hạng Rodden, URL nguyên văn trong MAU.csv cột url_nguon_sinh). "
                 "Nguồn nhãn: Wikipedia/Wikidata/danh sách tài sản công khai trong cột url_nguon_nhan "
                 "khi thu thập được; ca ghi “chưa có URL nhãn riêng” nghĩa là nhãn xếp theo nghề/"
                 "vai trò công khai đã biết nhưng chưa kèm URL nhãn riêng trong lượt thu thập này — "
                 "đây là giới hạn, không phải bằng chứng độc lập.\n\n")
        fh.write(f"Tổng ca: {n}. Ca có URL nhãn riêng: "
                 f"{sum(1 for r in rows if r.get('url_nguon_nhan') and 'chưa có' not in r['url_nguon_nhan'])}.\n")
        for line in SEARCH_NOTES:
            fh.write(f"- {line}\n")
    with open(os.path.join(ROOT, "TU_KIEM.md"), "w", encoding="utf-8") as fh:
        fh.write("# J0146 — Tự kiểm\n\n")
        fh.write("- Chạy lại: `python3 code/run_all.py` rồi `python3 code/verify.py`.\n")
        fh.write("- verify.py kiểm: MAU/DAC_TRUNG/DU_DOAN_TEST không rỗng, số dòng khớp n/test, "
                 "split khớp luật hash, precision/coverage/Wilson tính lại từ DU_DOAN_TEST + MAU khớp "
                 "results.json, hash manifest khớp file trên đĩa (trừ MANIFEST.json tự thân), "
                 "SUMMARY chứa các số chính.\n")
        fh.write("- Kết quả verify ghi ở cuối báo cáo parent; script in PASS/FAIL từng mục.\n")
    with open(os.path.join(ROOT, "SUMMARY.md"), "w", encoding="utf-8") as fh:
        fh.write("# J0146 — SUMMARY\n\n")
        fh.write(f"- Kiểm Manh Phái (Tài Khố, chế Quan Sát, chủ/tân) phân biệt giàu lớn/doanh nhân "
                 f"với đối chứng không giàu lớn, mẫu AA/A n={n} "
                 f"(giàu {cnt_label.get(1,0)}, đối chứng {cnt_label.get(0,0)}), trạng thái {status}.\n")
        fh.write(f"- Train {len(train)} / test {len(test)} theo hash seed {SEED}; Rodden {dict(cnt_rodden)}.\n")
        fh.write(f"- Luật khóa trên train: {b_id} `{b_desc}` "
                 f"(train precision {fmt_pct(b_train_m['precision'])}, coverage {fmt_pct(b_train_m['coverage'])}).\n")
        fh.write(f"- Test một lần: precision {fmt_pct(test_m['precision'])} ({test_m['tp']}/{test_m['fired']}), "
                 f"coverage {fmt_pct(test_m['coverage'])}, Wilson [{fmt_pct(test_m['wilson'][0])}, "
                 f"{fmt_pct(test_m['wilson'][1])}], nền {fmt_pct(base_test)}, p hoán vị {p_perm:.4f}.\n")
        fh.write(f"- Đạt ≥70% theo tiêu chí C: **{verdict}** (cần fired test ≥ {fired_needed}).\n")
        fh.write(f"- Precision test mô tả cao nhất trong 20 luật: {best_test_desc[0]} "
                 f"{fmt_pct(best_test_desc[2]['precision'])}, coverage {fmt_pct(best_test_desc[2]['coverage'])} "
                 "(không phải luật khóa, không dùng kết luận).\n")
        fh.write("- Giới hạn chính: xem KHOANG_TRONG.md (mẫu công khai AA/A, giờ đồng hồ, "
                 "đặc trưng vận hành rút gọn, nhãn đối chứng gián tiếp).\n")
    with open(os.path.join(ROOT, "INDEX.md"), "w", encoding="utf-8") as fh:
        fh.write("# J0146 — INDEX\n\n")
        for name in ["DANG_KY_TRUOC.md", "TIEU_CHI_XEP_LOP.md", "LUAT_KHOA.md",
                     "DU_DOAN_TEST.csv", "MAU.csv", "DAC_TRUNG.csv", "CHAM_DIEM.md",
                     "TY_LE.md", "KHOANG_TRONG.md", "TU_KIEM.md", "THONG_TIN_NGUON.md",
                     "SUMMARY.md", "NOTES.md", "MANIFEST.json", "code/features.py",
                     "code/sample_data.py", "code/run_all.py", "code/verify.py", "code/make_manifest.py",
                     "code/results.json"]:
            fh.write(f"- `{name}`\n")
        fh.write(f"\nKết quả chính: luật khóa {b_id}, test precision {fmt_pct(test_m['precision'])}, "
                 f"coverage {fmt_pct(test_m['coverage'])}, p={p_perm:.4f}, {verdict} ≥70%, status {status}.\n")
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
