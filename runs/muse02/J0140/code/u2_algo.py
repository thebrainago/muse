#!/usr/bin/env python3
"""J0140 — thuật toán đơn lẻ chọn cửa sổ U2 (Manh Phái).

Biến quy tắc chọn cửa sổ U2 đã đóng băng ở J0117/J0132 (quy tắc 6/7 của
J0009) thành một thủ tục chấm điểm xác định: đầu vào là lá số (trụ năm/
tháng/ngày[/giờ]) và dãy đại vận; đầu ra là một cửa sổ tuổi U2 kèm bảng
điểm từng vận và phiếu G. Cùng một lá số phải cho cùng một cửa sổ ở mọi
lần chạy. Trọng số A1–A8/R1–R7 đóng băng trong đăng ký J0140; sửa trọng
số sau khi xem kết cục bị cấm.

Chạy thử đối chiếu J0132 (chỉ dữ kiện sinh, không xem kết cục):
  python3 code/u2_algo.py --test-j0132 NHAN_VAT.csv NHAN_DINH_TRUOC.csv
"""
import argparse, csv, json

CAN = ["Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ", "Canh", "Tân", "Nhâm", "Quý"]
CHI = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi", "Thân", "Dậu", "Tuất", "Hợi"]
CAN_EL = {"Giáp": "Mộc", "Ất": "Mộc", "Bính": "Hỏa", "Đinh": "Hỏa", "Mậu": "Thổ",
          "Kỷ": "Thổ", "Canh": "Kim", "Tân": "Kim", "Nhâm": "Thủy", "Quý": "Thủy"}
CHI_EL = {"Tý": "Thủy", "Sửu": "Thổ", "Dần": "Mộc", "Mão": "Mộc", "Thìn": "Thổ",
          "Tỵ": "Hỏa", "Ngọ": "Hỏa", "Mùi": "Thổ", "Thân": "Kim", "Dậu": "Kim",
          "Tuất": "Thổ", "Hợi": "Thủy"}
TANG_CAN = {"Tý": ["Quý"], "Sửu": ["Kỷ", "Quý", "Tân"], "Dần": ["Giáp", "Bính", "Mậu"],
            "Mão": ["Ất"], "Thìn": ["Mậu", "Ất", "Quý"], "Tỵ": ["Bính", "Mậu", "Canh"],
            "Ngọ": ["Đinh", "Kỷ"], "Mùi": ["Kỷ", "Đinh", "Ất"], "Thân": ["Canh", "Nhâm", "Mậu"],
            "Dậu": ["Tân"], "Tuất": ["Mậu", "Tân", "Đinh"], "Hợi": ["Nhâm", "Giáp"]}
SINH = {"Mộc": "Hỏa", "Hỏa": "Thổ", "Thổ": "Kim", "Kim": "Thủy", "Thủy": "Mộc"}
KHAC = {"Mộc": "Thổ", "Thổ": "Thủy", "Thủy": "Hỏa", "Hỏa": "Kim", "Kim": "Mộc"}
XUNG = [("Tý", "Ngọ"), ("Sửu", "Mùi"), ("Dần", "Thân"), ("Mão", "Dậu"), ("Thìn", "Tuất"), ("Tỵ", "Hợi")]
HAI = [("Tý", "Mùi"), ("Sửu", "Ngọ"), ("Dần", "Tỵ"), ("Mão", "Thìn"), ("Thân", "Hợi"), ("Dậu", "Tuất")]
PHA = [("Tý", "Dậu"), ("Sửu", "Thìn"), ("Dần", "Hợi"), ("Mão", "Ngọ"), ("Tỵ", "Thân"), ("Mùi", "Tuất")]
HINH = [("Dần", "Tỵ"), ("Tỵ", "Thân"), ("Dần", "Thân"), ("Sửu", "Tuất"), ("Tuất", "Mùi"),
        ("Sửu", "Mùi"), ("Tý", "Mão")]
