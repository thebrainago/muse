#!/usr/bin/env python3
"""J0152 (muse05): dung adb_master tu KHUNG J0142 + J0146, enrich Wikidata/Wikipedia.
Chay: PYTHONPATH=$HOME/.local/lib/python3.12/site-packages python3 build_master.py
Dau ra: shared/datasets/adb_master_400.csv + README, THONG_KE_SPLIT.md,
KIEM_TRA_CHAT_LUONG.md, excluded.csv, KHOANG_TRONG.md, SUMMARY.md, MANIFEST.json (partial/done theo tieu chi dang ky).
"""
import csv, hashlib, json, re, sys, time, unicodedata, urllib.request, urllib.parse
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path.home() / ".local/lib/python3.12/site-packages"))
MUSE = Path.home() / "fleet/muse"
RUN = MUSE / "runs/muse05/J0152"
SEED = "J0152-20261217"
UA = {"User-Agent": "muse05-J0152/1.0 (research dataset; contact via fleet)"}

# --- tai_tieng: da ra soat tay 32 hit STRONG (xem tai_tieng_hits.csv) ---
# 1 = chinh nguoi do bi ket an/tu co ho so; 0 = hit noi ve nguoi khac/anh nghia bong, nguon da tra khong ghi ket an cho nguoi do;
# "" = co ket an nhung khong phai ket an tu (Turing, Kasparov) hoac chua ro (Chanel) -> trong.
TAI_TIENG_OVERRIDE = {}
for _n in ["billie holiday", "carl oberg", "charles schmid", "donald trump", "fritz selbmann",
           "jose maria ruiz mateos", "louis armstrong", "muhammad ali", "steve mcqueen", "vincent bollore"]:
    TAI_TIENG_OVERRIDE[_n] = ("1", "ra soat tay: chinh nguoi do bi ket an/giam co ho so cong khai")
for _n in ["alvaro colom", "bill gates", "bruce lee", "ella fitzgerald", "francis ford coppola",
           "gunvor hofmo", "helmut schmidt", "hugh hefner", "jessica alba", "kim kardashian",
           "paul gauguin", "richard branson", "rod serling", "simone de beauvoir", "steve jobs",
           "steve wozniak", "steven spielberg", "toni morrison", "maya angelou"]:
    TAI_TIENG_OVERRIDE[_n] = ("0", "ra soat tay: hit noi ve nguoi khac/van de khac; nguon da tra khong ghi ket an cho nguoi nay")
for _n in ["alan turing", "garry kasparov", "coco chanel"]:
    TAI_TIENG_OVERRIDE[_n] = ("", "ra soat tay: co ket an/che tai nhung khong phai ket an tu, hoac chua ro -> de trong")

def norm_name(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s.strip().lower())

def get_json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def api(params):
    return get_json("https://www.wikidata.org/w/api.php?" + urllib.parse.urlencode(params))

def claim_time(claims, prop):
    for c in claims.get(prop, []):
        if c.get("rank") == "deprecated":
            continue
        v = c.get("mainsnak", {}).get("datavalue", {}).get("value", {})
        t = v.get("time", "")
        if t and len(t) >= 11:
            return t[1:11] if t.startswith("+") else t[:10]
    return ""

def claim_qid(claims, prop):
    for c in claims.get(prop, []):
        if c.get("rank") == "deprecated":
            continue
        v = c.get("mainsnak", {}).get("datavalue", {}).get("value", {})
        if isinstance(v, dict) and v.get("id"):
            return v["id"]
    return ""

def claim_geo(claims, prop):
    for c in claims.get(prop, []):
        if c.get("rank") == "deprecated":
            continue
        v = c.get("mainsnak", {}).get("datavalue", {}).get("value", {})
        if isinstance(v, dict) and "latitude" in v:
            return v["latitude"], v["longitude"]
    return None

# ---------------- 1. Hop nhat nguon ca da kiem ----------------
persons = {}  # (norm_ten, ngay_sinh) -> dict
excluded = []

def add_person(ten, ngay, gio, noi, rodden, url, src):
    key = (norm_name(ten), ngay)
    if key in persons:
        p = persons[key]
        excluded.append([src, ten, ngay, "trung_lap_gop_voi_" + p["src"], "", url])
        # uu tien KHUNG (astro.com) cho url/rodden/noi neu co
        if p["src"] != "J0142-KHUNG" and src == "J0142-KHUNG":
            p.update(gio_sinh=gio, noi_sinh=noi, rodden=rodden, adb_url=url, src=src)
        return p
    p = dict(ten=ten.strip(), ngay_sinh=ngay, gio_sinh=gio.strip(), noi_sinh=(noi or "").strip(),
             rodden=(rodden or "").strip(), adb_url=url or "", src=src)
    persons[key] = p
    return p

