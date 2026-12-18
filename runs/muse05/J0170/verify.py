"""Tái tạo toàn bộ số J0170 và đối chiếu KET_QUA.json.

Chạy trong thư mục J0170: python3 verify.py   (cần pyswisseph)
Tính lại 181 lá số bằng v2 (../J0157) và hd_v2_fixed, chấm 3 luật cũ +
10 luật mới exploratory, ablation Design 45°/135° và xáo ngày sinh,
rồi so từng số với KET_QUA.json (sai số 1e-9). In VERIFY OK/FAIL.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "code"))
from score import compute_all  # noqa: E402


def deep_compare(a, b, path=""):
    diffs = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                diffs.append(f"{path}.{k}: thiếu một phía")
            else:
                diffs += deep_compare(a[k], b[k], f"{path}.{k}")
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            diffs.append(f"{path}: độ dài {len(a)} vs {len(b)}")
        for i, (x, y) in enumerate(zip(a, b)):
            diffs += deep_compare(x, y, f"{path}[{i}]")
    elif isinstance(a, float) or isinstance(b, float):
        if abs(float(a) - float(b)) > 1e-9:
            diffs.append(f"{path}: {a} vs {b}")
    elif a != b:
        diffs.append(f"{path}: {a!r} vs {b!r}")
    return diffs


def main():
    saved = json.load(open(os.path.join(ROOT, "KET_QUA.json"), encoding="utf-8"))
    fresh = compute_all()
    diffs = deep_compare(fresh, saved)
    for d in diffs[:50]:
        print("LECH", d)
    print("VERIFY OK" if not diffs else f"VERIFY FAIL ({len(diffs)} lệch)")
    return 0 if not diffs else 1


if __name__ == "__main__":
    sys.exit(main())