TU_HINH = {"Thìn", "Ngọ", "Dậu", "Hợi"}
LUC_HOP = [("Tý", "Sửu"), ("Dần", "Hợi"), ("Mão", "Tuất"), ("Thìn", "Dậu"), ("Tỵ", "Thân"), ("Ngọ", "Mùi")]
TAM_HOP = {"Thủy": ("Thân", "Tý", "Thìn"), "Mộc": ("Hợi", "Mão", "Mùi"),
           "Hỏa": ("Dần", "Ngọ", "Tuất"), "Kim": ("Tỵ", "Dậu", "Sửu")}
TAM_HOI = {"Thủy": ("Hợi", "Tý", "Sửu"), "Mộc": ("Dần", "Mão", "Thìn"),
           "Hỏa": ("Tỵ", "Ngọ", "Mùi"), "Kim": ("Thân", "Dậu", "Tuất")}
LOC = {"Giáp": "Dần", "Ất": "Mão", "Bính": "Tỵ", "Đinh": "Ngọ", "Mậu": "Tỵ",
       "Kỷ": "Ngọ", "Canh": "Thân", "Tân": "Dậu", "Nhâm": "Hợi", "Quý": "Tý"}
TRUONG_SINH_START = {"Giáp": "Hợi", "Ất": "Ngọ", "Bính": "Dần", "Đinh": "Dậu", "Mậu": "Dần",
                     "Kỷ": "Dậu", "Canh": "Tỵ", "Tân": "Tý", "Nhâm": "Thân", "Quý": "Mão"}
STAGES = ["Trường sinh", "Mộc dục", "Quan đới", "Lâm quan", "Đế vượng", "Suy",
          "Bệnh", "Tử", "Mộ", "Tuyệt", "Thai", "Dưỡng"]
DUONG_CAN = {"Giáp", "Bính", "Mậu", "Canh", "Nhâm"}


def stage_of(day_stem, branch):
    start = CHI.index(TRUONG_SINH_START[day_stem])
    idx = CHI.index(branch)
    step = (idx - start) % 12 if day_stem in DUONG_CAN else (start - idx) % 12
    return STAGES[step]


def pair_in(pairs, a, b):
    return any({a, b} == set(p) for p in pairs)


def dang_of_element(el, dm_el):
    if el == dm_el: return "tỷ kiếp"
    if SINH[el] == dm_el: return "ấn"
    if SINH[dm_el] == el: return "thực thương"
    if KHAC[dm_el] == el: return "tài"
    return "quan sát"


def party_roots(pillars, dm_el):
    """Căn từng đảng: {'thau': số can thấu, 'chi': [chi căn]} theo đảng."""
    stems = [c for c, _ in pillars]
    branches = [z for _, z in pillars]
    out = {}
    for dang in ("ấn", "tỷ kiếp", "thực thương", "tài", "quan sát"):
        thau = sum(1 for c in stems if dang_of_element(CAN_EL[c], dm_el) == dang)
        chi_can = [z for z in branches
                   if any(dang_of_element(CAN_EL[s], dm_el) == dang for s in TANG_CAN[z])]
        out[dang] = {"thau": thau, "chi": chi_can, "tong": thau + len(chi_can)}
    return out


def party_element(dang, dm_el):
    for el in ("Mộc", "Hỏa", "Thổ", "Kim", "Thủy"):
        if dang_of_element(el, dm_el) == dang: return el


def hop_count(branches, el):
    """Số chi phân biệt trong lá số thuộc tam hợp/tam hội của hành el (lấy max hai hệ)."""
    present = set(branches)
    return max(sum(1 for z in present if z in TAM_HOP.get(el, ())),
               sum(1 for z in present if z in TAM_HOI.get(el, ())))


def party_formed(dang, roots, branches, dm_el):
    el = party_element(dang, dm_el)
    return roots[dang]["tong"] >= 2 or hop_count(branches, el) >= 2