for r in csv.DictReader(open(MUSE / "runs/muse02/J0142/KHUNG_MAU.csv", encoding="utf-8")):
    add_person(r["ten"], r["ngay_sinh"], r["gio_sinh"], r["noi_sinh"], r["muc_tin_cay"], r["url"], "J0142-KHUNG")

giau_by_key = {}
for r in csv.DictReader(open(MUSE / "runs/muse07/J0146/MAU.csv", encoding="utf-8")):
    key = (norm_name(r["ten"]), r["ngay_sinh"])
    giau_by_key[key] = (r["nhan_giau_lon"], r.get("url_nguon_nhan", ""), r.get("ly_do_xep_lop", ""))
    p = add_person(r["ten"], r["ngay_sinh"], r["gio_sinh"], r["noi_sinh"], r["rodden"], r["url_nguon_sinh"], "J0146")
    if p["src"] == "J0146" and not p["adb_url"]:
        p["adb_url"] = r["url_nguon_sinh"]

# hon_nhan tu J0147: su kien cuoi/ly_hon + nhan on dinh cua J0147
ev_by_uv = defaultdict(list)
for r in csv.DictReader(open(MUSE / "runs/muse05/J0147/SU_KIEN_HON_NHAN.csv", encoding="utf-8")):
    ev_by_uv[r["id_ca"]].append(r)
hon_by_key = {}
khung_by_uv = {r["ma_ung_vien"]: r for r in csv.DictReader(open(MUSE / "runs/muse02/J0142/KHUNG_MAU.csv", encoding="utf-8"))}
for r in csv.DictReader(open(MUSE / "runs/muse05/J0147/MAU.csv", encoding="utf-8")):
    k = khung_by_uv.get(r["id_ca"])
    if not k:
        continue
    key = (norm_name(k["ten"]), k["ngay_sinh"])
    evs = ev_by_uv.get(r["id_ca"], [])
    n_div = sum(1 for e in evs if e["loai_su_kien"] == "ly_hon")
    url = evs[0]["url_nguon"] if evs else r.get("url_nguon_hon_nhan", "")
    if r["nhan_ket_cuc"] == "0":  # J0147: on dinh (1 cuoi >=25 nam, khong ly hon)
        hon_by_key[key] = ("1", url, "J0147 on dinh: 1 lan cuoi >=25 nam khong ly hon")
    elif n_div >= 2:
        hon_by_key[key] = ("0", url, f"J0147 su kien: {n_div} lan ly hon")

plist = sorted(persons.values(), key=lambda p: (norm_name(p["ten"]), p["ngay_sinh"]))
for i, p in enumerate(plist, 1):
    p["id"] = f"P{i:04d}"
print(f"union persons: {len(plist)} (merged excluded: {len(excluded)})")

# ---------------- 2. Wikidata: tim QID khop ngay sinh ----------------
for p in plist:
    p.update(qid="", ngay_mat="", gioi_tinh="", noi_sinh_qid="", enwiki="")
    try:
        s = api({"action": "wbsearchentities", "search": p["ten"], "language": "en", "format": "json", "limit": 5})
        cand = [c["id"] for c in s.get("search", [])]
    except Exception as e:
        cand = []
        p["wd_err"] = str(e)[:120]
    p["cand"] = cand
    time.sleep(0.05)

all_qids = sorted({q for p in plist for q in p["cand"]})
ent = {}
for i in range(0, len(all_qids), 50):
    chunk = all_qids[i:i+50]
    d = api({"action": "wbgetentities", "ids": "|".join(chunk), "props": "claims|sitelinks", "format": "json"})
    ent.update(d.get("entities", {}))
    time.sleep(0.05)

for p in plist:
    best = ""
    for q in p["cand"]:
        e = ent.get(q, {})
        if claim_time(e.get("claims", {}), "P569") == p["ngay_sinh"]:
            best = q
            break
    if not best:
        continue
    p["qid"] = best
    cl = ent[best].get("claims", {})
    p["ngay_mat"] = claim_time(cl, "P570")
    g = claim_qid(cl, "P21")
    p["gioi_tinh"] = "nam" if g == "Q6581097" else ("nu" if g == "Q6581072" else "")
    p["noi_sinh_qid"] = claim_qid(cl, "P19")
    sl = ent[best].get("sitelinks", {}).get("enwiki", {})
    p["enwiki"] = sl.get("title", "")
