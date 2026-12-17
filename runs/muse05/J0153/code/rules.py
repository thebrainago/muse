# J0153 — 10 luật đăng ký trước, định nghĩa bằng code qua shared/manhphai_v2.py.
# Nguồn đăng ký: runs/muse05/J0153/DANG_KY_TRUOC.md (commit f20fc3e). Không sửa
# định nghĩa sau khi đã khóa; thay đổi phải qua DANG_KY_BO_SUNG.md.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "shared"))
import manhphai_v2 as mp

# mã luật -> (bài toán, nhãn dự đoán khi bắn)
RULES = {
    "MP01": ("giau_lon", 1),
    "MP02": ("giau_lon", 1),
    "MP03": ("giau_lon", 0),
    "MP04": ("tho", 1),
    "MP05": ("tho", 1),
    "MP06": ("tai_tieng", 1),
    "MP07": ("tai_tieng", 0),
    "MP08": ("hon_nhan", 1),
    "MP09": ("hon_nhan", 0),
    "MP10": ("giau_lon", 1),
}
TASKS = ["giau_lon", "hon_nhan", "tho", "tai_tieng"]


def parse_tru(s):
    """'辛丑 庚子 丙戌 丙申' -> (can[4], chi[4]) chỉ số engine."""
    parts = s.split()
    if len(parts) != 4 or any(len(p) != 2 for p in parts):
        raise ValueError(f"tru khong dung dinh dang: {s!r}")
    stems = [mp.STEMS.index(p[0]) for p in parts]
    branches = [mp.BRANCHES.index(p[1]) for p in parts]
    return stems, branches


def analyze_tru(s):
    stems, branches = parse_tru(s)
    a = mp.analyze(stems, branches)
    return a, mp.to_features(a)


def _target_luc_than(c, stems, branches, day_stem):
    if c["loai"] == "che_can_khac_can":
        return mp.luc_than(stems[c["doi_tuong"]], day_stem)
    return mp.el_luc_than(mp.BR_EL[branches[c["doi_tuong"]]], day_stem)


def rule_fired(a, f):
    """Trả dict MP01..MP10 -> bool, đúng nguyên văn DANG_KY_TRUOC.md."""
    stems, branches = a["can"], a["chi"]
    day = stems[2]
    kho = a["khai_kho"]
    out = {}
    out["MP01"] = any(k["loai_kho"] == "Tai Kho" and k["ben_kho"] == "chu" and k["da_mo"] for k in kho)
    out["MP02"] = any(
        c.get("tinh_la_cong_chu") and _target_luc_than(c, stems, branches, day) in ("chinh_quan", "that_sat")
        for c in a["che_cong"])
    out["MP03"] = (any(mp.luc_than(stems[i], day) == "cuop_tai" for i in range(4) if i != 2)
                   and f["n_che_chu"] == 0)
    loc = a["the_dung"]["loc_cua_nhat_can"]
    out["MP04"] = any(
        branches[p] == loc and all(
            tuple(sorted((loc, branches[q]))) not in mp.BR_XUNG for q in range(4) if q != p)
        for p in range(4))
    out["MP05"] = any(k["loai_kho"] == "An Kho" and k["ben_kho"] == "chu" and k["da_mo"] for k in kho)
    out["MP06"] = f["n_tan_che_chu"] >= 1
    out["MP07"] = f["n_che_chu"] >= 2
    out["MP08"] = f["n_hop_chu"] >= 1
    out["MP09"] = f["n_phan_cuc"] >= 1
    out["MP10"] = f["n_hoa_thuc_sinh_tai_sinh_quan"] >= 1
    return out
