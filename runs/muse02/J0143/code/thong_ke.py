#!/usr/bin/env python3
"""J0143 — thống kê kiểm chứng khẳng định U2 theo đăng ký mục 6.

Đầu vào (thư mục làm việc):
- charts.json: mẫu + lá số (ma_ca, khung, gioi, ngay_sinh, variant_charts)
- predictions.json: {ma: {"U2": {cua_so, dai_van_chon, co_che},
  "groups": {"g1"/"g2"/"g3": {"U2": {...}, "U4": {...}}},
  "U4": {...}, "algo": {cua_so, dai_van_chon, co_che, G, scored},
  variants: {ma_bien_the: {"U2": {...}}}}}
- facts.json: {ma: {"tuoi_mat": int, "bien_co": [{"nam","tuoi","loai","co","mo_ta","url"}],
  "tuoi_dinh": int|None, "tuoi_dinh_alt": int|None}}
  loai ∈ benh/mat_vi_tri/mat_than/tu_toi/tai_san/tu_vong; co ∈ chinh/phu.
- pooled_old.json: {"windows": {ma: [a,b]}, "events_chinh": {ma: [tuoi]},
  "events_phu": {ma: [tuoi]}} — J0117+J0132 đã phân loại lại theo danh mục
  chặt 2.1 từ SU_KIEN.csv đã nộp (code/phan_loai_lai.py).

Phương pháp (mục 6.1): nền chéo = trung bình trúng của cửa sổ i trên tiểu
sử j (i≠j); hoán vị xáo trộn gán cửa sổ↔tiểu sử 1000 lần seed 20261220,
p = (số lần ≥ quan sát + 1)/1001, kiểm tra phân vị 95% bằng chạy lại đúng
seed; báo thêm p 100000 lần cùng seed. Vùng kết luận mục 6.2 tính bằng mã.
"""
import json, math, random, statistics, sys

SEED = 20261220
NPERM = 1000
NPERM_HI = 100000


def hit_matrix(windows, evmap, mas):
    """H[i][j] = 1 nếu cửa sổ của i trúng trên sự kiện của j."""
    H = []
    for i in mas:
        a, b = windows[i]
        H.append([1 if any(a <= e <= b for e in evmap[j]) else 0 for j in mas])
    return H


def analyse(windows, evmap, mas, label, hi=False):
    H = hit_matrix(windows, evmap, mas)
    n = len(mas)
    obs_hits = sum(H[k][k] for k in range(n))
    obs = obs_hits / n
    cb = (sum(sum(row) for row in H) - obs_hits) / (n * (n - 1))
    rng = random.Random(SEED)
    rates = []
    idx = list(range(n))
    for _ in range(NPERM):
        rng.shuffle(idx)
        rates.append(sum(H[idx[k]][k] for k in range(n)) / n)
    p = (sum(1 for r in rates if r >= obs) + 1) / (NPERM + 1)
    s = sorted(rates)
    p95 = s[int(0.95 * len(s)) - 1]
    rng2 = random.Random(SEED)
    rates2 = []
    idx = list(range(n))
    for _ in range(NPERM):
        rng2.shuffle(idx)
        rates2.append(sum(H[idx[k]][k] for k in range(n)) / n)
    assert sorted(rates2)[int(0.95 * len(rates2)) - 1] == p95, f"p95 rerun mismatch {label}"
    out = {"label": label, "n_hit": obs_hits, "n": n, "rate": obs, "cross_base": cb,
           "gap_pts": (obs - cb) * 100, "p": p, "perm_mean": statistics.mean(rates), "p95": p95}
    if hi:
        rng3 = random.Random(SEED)
        cnt = 0
        for _ in range(NPERM_HI):
            rng3.shuffle(idx)
            if sum(H[idx[k]][k] for k in range(n)) / n >= obs:
                cnt += 1
        out["p_hi"] = (cnt + 1) / (NPERM_HI + 1)
    print(f"{label}: {obs_hits}/{n} = {obs:.4f} | nền chéo {cb:.4f} | chênh {out['gap_pts']:+.1f}đ | p={p:.4f}" + (f" p100k={out['p_hi']:.4f}" if hi else ""))
    return out


def wilson(k, n, z=1.959964):
    if n == 0:
        return (0.0, 0.0)
    ph = k / n
    den = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / den
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