def build_G(pillars):
    """Phiếu G: tập chi căn giữ trạng thái làm công + đảng chính + đảng tặc."""
    dm = pillars[2][0]; dm_el = CAN_EL[dm]
    branches = [z for _, z in pillars]
    roots = party_roots(pillars, dm_el)
    quan_sat_el = party_element("quan sát", dm_el)
    relations = []
    if roots["thực thương"]["tong"] >= 1 and roots["quan sát"]["tong"] >= 1 \
            and hop_count(branches, quan_sat_el) < 3:
        relations.append(("thực thương chế quan sát", ["thực thương", "quan sát"]))
    if roots["quan sát"]["tong"] >= 1 and roots["ấn"]["tong"] >= 1:
        relations.append(("quan ấn tương sinh", ["quan sát", "ấn"]))
    if roots["thực thương"]["tong"] >= 1 and roots["tài"]["tong"] >= 1:
        relations.append(("thực thương sinh tài", ["thực thương", "tài"]))
    if party_formed("tài", roots, branches, dm_el) and \
            (roots["thực thương"]["tong"] >= 1 or roots["ấn"]["tong"] >= 1 or roots["tỷ kiếp"]["tong"] >= 1):
        relations.append(("tài đảng thành thế được chế/gánh", ["tài"]))
    if party_formed("ấn", roots, branches, dm_el) or party_formed("tỷ kiếp", roots, branches, dm_el) \
            or LOC[dm] in branches or stage_of(dm, branches[2]) in ("Đế vượng", "Trường sinh"):
        relations.append(("ấn/tỷ kiếp sinh thân thành thế", ["ấn", "tỷ kiếp"]))
    for dang in ("ấn", "tỷ kiếp", "thực thương", "tài", "quan sát"):
        if roots[dang]["tong"] >= 1 and any(
                pair_in(LUC_HOP, z, w) or (z in TAM_HOP.get(party_element(dang, dm_el), ())
                and w in TAM_HOP.get(party_element(dang, dm_el), ()))
                for z in roots[dang]["chi"] for w in branches if w != z):
            relations.append((f"hợp giữ đảng {dang}", [dang]))
    g_parties = sorted({d for _, ds in relations for d in ds})
    fallback = False
    if not g_parties:
        fallback = True
        dung = max((d for d in roots if d != "tỷ kiếp"), key=lambda d: roots[d]["tong"])
        g_parties = sorted({dung, "ấn"})
    g_branches = []
    for d in g_parties:
        for z in roots[d]["chi"]:
            if z not in g_branches: g_branches.append(z)
    the_branches = []
    for z in branches:
        if z == LOC[dm] or stage_of(dm, z) in ("Đế vượng", "Trường sinh") or z in roots["ấn"]["chi"]:
            the_branches.append(z)
    if branches[2] not in g_branches and any(
            dang_of_element(CAN_EL[s], dm_el) in ("tỷ kiếp", "ấn") for s in TANG_CAN[branches[2]]):
        g_branches.append(branches[2])
    for z in the_branches:
        if z not in g_branches: g_branches.append(z)
    main_party = max(g_parties, key=lambda d: roots[d]["tong"])
    # Đảng tặc = đảng đối nghịch của quan hệ làm công chính (quy tắc 6):
    # thực thương chế quan sát -> tặc là quan sát; quan ấn tương sinh -> tặc là tài;
    # tài thành thế -> tặc là tỷ kiếp; thực thương sinh tài -> tặc là ấn; ấn sinh thân -> tặc là tài.
    tac_map = {"thực thương chế quan sát": "quan sát", "quan ấn tương sinh": "tài",
               "tài đảng thành thế được chế/gánh": "tỷ kiếp",
               "thực thương sinh tài": "ấn", "ấn/tỷ kiếp sinh thân thành thế": "tài"}
    tac_dang = "quan sát"
    for name, _ds in relations:
        if name in tac_map:
            tac_dang = tac_map[name]; break
    tac_el = party_element(tac_dang, dm_el)
    dung_map = {"thực thương chế quan sát": "thực thương", "quan ấn tương sinh": "ấn",
                "tài đảng thành thế được chế/gánh": "tài",
                "thực thương sinh tài": "tài", "ấn/tỷ kiếp sinh thân thành thế": "ấn"}
    dung_party = main_party
    for name, _ds in relations:
        if name in dung_map:
            dung_party = dung_map[name]; break
    return {"dm": dm, "dm_el": dm_el, "roots": roots, "relations": [r[0] for r in relations],
            "g_parties": g_parties, "g_branches": g_branches, "the_branches": the_branches,
            "main_party": main_party, "dung_party": dung_party, "tac_el": tac_el, "tac_dang": tac_dang, "fallback": fallback}


