"""Dựng dataset J0158 từ khung J0156 (adb_master_400 của J0152, n=213).

- Thêm cột nghe_thuat, ly_hon trống (chưa thu thập) — không bịa nhãn.
- Chia train/test 50/50 phân tầng theo quy tắc J0158 (seed J0158-20261217).
Chạy: python3 code/build_dataset.py <dataset_goc.csv> <dataset_ra.csv>
"""
import csv
import hashlib
import sys
from collections import defaultdict

SEED = "J0158-20261217"


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


def main(src, dst):
    rows = list(csv.DictReader(open(src, newline="", encoding="utf-8")))
    fields = list(rows[0].keys())
    for col in ("nghe_thuat", "url_nghe_thuat", "ly_hon", "url_ly_hon"):
        if col not in fields:
            fields.append(col)
    for r in rows:
        for col in ("nghe_thuat", "url_nghe_thuat", "ly_hon", "url_ly_hon"):
            r.setdefault(col, "")

    def stratum(r):
        return "|".join([r["giau_lon"] or "_", r["lanh_dao"] or "_",
                         r["ly_hon"] or "_", r["nghe_thuat"] or "_",
                         r["gioi_tinh"] or "_"])

    groups = defaultdict(list)
    for r in rows:
        groups[stratum(r)].append(r)
    for key, grp in groups.items():
        grp.sort(key=lambda r: sha(f"{SEED}|{r['id']}"))
        extra_to_train = int(sha(f"{SEED}|{key}"), 16) & 1  # bit cuối
        for i, r in enumerate(grp):
            if i % 2 == 0:
                r["split"] = "train"
            else:
                r["split"] = "test"
        if len(grp) % 2 == 1:
            # ca dư nhận theo bit cuối của khóa tầng: 1 -> train (chỉ số chẵn cuối), 0 -> test
            last = grp[-1]
            last["split"] = "train" if extra_to_train else "test"
            # đảm bảo xen kẽ đúng: nếu đổi, ca trước đó giữ nguyên (giống quy tắc đề)

    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} rows -> {dst}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