print("co QID khop ngay sinh:", sum(1 for p in plist if p["qid"]))

# toa do noi sinh
place_qids = sorted({p["noi_sinh_qid"] for p in plist if p["noi_sinh_qid"]})
place_geo = {}
for i in range(0, len(place_qids), 50):
    chunk = place_qids[i:i+50]
    d = api({"action": "wbgetentities", "ids": "|".join(chunk), "props": "claims", "format": "json"})
    for q, e in d.get("entities", {}).items():
        g = claim_geo(e.get("claims", {}), "P625")
        if g:
            place_geo[q] = g
    time.sleep(0.05)
print("noi sinh co toa do P625:", len(place_geo))

# ---------------- 3. Nhanh tai_tieng tu Wikipedia EN ----------------
STRONG = re.compile(r"\b(convicted|sentenced to|imprisoned|prison sentence|found guilty|pleaded guilty|pleaded no contest|guilty of|jailed|served\s+[\w\-]+\s+(?:years?|months?)\s+in prison|criminal charges|was indicted|arrested and charged)\b", re.I)
WEAK = re.compile(r"\b(scandal|controversy|misconduct|corruption charges|fraud charges)\b", re.I)

def wiki_extract(title):
    u = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(
        {"action": "query", "prop": "extracts", "explaintext": 1, "format": "json", "titles": title})
    d = get_json(u)
    for pg in d.get("query", {}).get("pages", {}).values():
        return pg.get("extract", "")
    return ""

hits_log = []
for p in plist:
    p["tai_tieng"] = ""
    p["url_tai_tieng"] = ""
    title = p.get("enwiki") or p["ten"]
    url = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_"))
    try:
        txt = wiki_extract(title)
    except Exception as e:
        txt = ""
        p["wiki_err"] = str(e)[:100]
    if not txt:
        continue
    p["url_tai_tieng"] = url
    m = STRONG.search(txt)
    w = WEAK.search(txt)
    if m:
        snip = txt[max(0, m.start()-120): m.end()+160].replace("\n", " ")
        hits_log.append([p["id"], p["ten"], "STRONG", m.group(0), snip, url])
        p["tai_tieng"] = "1"
    elif w:
        snip = txt[max(0, w.start()-120): w.end()+160].replace("\n", " ")
        hits_log.append([p["id"], p["ten"], "WEAK", w.group(0), snip, url])
        p["tai_tieng"] = ""  # chua ket luan neu chi co tu yeu; ra soat tay o NOTES
    else:
        p["tai_tieng"] = "0"
    time.sleep(0.05)

for key_norm, (val, why) in TAI_TIENG_OVERRIDE.items():
    for p in plist:
        if norm_name(p["ten"]) == key_norm:
            p["tai_tieng"] = val
            hits_log.append([p["id"], p["ten"], "OVERRIDE", why, "", p.get("url_tai_tieng", "")])

(RUN / "tai_tieng_hits.csv").write_text(
    "id,ten,loai,tu_khoa,doan_trich,url\n" + "\n".join(
        ",".join('"' + str(x).replace('"', '""') + '"' for x in r) for r in hits_log) + "\n", encoding="utf-8")
print("tai_tieng hits:", Counter(r[2] for r in hits_log))

# ---------------- 4. Gan nhan + toa do + mui gio ----------------
from timezonefinder import TimezoneFinder
from zoneinfo import ZoneInfo
import importlib.util
spec = importlib.util.spec_from_file_location("manhphai_v2", MUSE / "shared/manhphai_v2.py")
eng = importlib.util.module_from_spec(spec); spec.loader.exec_module(eng)
tzf = TimezoneFinder()

def age_at(birth, death):
    return death.year - birth.year - ((death.month, death.day) < (birth.month, birth.day))