def score_van(pillars, G, van_can, van_chi):
    dm, dm_el = G["dm"], G["dm_el"]
    branches = [z for _, z in pillars]
    g = G["g_branches"]
    A_chi = A_can = R_chi = R_can = 0
    codes = []
    hit = []
    a1 = min(8, 4 * sum(1 for z in g if pair_in(XUNG, van_chi, z)))
    if a1: codes.append("A1"); hit += [z for z in g if pair_in(XUNG, van_chi, z)]
    a2_hits = [z for z in g if pair_in(HINH, van_chi, z) or pair_in(HAI, van_chi, z)
               or pair_in(PHA, van_chi, z) or (van_chi == z and z in TU_HINH)]
    a2 = min(6, 2 * len(a2_hits))
    if a2: codes.append("A2"); hit += a2_hits
    A_chi += a1 + a2
    if hit and any(pair_in(LUC_HOP, z, w) or any(z in TAM_HOP[e] and w in TAM_HOP[e] for e in TAM_HOP)
                   for z in set(hit) for w in branches if w != z):
        A_chi += 2; codes.append("A3")
    if any(pair_in(LUC_HOP, van_chi, z) for z in G["the_branches"] if z in g):
        A_chi += 2; codes.append("A4")
    tac = G["tac_el"]
    if van_chi in TAM_HOP.get(tac, ()) and sum(1 for z in branches if z in TAM_HOP.get(tac, ())) >= 2:
        A_chi += 4; codes.append("A5")
    elif van_chi in TAM_HOI.get(tac, ()) and sum(1 for z in branches if z in TAM_HOI.get(tac, ())) >= 2:
        A_chi += 4; codes.append("A5")
    elif van_chi in TAM_HOP.get(tac, ()) and sum(1 for z in branches if z in TAM_HOP.get(tac, ())) >= 1:
        A_chi += 2; codes.append("A5")
    if CAN_EL[van_can] == tac and any(van_can in TANG_CAN[z] for z in branches):
        A_can += 2; codes.append("A5c")
    a6_targets = {party_element(G["dung_party"], dm_el)}
    if "quan ấn tương sinh" in G["relations"]:
        a6_targets.add(party_element("ấn", dm_el))
    if KHAC[CAN_EL[van_can]] in a6_targets:
        A_can += 2; codes.append("A6")
    st = stage_of(dm, van_chi)
    if st in ("Tuyệt", "Tử", "Mộ"):
        A_chi += 2 if A_chi > 0 else 1; codes.append("A7")
    elif st == "Bệnh":
        A_chi += 1; codes.append("A7")
    a8 = sum(1 for z in set(hit) if z in (branches[1], branches[2]))
    if a8: A_chi += min(2, a8); codes.append("A8")
    if van_chi == LOC[dm] or st in ("Đế vượng", "Trường sinh"):
        R_chi += 2; codes.append("R1")
    van_dang = dang_of_element(CAN_EL[van_can], dm_el)
    if van_dang == "ấn":
        R_can += 2 if any(van_can in TANG_CAN[z] for z in branches) else 1; codes.append("R2")
    elif any(dang_of_element(CAN_EL[s], dm_el) == "ấn" for s in TANG_CAN[van_chi]):
        R_chi += 1; codes.append("R2")
    g_dang_branches = [z for d in G["g_parties"] for z in G["roots"][d]["chi"]
                       if z not in G["the_branches"]]
    if any(pair_in(LUC_HOP, van_chi, z) for z in g_dang_branches) or \
            (van_chi in TAM_HOP.get(party_element(G["dung_party"], dm_el), ())
             and sum(1 for z in branches if z in TAM_HOP.get(party_element(G["dung_party"], dm_el), ())) >= 1):
        R_chi += 2; codes.append("R3")
    g_keep_els = [party_element(d, dm_el) for d in G["g_parties"] if d != "quan sát"]
    if "A5c" not in codes and (CAN_EL[van_can] in g_keep_els or SINH[CAN_EL[van_can]] in g_keep_els):
        R_can += 2; codes.append("R4")
    if van_dang == "tỷ kiếp":
        R_can += 1; codes.append("R5")
    if any(dang_of_element(CAN_EL[s], dm_el) in G["g_parties"]
           and dang_of_element(CAN_EL[s], dm_el) != "quan sát" for s in TANG_CAN[van_chi]):
        R_chi += 1; codes.append("R6")
    if any(dang_of_element(CAN_EL[s], dm_el) in ("tỷ kiếp", "ấn") for s in TANG_CAN[van_chi]) \
            and van_chi != LOC[dm] and st not in ("Đế vượng", "Trường sinh"):
        R_chi += 1; codes.append("R7")
    A, R = A_chi + A_can, R_chi + R_can
    return {"A": A, "R": R, "net": A - R, "net_chi": A_chi - R_chi,
            "net_can": A_can - R_can, "codes": codes, "stage": st}


