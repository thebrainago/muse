#!/usr/bin/env python3
"""J0137: kiểm kê runs/*/ của repo thebrainago/muse + đối chiếu jobs/ của muse-inbox.
Chạy: python3 kiem_ke.py <duong_dan_repo_muse> <duong_dan_muse_inbox> <thu_muc_out>
Chỉ đọc đầu vào; ghi KIEM_KE.csv và chua_nop.json (dữ liệu thô cho CHUA_NOP.md).
"""
import csv, json, re, subprocess, sys
from pathlib import Path

muse = Path(sys.argv[1]); inbox = Path(sys.argv[2]); out = Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)

def git_last_commit(rel):
    r = subprocess.run(["git", "-C", str(muse), "log", "-1", "--format=%H", "--", rel],
                       capture_output=True, text=True)
    return r.stdout.strip()

rows = []
for alias_dir in sorted((muse / "runs").iterdir()):
    if not alias_dir.is_dir():
        continue
    for job_dir in sorted(alias_dir.iterdir()):
        if not job_dir.is_dir():
            continue
        files = [p for p in job_dir.rglob("*") if p.is_file()]
        manifest = {}
        mp = job_dir / "MANIFEST.json"
        if mp.exists():
            try:
                manifest = json.loads(mp.read_text(encoding="utf-8", errors="replace"))
            except Exception as e:
                manifest = {"_parse_error": str(e)}
        summary = job_dir / "SUMMARY.md"
        rows.append({
            "alias": alias_dir.name,
            "job": job_dir.name,
            "job_type": manifest.get("job_type") or manifest.get("type") or manifest.get("loai") or "",
            "status": manifest.get("status") or "",
            "finished_at": manifest.get("finished_at") or manifest.get("finished") or manifest.get("completed_at") or "",
            "so_file": len(files),
            "tong_bytes": sum(p.stat().st_size for p in files),
            "commit_cuoi": git_last_commit(f"runs/{alias_dir.name}/{job_dir.name}"),
            "co_summary": "co" if summary.exists() else "khong",
            "summary_bytes": summary.stat().st_size if summary.exists() else 0,
            "co_manifest": "co" if mp.exists() else "khong",
        })

rows.sort(key=lambda r: (r["alias"], r["job"]))
with open(out / "KIEM_KE.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["alias", "job", "job_type", "status", "finished_at",
                                      "so_file", "tong_bytes", "commit_cuoi", "co_summary", "summary_bytes"])
    w.writeheader()
    for r in rows:
        w.writerow({k: r[k] for k in w.fieldnames})

# Đối chiếu đề đã soạn trong muse-inbox/jobs với runs/
have = {(r["alias"], r["job"]) for r in rows}
have_jobs = {r["job"] for r in rows}
planned = []
for p in sorted((inbox / "jobs").glob("*")):
    if p.suffix not in (".md", ".txt"):
        continue
    m = re.match(r"(J\d+[A-Z]?)_(muse\d+)\.(md|txt)$", p.name)
    if m:
        planned.append({"job": m.group(1), "alias": m.group(2), "file": p.name})
    else:
        planned.append({"job": p.stem, "alias": "", "file": p.name})
missing = [j for j in planned if (j["alias"], j["job"]) not in have]
# Đề có trong runs nhưng không thấy file job tương ứng (kiểm chéo ngược)
planned_set = {(j["alias"], j["job"]) for j in planned}
extra = sorted(f"{a}/{j}" for a, j in have if (a, j) not in planned_set)

stats = {
    "tong_thu_muc_runs": len(rows),
    "theo_alias": {a: sum(1 for r in rows if r["alias"] == a) for a in sorted({r["alias"] for r in rows})},
    "status": {s: sum(1 for r in rows if r["status"] == s) for s in sorted({r["status"] for r in rows})},
    "khong_manifest": [f"{r['alias']}/{r['job']}" for r in rows if r["co_manifest"] == "khong"],
    "khong_summary": [f"{r['alias']}/{r['job']}" for r in rows if r["co_summary"] == "khong"],
    "mong_tong_duoi_10kb": [f"{r['alias']}/{r['job']}:{r['tong_bytes']}" for r in rows if r["tong_bytes"] < 10000],
    "summary_duoi_1kb": [f"{r['alias']}/{r['job']}:{r['summary_bytes']}" for r in rows if r["co_summary"] == "co" and r["summary_bytes"] < 1000],
    "tong_file": sum(r["so_file"] for r in rows),
    "tong_bytes": sum(r["tong_bytes"] for r in rows),
    "de_da_soan": len(planned),
    "de_chua_co_trong_runs": missing,
    "runs_khong_thay_file_job": extra,
    "head_muse": subprocess.run(["git", "-C", str(muse), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
    "head_inbox": subprocess.run(["git", "-C", str(inbox), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
}
(out.parent / "parts" / "kiem_ke_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(stats, ensure_ascii=False, indent=1))