rows = []
n_hour_diff = n_any_diff = n_pillars = 0
for p in plist:
    key = (norm_name(p["ten"]), p["ngay_sinh"])
    # tho
    tho = ""
    url_tho = ""
    if p["ngay_mat"]:
        b = datetime.strptime(p["ngay_sinh"], "%Y-%m-%d").date()
        parts = p["ngay_mat"].split("-")
        yy = int(parts[0]); mm = int(parts[1]) if len(parts) > 1 else 0; dd = int(parts[2]) if len(parts) > 2 else 0
        from datetime import date as _date
        if mm and dd:  # du ngay: tuoi chinh xac
            a = age_at(b, _date(yy, mm, dd))
            if a >= 80:
                tho = "1"
            elif a < 55:
                tho = "0"
        else:  # chi co nam (hoac nam-thang): chi gan nhan khi moi tuoi trong khoang deu qua nguong
            a_lo = yy - b.year - 1
            a_hi = yy - b.year
            if a_lo >= 80:
                tho = "1"
            elif a_hi < 55:
                tho = "0"
        url_tho = f"https://www.wikidata.org/wiki/{p['qid']}" if p["qid"] else ""
    # giau_lon
    giau, url_giau = "", ""
    if key in giau_by_key:
        giau, url_giau, _why = giau_by_key[key]
    # hon_nhan
    hon, url_hon = "", ""
    if key in hon_by_key:
        hon, url_hon, _why = hon_by_key[key]
    # toa do + tz
    lat = lon = ""
    geo = place_geo.get(p["noi_sinh_qid"]) if p["noi_sinh_qid"] else None
    ten_tz = ""
    off_std = ""
    co_du = 0
    if geo:
        lat, lon = geo
        try:
            ten_tz = tzf.timezone_at(lat=float(lat), lng=float(lon)) or ""
        except Exception:
            ten_tz = ""
    if ten_tz and p["gio_sinh"]:
        try:
            hh, mm = [int(x) for x in p["gio_sinh"].split(":")[:2]]
            bdate = datetime.strptime(p["ngay_sinh"], "%Y-%m-%d")
            dtl = datetime(bdate.year, bdate.month, bdate.day, hh, mm, tzinfo=ZoneInfo(ten_tz))
            off = dtl.utcoffset().total_seconds() / 3600.0
            off_std = f"{off:+.2f}"
            co_du = 1
        except Exception:
            co_du = 0
    # tru: chan thai duong thoi vs gio dong ho (chi khi co_du)
    tru_tst = tru_clock = ""
    if co_du:
        try:
            std_h = eng.standard_offset_hours(dtl)
            eot = eng.equation_of_time_minutes(dtl)
            lon_clock = 15.0 * std_h - eot / 4.0
            r_tst = eng.pillars_from_datetime(dtl, float(lon))
            r_clk = eng.pillars_from_datetime(dtl, lon_clock)
            tru_tst = " ".join(x["ten"] for x in r_tst["tru"])
            tru_clock = " ".join(x["ten"] for x in r_clk["tru"])
            n_pillars += 1
            if r_tst["tru"][3]["ten"] != r_clk["tru"][3]["ten"]:
                n_hour_diff += 1
            if tru_tst != tru_clock:
                n_any_diff += 1
        except Exception as e:
            tru_tst = tru_clock = ""
    wd_url = f"https://www.wikidata.org/wiki/{p['qid']}" if p["qid"] else ""
    rows.append(dict(
        id=p["id"], ten=p["ten"], adb_url=p["adb_url"], rodden=p["rodden"], gioi_tinh=p["gioi_tinh"],
        ngay_sinh=p["ngay_sinh"], gio_sinh_dong_ho=p["gio_sinh"], mui_gio_lech_chuan=off_std, ten_mui_gio=ten_tz,
        noi_sinh=p["noi_sinh"], vi_do=(f"{lat:.5f}" if lat != "" else ""), kinh_do=(f"{lon:.5f}" if lon != "" else ""),
        co_du_chan_thai_duong=str(co_du),
        giau_lon=giau, hon_nhan=hon, tho=tho, tai_tieng=p["tai_tieng"],
        url_giau_lon=url_giau, url_hon_nhan=url_hon, url_tho=url_tho, url_tai_tieng=p["url_tai_tieng"],
        wikidata_qid=p["qid"], wikidata_url=wd_url, ngay_mat=p["ngay_mat"],
        tru_chan_thai_duong=tru_tst, tru_gio_dong_ho=tru_clock, nguon_ca=p["src"],
    ))

# ---------------- 5. Chia train/test phan tang (dang ky truoc) ----------------
def stratum(r):
    return "|".join([r["giau_lon"], r["hon_nhan"], r["tho"], r["tai_tieng"], r["gioi_tinh"]])

groups = defaultdict(list)
for r in rows:
    groups[stratum(r)].append(r)
