"""Tái tạo số trong TY_LE.md từ charts_features.csv + dataset_n400.csv.

Chạy: python3 verify.py  -> in VERIFY OK nếu khớp KET_QUA.json.
"""
import csv
import json
import sys

sys.path.insert(0, "code")
from stats import metrics, HYPOTHESES  # noqa: E402


def main():
    rows = list(csv.DictReader(open("charts_features.csv", newline="", encoding="utf-8")))
    saved = json.load(open("KET_QUA.json", encoding="utf-8"))
    ok = True
    for r in saved["hypotheses"]:
        code, feat = r["code"], r["feature"]
        for split in ("train", "test"):
            sub = [x for x in rows if x["split"] == split]
            m = metrics(sub, feat)
            s = r[split]
            for k in ("n", "n_fired", "hits"):
                if m[k] != s[k]:
                    print("LECH", code, split, k, m[k], s[k]); ok = False
            for k in ("precision", "coverage", "base", "lift", "wilson_lo", "wilson_hi", "fisher_p", "binom_p"):
                if abs(m[k] - s[k]) > 1e-9:
                    print("LECH", code, split, k, m[k], s[k]); ok = False
    print("VERIFY OK" if ok else "VERIFY FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