def choose_u2(pillars, dai_van):
    """pillars: [(can, chi), ...] năm/tháng/ngày[/giờ]; dai_van: [(can, chi, đầu, cuối)]."""
    G = build_G(pillars)
    scored = []
    for can, chi, a, b in dai_van:
        if a >= 75: continue
        s = score_van(pillars, G, can, chi)
        scored.append({"can": can, "chi": chi, "start": a, "end": b, **s})
    best = max(scored, key=lambda v: (v["net"], v["A"], -v["start"]))
    if best["net_chi"] > 0 and best["net_can"] <= 0:
        window = (best["start"] + 5, best["end"]); seg = "nửa sau vận (chi phá, can không phá)"
    elif best["net_can"] > 0 and best["net_chi"] <= 0:
        window = (best["start"], best["start"] + 4); seg = "nửa đầu vận (can phá, chi không phá)"
    else:
        window = (best["start"], best["end"]); seg = "trọn vận"
    quy_tac = "quy tắc 6" if any(c.startswith("A5") for c in best["codes"]) else "quy tắc 7"
    return {"window": window, "van": f"{best['can']} {best['chi']}", "segment": seg,
            "quy_tac": quy_tac, "codes": best["codes"], "G": G, "scored": scored}


def build_chart(ngay_sinh, gio_sinh, gioi):
    """Lập lá số như J0132 code/lap_la_so.py: lunar_python sect=1, tuổi hiệu số năm."""
    from lunar_python import Solar
    y, m, d = map(int, ngay_sinh.split("-"))
    hh, mm = (12, 0)
    if gio_sinh and gio_sinh != "khong_ro":
        hh, mm = map(int, gio_sinh.split(":"))
    ec = Solar.fromYmdHms(y, m, d, hh, mm, 0).getLunar().getEightChar()
    ec.setSect(1)
    CAN_H = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
    CHI_H = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
    cv = dict(zip(CAN_H, CAN)); zv = dict(zip(CHI_H, CHI))
    pillars = [(cv[ec.getYear()[0]], zv[ec.getYear()[1]]),
               (cv[ec.getMonth()[0]], zv[ec.getMonth()[1]]),
               (cv[ec.getDay()[0]], zv[ec.getDay()[1]])]
    if gio_sinh and gio_sinh != "khong_ro":
        pillars.append((cv[ec.getTime()[0]], zv[ec.getTime()[1]]))
    dai_van = []
    for dv in ec.getYun(1 if gioi == "nam" else 0).getDaYun():
        gz = dv.getGanZhi()
        if gz:
            dai_van.append((cv[gz[0]], zv[gz[1]], dv.getStartYear() - y, dv.getEndYear() - y))
    return pillars, dai_van


