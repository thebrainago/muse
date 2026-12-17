#!/usr/bin/env python3
"""J0147 dựng MAU.csv, SU_KIEN_HON_NHAN.csv, DAC_TRUNG.csv từ honnhan_raw.txt + KHUNG_MAU J0142.
Phân loại theo DANG_KY_TRUOC.md. Chia mẫu phân tầng (nhãn x giới), seed J0147-20261217."""
import csv, hashlib, json, sys
sys.path.insert(0, '/home/hatch/fleet/muse/runs/muse05/J0147/code')
from honnhan import features, thang_luc

BASE = '/home/hatch/fleet/muse/runs/muse05/J0147'
KHUNG = '/home/hatch/fleet/muse/runs/muse02/J0142/KHUNG_MAU.csv'
SEED = 'J0147-20261217'

def yi(x):
    x = x.strip()
    return int(x) if x.isdigit() else None

khung = {r['ma_ung_vien']: r for r in csv.DictReader(open(KHUNG, encoding='utf-8'))}
raw = {}
for line in open(BASE + '/honnhan_raw.txt', encoding='utf-8'):
    line = line.strip()
    if not line: continue
    parts = [p.strip() for p in line.split(' | ')]
    assert len(parts) == 6, line
    ma, ten, gioi, nammat, honnhan, url = parts
    raw[ma] = dict(ten=ten, gioi=gioi, nammat=nammat, honnhan=honnhan, url=url)
assert set(raw) == set(khung), (set(khung) - set(raw), set(raw) - set(khung))

def parse_marriages(s):
    if s in ('khong_tim_thay', 'chua_cuoi', 'khong_ro'): return []
    out = []
    for chunk in s.split('; '):
        sp, st, en, rs = [x.strip() for x in chunk.split('~')]
        out.append(dict(spouse=sp, start=yi(st), end=yi(en), reason=rs))
    return out

def classify(mars, nammat):
    """Trả (nhan, ly_do_loai). nhan 1=bat on, 0=on dinh, None=loai."""
    if not mars: return None, 'khong_co_du_lieu_hon_nhan'
    if any(m['reason'] == 'ly_hon' for m in mars): return 1, ''
    if len(mars) >= 3: return 1, ''
    if len(mars) != 1: return None, 'hai_hon_nhan_khong_ro_ly_do_ket_thuc'
    m = mars[0]
    if m['start'] is None or m['end'] is None: return None, 'thieu_nam_cuoi_hoac_ket_thuc'
    dur = m['end'] - m['start']
    death_end = m['reason'] in ('mat_vo', 'mat_chong', 'mat_menh_chu') or (
        m['reason'] == 'khong_ro' and nammat == str(m['end']))
    if death_end and dur >= 25: return 0, ''
    return None, 'hon_nhan_duoi_25_nam_chua_phan_loai_duoc'

cases, events, excluded = [], [], []
for ma in sorted(raw):
    r = raw[ma]; k = khung[ma]
    mars = parse_marriages(r['honnhan'])
    nhan, why = classify(mars, r['nammat'])
    for m in mars:
        if m['start']: events.append([ma, 'cuoi', m['start'], r['url']])
        if m['end'] and m['reason'] == 'ly_hon': events.append([ma, 'ly_hon', m['end'], r['url']])
    if nhan is None:
        excluded.append([ma, r['ten'], r['gioi'], why, r['honnhan'], r['url']])
        continue
    cases.append(dict(id=ma, ten=k['ten'], ngay=k['ngay_sinh'], gio=k['gio_sinh'],
                      rodden=k['muc_tin_cay'], url=k['url'], url_hon=r['url'],
                      gioi=r['gioi'], nhan=nhan, nammat=r['nammat']))

# split phân tầng nhãn x giới
from collections import defaultdict
strata = defaultdict(list)
for c in cases: strata[(c['nhan'], c['gioi'])].append(c)
for key, lst in strata.items():
    for c in lst:
        h = int(hashlib.sha256(f"{SEED}|{c['id']}".encode()).hexdigest(), 16)
        c['split'] = 'train' if h % 2 == 0 else 'test'

feat_rows = []
for c in cases:
    f = features(c['ngay'], c['gio'], c['gioi'])
    tl = thang_luc(c['ngay'], c['gio'])
    f.update(tl)
    c['feat'] = f
    feat_rows.append([c['id'], c['gioi'], c['nhan'], c['split']] +
                     [f[k] for k in ('db_xung','db_hinh','db_hai','db_pha','db_hop','db_phuc_am','can_day_phuc_am',
                                     'sao_n','sao_trong_nhat_chi','sao_nhap_mo','db_la_mo_sao','sao_bi_hop_di',
                                     'ty_kiep_tranh_tai','hon_tap_quan_sat','luc_hop','luc_xung','co_xung')] +
                     [f['tu_tru']])

with open(BASE + '/MAU.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh)
    w.writerow(['id_ca','ten','ngay_sinh','gio_sinh','hang_rodden','gioi','split','nhan_ket_cuc','url_nguon_sinh','url_nguon_hon_nhan','nam_mat'])
    for c in cases:
        w.writerow([c['id'], c['ten'], c['ngay'], c['gio'], c['rodden'], c['gioi'], c['split'], c['nhan'], c['url'], c['url_hon'], c['nammat']])
with open(BASE + '/SU_KIEN_HON_NHAN.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['id_ca','loai_su_kien','nam','url_nguon'])
    # chỉ sự kiện của ca phân loại được (câu B chạy trên mẫu)
    ids = {c['id'] for c in cases}
    for e in events:
        if e[0] in ids: w.writerow(e)
with open(BASE + '/DAC_TRUNG.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh)
    w.writerow(['id_ca','gioi','nhan','split','db_xung','db_hinh','db_hai','db_pha','db_hop','db_phuc_am','can_day_phuc_am','sao_n','sao_trong_nhat_chi','sao_nhap_mo','db_la_mo_sao','sao_bi_hop_di','ty_kiep_tranh_tai','hon_tap_quan_sat','luc_hop','luc_xung','co_xung','tu_tru'])
    w.writerows(feat_rows)
with open(BASE + '/excluded.json', 'w', encoding='utf-8') as fh:
    json.dump(excluded, fh, ensure_ascii=False, indent=1)

from collections import Counter
print('classifiable n =', len(cases), Counter(c['nhan'] for c in cases), Counter(c['split'] for c in cases))
print('strata:', {k: (len(v), Counter(c['split'] for c in v)) for k, v in sorted(strata.items())})
print('excluded n =', len(excluded), Counter(e[3] for e in excluded))
print('events in sample =', sum(1 for e in events if e[0] in {c['id'] for c in cases}))
for c in cases: print(c['id'], c['gioi'], 'nhan', c['nhan'], c['split'])
