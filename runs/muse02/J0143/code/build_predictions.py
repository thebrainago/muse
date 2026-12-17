#!/usr/bin/env python3
"""J0143 — dựng cửa sổ chính thức (trung vị ba nhóm) + NHAN_DINH_TRUOC.csv.

Đọc predict_g1/g2/g3.csv + algo_results.json + charts.json. Trung vị tuổi
đầu/tuổi cuối của ba nhóm; bề rộng > 9 thì rút tuổi cuối về tuổi đầu + 9
(mục 4.1). Đại vận chính thức = vận chứa trung điểm cửa sổ. Cơ chế chính
thức = cơ chế của nhóm có cửa sổ gần trung vị nhất (khoảng cách
|Δđầu| + |Δcuối|, hòa thì nhóm số nhỏ hơn). Đầu ra: predictions.json cho
thong_ke.py và NHAN_DINH_TRUOC.csv (ma_ca, loai, cua_so_tuoi, dai_van_chon,
co_che, phieu_g, bang_diem_van) — dòng thuật toán kèm phiếu G + bảng điểm.
"""
import csv, json, statistics, pathlib

WORK = pathlib.Path("/home/hatch/workspace/muse02/j0143/work")


def load_group(n):
    out = {}
    for r in csv.DictReader(open(WORK / f"predict_g{n}.csv", encoding="utf-8")):
        a, b = map(int, r["cua_so_tuoi"].split("-"))
        out[(r["ma_ca"], r["loai"])] = {"cua_so": [a, b], "dai_van_chon": r["dai_van_chon"], "co_che": r["co_che"]}
    return out


def median_window(wins):
    a = int(statistics.median([w[0] for w in wins]))
    b = int(statistics.median([w[1] for w in wins]))
    if b - a > 9:
        b = a + 9
    return [a, b]


def van_of_midpoint(window, dai_van):
    mid = (window[0] + window[1]) / 2
    for c, z, a, b in dai_van:
        if a <= mid <= b:
            return f"{c} {z}"
    # midpoint rơi vào khe giữa hai vận (không xảy ra với vận liên tục): lấy vận gần nhất
    best = min(dai_van, key=lambda v: min(abs(mid - v[2]), abs(mid - v[3])))
    return f"{best[0]} {best[1]}"


def main():
    charts = json.load(open(WORK / "charts.json", encoding="utf-8"))
    algo = json.load(open(WORK / "algo_results.json", encoding="utf-8"))
    groups = {f"g{n}": load_group(n) for n in (1, 2, 3)}
    chart_by_ma = {}
    for c in charts:
        chart_by_ma[c["ma_ca"]] = c["chart"]
        for v in c["variant_charts"]:
            chart_by_ma[v["ma_ca"]] = v["chart"]
    preds = {}
    rows = []
    for ma in sorted(chart_by_ma, key=lambda k: (int("".join(ch for ch in k if ch.isdigit())), k)):
        entry = {"groups": {}}
        for loai in ("U2", "U4"):
            wins = []
            for gname, g in groups.items():
                w = g[(ma, loai)]
                wins.append(w["cua_so"])
                entry["groups"].setdefault(gname, {})[loai] = w
            med = median_window(wins)
            dists = [abs(w[0] - med[0]) + abs(w[1] - med[1]) for w in wins]
            best_g = f"g{dists.index(min(dists)) + 1}"
            mech = groups[best_g][(ma, loai)]["co_che"]
            van = van_of_midpoint(med, chart_by_ma[ma]["dai_van"])
            entry[loai] = {"cua_so": med, "dai_van_chon": van, "co_che": mech, "nhom_gan_trung_vi": best_g}
            loai_label = "U2" if loai == "U2" else "U4"
            rows.append([ma, loai_label, f"{med[0]}-{med[1]}", van, mech, "", ""])
        a = algo[ma]
        g = a["G"]
        phieu_g = "; ".join(g["relations"]) + " | G: " + ",".join(g["g_branches"])
        bang_diem = " | ".join(f"{v['can']} {v['chi']} {v['start']}-{v['end']}: A={v['A']} R={v['R']} ròng={v['net']} ({','.join(v['codes'])})" for v in a["scored"])
        entry["algo"] = {"cua_so": a["cua_so"], "dai_van_chon": a["dai_van_chon"],
                         "co_che": f"{a['quy_tac']}: {a['segment']}; mã kích hoạt {','.join(a['codes'])}"}
        rows.append([ma, "U2_phu_thuat_toan", f"{a['cua_so'][0]}-{a['cua_so'][1]}", a["dai_van_chon"],
                     entry["algo"]["co_che"], phieu_g, bang_diem])
        if not ma[-1].isdigit():  # lá số biến thể (hậu tố b/c)
            preds.setdefault("variants", {})[ma] = entry
        else:
            preds[ma] = entry
    json.dump(preds, open(WORK / "predictions.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(WORK / "NHAN_DINH_TRUOC.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ma_ca", "loai", "cua_so_tuoi", "dai_van_chon", "co_che", "phieu_g", "bang_diem_van"])
        w.writerows(rows)
    # kiểm tra
    assert len(rows) == 137 * 3, len(rows)
    for ma, loai, cs, van, mech, *_ in rows:
        a, b = map(int, cs.split("-"))
        assert b - a <= 9, (ma, loai, cs)
        if loai == "U2":
            assert a < 75, (ma, loai, cs)
        # U2_phu_thuat_toan: thuật toán đóng băng J0140 ràng buộc tuổi đầu VẬN < 75;
        # đoạn nửa sau của vận bắt đầu 70–74 có thể cho tuổi đầu cửa sổ ≥ 75 — giữ nguyên đầu ra đóng băng.
    print(f"predictions ok: {len(rows)} rows; main charts {sum(1 for k in preds if k != 'variants')}; variants {len(preds.get('variants', {}))}")


if __name__ == "__main__":
    main()
