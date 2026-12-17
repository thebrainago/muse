#!/usr/bin/env python3
"""J0144 thống kê theo đăng ký J0142 mục 5: nền đa số, hoán vị 10000 seed 20261220,
phân tầng phụ (a) Lagna ±30 phút, (b) AA/A, (c) giới + khoảng năm sinh, (d) loại giờ tròn."""
import csv, json, random, sys
from datetime import datetime, timedelta
sys.path.insert(0, 'code')
from tho70 import chart, predict_tho70

def load(p): return list(csv.DictReader(open(p, encoding='utf-8')))
nv = {r['ma_ca']: r for r in load('NHAN_VAT.csv')}
dinh = {r['ma_ca']: r for r in load('NHAN_DINH_TRUOC.csv')}
sk = {r['ma_ca']: r for r in load('SU_KIEN.csv')}

def outcome(ma):
    r = sk[ma]
    if not r['nam_mat']: return None
    birth = datetime.strptime(nv[ma]['ngay_sinh'], '%Y-%m-%d').date()
    if r['ngay_mat']:
        death = datetime.strptime(r['ngay_mat'], '%Y-%m-%d').date()
        age = death.year - birth.year - ((death.month, death.day) < (birth.month, birth.day))
    else:
        age = int(r['nam_mat']) - birth.year
    return 1 if age >= 70 else 0

cases = []
for ma in sorted(nv):
    o = outcome(ma)
    if o is None: continue
    cases.append({'ma': ma, 'pred': int(dinh[ma]['du_doan_tho70']), 'out': o,
                  'muc': nv[ma]['muc_tin_cay'], 'gio_tron': int(nv[ma]['gio_tron']),
                  'gioi': sk[ma]['gioi'], 'nam_sinh': int(nv[ma]['ngay_sinh'][:4])})

def stats(sub):
    n = len(sub)
    if n == 0: return {'n': 0}
    hits = sum(c['pred'] == c['out'] for c in sub)
    base = max(sum(c['out'] for c in sub), n - sum(c['out'] for c in sub))
    return {'n': n, 'hits': hits, 'hit_rate': round(hits/n, 4), 'base_n': base,
            'base_rate': round(base/n, 4), 'out1': sum(c['out'] for c in sub),
            'pred1': sum(c['pred'] for c in sub)}

main = stats(cases)
rng = random.Random(20261220)
preds = [c['pred'] for c in cases]; outs = [c['out'] for c in cases]
perm_hits = []
for _ in range(10000):
    p = preds[:]; rng.shuffle(p)
    perm_hits.append(sum(a == b for a, b in zip(p, outs)))
perm_hits.sort()
p_val = (sum(1 for h in perm_hits if h >= main['hits']) + 1) / 10001
main.update({'perm_mean_hits': round(sum(perm_hits)/len(perm_hits), 2),
             'perm_mean_rate': round(sum(perm_hits)/len(perm_hits)/main['n'], 4),
             'perm_p95_hits': perm_hits[int(0.95*len(perm_hits))],
             'perm_p95_rate': round(perm_hits[int(0.95*len(perm_hits))]/main['n'], 4),
             'p': round(p_val, 4),
             'dat': bool(main['hit_rate'] > main['base_rate'] and p_val < 0.05)})

# (a) độ nhạy ±30 phút
sens = {}
for delta in (-30, 30):
    changed = 0; sub = []
    for c in cases:
        r = nv[c['ma']]
        t = datetime.strptime(r['ngay_sinh'] + ' ' + r['gio_sinh'], '%Y-%m-%d %H:%M') + timedelta(minutes=delta)
        ch = chart(t.strftime('%Y-%m-%d'), t.strftime('%H:%M'), r['noi_sinh'])
        pr = predict_tho70(ch)
        changed += (pr != c['pred'])
        sub.append({**c, 'pred': pr})
    sens[f'{delta:+d}'] = {**stats(sub), 'changed': changed}

def cohort(y): return '1850-1899' if y < 1900 else ('1900-1949' if y < 1950 else '1950+')
strata = {
    'AA': stats([c for c in cases if c['muc'] == 'AA']),
    'A': stats([c for c in cases if c['muc'] == 'A']),
    'nam': stats([c for c in cases if c['gioi'] == 'nam']),
    'nu': stats([c for c in cases if c['gioi'] == 'nu']),
    '1850-1899': stats([c for c in cases if cohort(c['nam_sinh']) == '1850-1899']),
    '1900-1949': stats([c for c in cases if cohort(c['nam_sinh']) == '1900-1949']),
    '1950+': stats([c for c in cases if cohort(c['nam_sinh']) == '1950+']),
    'loai_gio_tron': stats([c for c in cases if not c['gio_tron']]),
}
print(json.dumps({'main': main, 'sens': sens, 'strata': strata,
                  'missing_outcome': [ma for ma in sorted(nv) if outcome(ma) is None]},
                 ensure_ascii=False, indent=1))