def test_j0132(nhan_vat_path, nhan_dinh_path):
    people = list(csv.DictReader(open(nhan_vat_path, encoding="utf-8-sig")))
    preds = {r["ma_ca"]: r for r in csv.DictReader(open(nhan_dinh_path, encoding="utf-8-sig"))
             if r["loai"] == "U2" and len(r["ma_ca"]) == 4}
    rows = []
    for p in people:
        pillars, dai_van = build_chart(p["ngay_sinh"], p["gio_sinh"], p["gioi"])
        res = choose_u2(pillars, dai_van)
        med = preds[p["ma_ca"]]
        ma, mb = map(int, med["cua_so_tuoi"].split("-"))
        rows.append({"ma_ca": p["ma_ca"], "algo_van": res["van"],
                     "algo_window": f"{res['window'][0]}-{res['window'][1]}",
                     "median_van": med["dai_van_chon"], "median_window": med["cua_so_tuoi"],
                     "same_van": res["van"] == med["dai_van_chon"],
                     "d_start": res["window"][0] - ma, "d_end": res["window"][1] - mb,
                     "exact": res["window"] == (ma, mb), "codes": ",".join(res["codes"])})
    n = len(rows)
    summary = {"n": n, "same_van": sum(r["same_van"] for r in rows),
               "exact_window": sum(r["exact"] for r in rows),
               "mean_abs_d_start": round(sum(abs(r["d_start"]) for r in rows) / n, 2),
               "mean_abs_d_end": round(sum(abs(r["d_end"]) for r in rows) / n, 2),
               "median_abs_d_start": sorted(abs(r["d_start"]) for r in rows)[n // 2],
               "median_abs_d_end": sorted(abs(r["d_end"]) for r in rows)[n // 2]}
    return rows, summary


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--test-j0132", nargs=2, metavar=("NHAN_VAT", "NHAN_DINH"))
    ap.add_argument("--chart", nargs=3, metavar=("NGAY_SINH", "GIO_SINH", "GIOI"))
    args = ap.parse_args()
    if args.test_j0132:
        rows, summary = test_j0132(*args.test_j0132)
        for r in rows:
            print(r["ma_ca"], "| algo", r["algo_van"], r["algo_window"],
                  "| trung vị", r["median_van"], r["median_window"],
                  "| cùng vận" if r["same_van"] else "| khác vận",
                  f"| Δđầu {r['d_start']:+d} Δcuối {r['d_end']:+d} |", r["codes"])
        print(json.dumps(summary, ensure_ascii=False))
    elif args.chart:
        pillars, dai_van = build_chart(*args.chart)
        res = choose_u2(pillars, dai_van)
        print("Trụ:", " / ".join(f"{c} {z}" for c, z in pillars))
        print("G:", res["G"]["g_branches"], "| quan hệ:", "; ".join(res["G"]["relations"]))
        for v in res["scored"]:
            print(f"{v['can']} {v['chi']} {v['start']}–{v['end']}: A={v['A']} R={v['R']} ròng={v['net']} ({','.join(v['codes'])})")
        print("Chọn:", res["van"], res["window"], res["segment"], res["quy_tac"])