for k, g in groups.items():
    g.sort(key=lambda r: hashlib.sha256(f"{SEED}|{r['id']}".encode()).hexdigest())
    extra_side = "train" if int(hashlib.sha256(f"{SEED}|{k}".encode()).hexdigest(), 16) % 2 == 0 else "test"
    for i, r in enumerate(g):
        if i < len(g) - 1 or len(g) % 2 == 0:
            r["split"] = "train" if i % 2 == 0 else "test"
        else:  # ca cuoi cua tang le
            r["split"] = extra_side

COLS = ["id", "ten", "adb_url", "rodden", "gioi_tinh", "ngay_sinh", "gio_sinh_dong_ho",
        "mui_gio_lech_chuan", "ten_mui_gio", "noi_sinh", "vi_do", "kinh_do", "co_du_chan_thai_duong",
        "giau_lon", "hon_nhan", "tho", "tai_tieng", "url_giau_lon", "url_hon_nhan", "url_tho",
        "url_tai_tieng", "wikidata_qid", "wikidata_url", "ngay_mat", "split",
        "tru_chan_thai_duong", "tru_gio_dong_ho", "nguon_ca"]

out_dir = MUSE / "shared/datasets"
out_dir.mkdir(parents=True, exist_ok=True)
with open(out_dir / "adb_master_400.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS)
    w.writeheader()
    for r in rows:
        w.writerow({c: r.get(c, "") for c in COLS})

with open(RUN / "excluded.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["nguon", "ten", "ngay_sinh", "ly_do_loai", "chi_tiet", "url"])
    w.writerows(excluded)
    w.writerow(["J0149", "(35 cong ty)", "", "khong phai nguoi - loai khoi mau nguoi", "J0149 MAU la cong ty", ""])

# ---------------- 6. Thong ke split + danh gia tieu chi ----------------
def counts(task):
    c = Counter()
    for r in rows:
        v = r[task]
        if v in ("0", "1"):
            c[(v, r["split"])] += 1
            c[(v, "all")] += 1
        else:
            c[("trong", r["split"])] += 1
    return c

stats = {t: counts(t) for t in ["giau_lon", "hon_nhan", "tho", "tai_tieng"]}
n = len(rows)
n_du = sum(1 for r in rows if r["co_du_chan_thai_duong"] == "1")
lines = ["# THONG_KE_SPLIT J0152 — muse05", "",
         f"- n = {n} (tieu chi done: >= 400) — {'DAT' if n >= 400 else 'KHONG DAT'}",
         f"- co_du_chan_thai_duong=1: {n_du}/{n} = {n_du/n:.1%} (tieu chi: >= 95%) — {'DAT' if n and n_du/n >= 0.95 else 'KHONG DAT'}", "",
         "| Bai toan | lop | train | test | tong | (can >=25 moi ben train/test, >=50 tong) |",
         "|---|---|---|---|---|---|"]
ok_all = n >= 400 and n_du / max(n, 1) >= 0.95
for t in ["giau_lon", "hon_nhan", "tho", "tai_tieng"]:
    for v in ["1", "0"]:
        c = stats[t]
        ok = c[(v, "train")] >= 25 and c[(v, "test")] >= 25 and c[(v, "all")] >= 50
        ok_all = ok_all and ok
        lines.append(f"| {t} | {v} | {c[(v,'train')]} | {c[(v,'test')]} | {c[(v,'all')]} | {'DAT' if ok else 'KHONG DAT'} |")
    lines.append(f"| {t} | trong | {stats[t][('trong','train')]} | {stats[t][('trong','test')]} | {stats[t][('trong','train')]+stats[t][('trong','test')]} | |")
lines += ["", f"KET LUAN TIEU CHI done: {'DAT' if ok_all else 'KHONG DAT -> partial'}",
          f"- Tru tinh lai bang engine: {n_pillars} ca co du; tru gio doi khi dung Chan Thai Duong Thoi: {n_hour_diff}; bat ky tru nao doi: {n_any_diff}.",
          f"- QID khop ngay sinh: {sum(1 for r in rows if r['wikidata_qid'])}/{n}; co gioi tinh: {sum(1 for r in rows if r['gioi_tinh'])}/{n}."]
(RUN / "THONG_KE_SPLIT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
json.dump({"n": n, "n_du": n_du, "n_pillars": n_pillars, "n_hour_diff": n_hour_diff, "n_any_diff": n_any_diff,
           "stats": {t: {str(k): v for k, v in stats[t].items()} for t in stats}, "ok_all": ok_all},
          open(RUN / "build_stats.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