def main(workdir):
    charts = json.load(open(f"{workdir}/charts.json", encoding="utf-8"))
    preds = json.load(open(f"{workdir}/predictions.json", encoding="utf-8"))
    facts = json.load(open(f"{workdir}/facts.json", encoding="utf-8"))
    MAS = [c["ma_ca"] for c in charts]
    meta = {c["ma_ca"]: c for c in charts}
    R = {}

    def evs(ma, co=None, loai=None):
        out = []
        for e in facts[ma]["bien_co"]:
            if co and e["co"] != co:
                continue
            if loai and e["loai"] not in loai:
                continue
            out.append(e["tuoi"])
        return out

    cons = {ma: preds[ma]["U2"]["cua_so"] for ma in MAS}
    ev_chinh = {ma: evs(ma, co="chinh") for ma in MAS}
    ev_phu = {ma: evs(ma, co="phu") for ma in MAS}
    ev_all = {ma: evs(ma) for ma in MAS}

    # --- Tiêu chí chính ---
    R["primary"] = analyse(cons, ev_chinh, MAS, "U2 chính × danh mục chặt (TIÊU CHÍ CHÍNH)", hi=True)
    lo, hi_ = wilson(R["primary"]["n_hit"], R["primary"]["n"])
    R["primary"]["wilson95"] = [lo, hi_]
    print(f"  Wilson 95% tỷ lệ trúng chính: [{lo:.4f}, {hi_:.4f}]")

    # độ bền đăng ký trước: dịch ±2 năm; hướng dương theo khung
    R["shift_m2"] = analyse({ma: [cons[ma][0] - 2, cons[ma][1] - 2] for ma in MAS}, ev_chinh, MAS, "Dịch cửa sổ −2 năm")
    R["shift_p2"] = analyse({ma: [cons[ma][0] + 2, cons[ma][1] + 2] for ma in MAS}, ev_chinh, MAS, "Dịch cửa sổ +2 năm")
    frames = sorted({meta[ma]["khung"] for ma in MAS})
    R["by_frame"] = {}
    for fr in frames:
        sub = [ma for ma in MAS if meta[ma]["khung"] == fr]
        R["by_frame"][fr] = analyse({ma: cons[ma] for ma in sub}, {ma: ev_chinh[ma] for ma in sub}, sub, f"Khung {fr}")
    frame_positive = any(R["by_frame"][fr]["rate"] > R["by_frame"][fr]["cross_base"] for fr in frames)
    shifts_ok = not (R["shift_m2"]["p"] >= 0.05 and R["shift_p2"]["p"] >= 0.05)
    p, gap = R["primary"]["p"], R["primary"]["gap_pts"]
    if p < 0.05 and R["primary"]["rate"] > R["primary"]["cross_base"] and shifts_ok and frame_positive:
        zone = "DAT"
    elif p < 0.05 and R["primary"]["rate"] > R["primary"]["cross_base"]:
        zone = "DAT_TIEU_CHI_CHINH_NHUNG_DO_BEN_KHONG_DAT"
    elif 0.05 <= p < 0.10 and gap >= 8:
        zone = "VUNG_XAM"
    else:
        zone = "KHONG_DAT"
    R["zone"] = zone
    R["robustness"] = {"shifts_ok": shifts_ok, "frame_positive": frame_positive,
                       "shift_m2_p": R["shift_m2"]["p"], "shift_p2_p": R["shift_p2"]["p"]}
    print(f"VÙNG KẾT LUẬN (mục 6.2): {zone} | dịch ±2 không lật cả hai chiều: {shifts_ok} | ≥1 khung hướng dương: {frame_positive}")

    # người không có biến cố chính định năm được
    R["no_primary_event"] = {fr: sum(1 for ma in MAS if meta[ma]["khung"] == fr and not ev_chinh[ma]) for fr in frames}
    R["no_primary_event"]["total"] = sum(1 for ma in MAS if not ev_chinh[ma])
    print("Không có biến cố chính định năm được:", R["no_primary_event"])

    # --- Phân tích phụ đăng ký trước (6.3) ---
    algo = {ma: preds[ma]["algo"]["cua_so"] for ma in MAS}
    R["algo"] = analyse(algo, ev_chinh, MAS, "Cửa sổ phụ thuật toán × danh mục chặt", hi=True)
    R["secondary_cat"] = analyse(cons, ev_phu, MAS, "Cửa sổ chính × danh mục phụ")
    R["all_cat"] = analyse(cons, ev_all, MAS, "Cửa sổ chính × chính+phụ (tham khảo)")
    R["by_type"] = {}
    for loai in ("benh", "mat_vi_tri", "mat_than", "tu_toi", "tai_san", "tu_vong"):
        evm = {ma: evs(ma, loai={loai}) for ma in MAS}
        if sum(len(v) for v in evm.values()) == 0:
            print(f"Loại {loai}: không có biến cố")
            continue
        R["by_type"][loai] = analyse(cons, evm, MAS, f"Tách loại {loai} (p thô)")
    # đối chứng âm U4: trúng khi tuổi đỉnh nghề thuộc cửa sổ U4
    u4w = {ma: preds[ma]["U4"]["cua_so"] for ma in MAS}

    def age_of(v):
        if v is None:
            return None
        return v["tuoi"] if isinstance(v, dict) else v

    for key, lab in (("tuoi_dinh", "U4 đối chứng âm (đỉnh nghề)"), ("tuoi_dinh_alt", "U4 mốc đỉnh thay thế")):
        evm = {ma: ([age_of(facts[ma][key])] if age_of(facts[ma].get(key)) is not None else []) for ma in MAS}
        sub = [ma for ma in MAS if evm[ma]]
        R[key] = analyse({ma: u4w[ma] for ma in sub}, {ma: evm[ma] for ma in sub}, sub, lab)
    # phân tầng
    R["by_sex"] = {}
    for sx in ("nu", "nam"):
        sub = [ma for ma in MAS if meta[ma]["gioi"] == sx]
        if sub:
            R["by_sex"][sx] = analyse({ma: cons[ma] for ma in sub}, {ma: ev_chinh[ma] for ma in sub}, sub, f"Giới {sx}")
    R["by_birth_band"] = {}
    for lab, lo_y, hi_y in (("1850-1899", 1850, 1899), ("1900-1949", 1900, 1949), ("1950+", 1950, 2100)):
        sub = [ma for ma in MAS if lo_y <= int(meta[ma]["ngay_sinh"][:4]) <= hi_y]
        if sub:
            R["by_birth_band"][lab] = analyse({ma: cons[ma] for ma in sub}, {ma: ev_chinh[ma] for ma in sub}, sub, f"Sinh {lab}")
    R["by_group"] = {}
    for g in ("g1", "g2", "g3"):
        w = {ma: preds[ma]["groups"][g]["U2"]["cua_so"] for ma in MAS}
        R["by_group"][g] = analyse(w, ev_chinh, MAS, f"Nhóm luận {g}")
    R["leave_one_frame_out"] = {}
    for fr in frames:
        sub = [ma for ma in MAS if meta[ma]["khung"] != fr]
        R["leave_one_frame_out"][fr] = analyse({ma: cons[ma] for ma in sub}, {ma: ev_chinh[ma] for ma in sub}, sub, f"Loại khung {fr}")
    # biến thể ngày sinh
    var_people = [c for c in charts if c.get("variant_charts")]
    if var_people:
        main_hits = var_hits = var_n = 0
        for c in var_people:
            ma = c["ma_ca"]
            main_hits += 1 if any(cons[ma][0] <= e <= cons[ma][1] for e in ev_chinh[ma]) else 0
            for v in c["variant_charts"]:
                vw = preds["variants"][v["ma_ca"]]["U2"]["cua_so"]
                var_hits += 1 if any(vw[0] <= e <= vw[1] for e in ev_chinh[ma]) else 0
                var_n += 1
        R["variants"] = {"persons": len(var_people), "main_hits": main_hits, "variant_hits": var_hits, "variant_n": var_n}
        print(f"Biến thể ngày sinh: lá số chính trúng {main_hits}/{len(var_people)} người; lá số biến thể trúng {var_hits}/{var_n}")

    # --- Gộp ba mẫu (6.3 mục 7) ---
    old = json.load(open(f"{workdir}/pooled_old.json", encoding="utf-8"))
    pw = {**{f"OLD-{m}": w for m, w in old["windows"].items()}, **cons}
    pe = {**{f"OLD-{m}": e for m, e in old["events_chinh"].items()}, **ev_chinh}
    R["pooled_3samples"] = analyse(pw, pe, list(pw), "GỘP BA MẪU (J0117+J0132 phân loại lại chặt + J0143)", hi=True)
    R["pooled_old_only"] = analyse(old["windows"], old["events_chinh"], list(old["windows"]), "J0117+J0132 phân loại lại chặt (tham khảo)")

    json.dump(R, open(f"{workdir}/stats_output.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("stats_output.json written; zone =", zone)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
