"""Tính lá số HD (88/45/135) cho khung J0158 và khóa dự đoán test.

Chạy: python3 code/run_hd.py <dataset.csv> <charts_features.csv> <du_doan_test.csv>
DU_DOAN_TEST.csv ghi trước khi ghép nhãn test trong bước thống kê.
"""
import csv
import sys
from datetime import datetime, timezone

sys.path.insert(0, "code")
from humandesign_v2 import compute_hd_chart, extract_hd_features  # noqa: E402

HYPOTHESES = [
    ("HD01", "center_Heart", "giau_lon"),
    ("HD02", "channel_21_45", "giau_lon"),
    ("HD07", "center_Sacral", "giau_lon"),
]


def parse_utc(s):
    s = s.strip()
    if not s:
        return None
    # định dạng khung: "1961-12-19 14:45:00+00:00" hoặc tương đương
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        dt = datetime.strptime(s, "%Y-%m-%d %H:%M:%S")
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def main(dataset_csv, charts_csv, predictions_csv):
    rows = list(csv.DictReader(open(dataset_csv, newline="", encoding="utf-8")))
    feat_rows = []
    pred_rows = []
    for r in rows:
        dt = parse_utc(r["utc_datetime"])
        if dt is None:
            continue
        charts = {}
        feats = {}
        for arc in (88.0, 45.0, 135.0):
            c = compute_hd_chart(dt, design_arc_deg=arc)
            charts[arc] = c
            feats[arc] = extract_hd_features(c)
        f88 = feats[88.0]
        out = {"id": r["id"], "ten": r["ten"], "split": r["split"],
               "utc_datetime": dt.isoformat(), "giau_lon": r["giau_lon"],
               "type": charts[88.0]["type"], "authority": charts[88.0]["authority"],
               "profile": charts[88.0]["profile"], "definition": charts[88.0]["definition"]}
        for k, v in f88.items():
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                out[k] = v
        for arc in (45.0, 135.0):
            for code, feat, _label in HYPOTHESES:
                out[f"{code}_arc{int(arc)}"] = feats[arc][feat]
        feat_rows.append(out)
        if r["split"] == "test":
            prow = {"id": r["id"]}
            for code, feat, _label in HYPOTHESES:
                prow[code] = f88[feat]
            pred_rows.append(prow)
    fields = list(feat_rows[0].keys())
    with open(charts_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(feat_rows)
    with open(predictions_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id"] + [h[0] for h in HYPOTHESES])
        w.writeheader()
        w.writerows(pred_rows)
    print(f"charts: {len(feat_rows)}; test predictions: {len(pred_rows)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
