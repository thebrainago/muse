#!/usr/bin/env python3
"""J0147 chấm test câu A (một lần, sau khóa) + câu B ứng kỳ. In JSON."""
import csv, json, math, random, sys
sys.path.insert(0, '/home/hatch/fleet/muse/runs/muse05/J0147/code')
from honnhan import timing_hit
from chon_luat import fired, RULES

BASE = '/home/hatch/fleet/muse/runs/muse05/J0147'
rows = list(csv.DictReader(open(BASE + '/DAC_TRUNG.csv', encoding='utf-8')))
for r in rows:
    for k in r:
        if k not in ('id_ca', 'gioi', 'split', 'tu_tru'):
            r[k] = int(r[k])
mau = {r['id_ca']: r for r in csv.DictReader(open(BASE + '/MAU.csv', encoding='utf-8'))}
train = [r for r in rows if r['split'] == 'train']
test = [r for r in rows if r['split'] == 'test']

def wilson(tp, n):
    if n == 0: return (0.0, 1.0)
    z = 1.96; p = tp / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    h = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return (max(0.0, c-h), min(1.0, c+h))

def select(sub):
    min_f = max(8, int(0.15*len(sub) + 0.999))
    cand = []
    for rule in RULES:
        f = [r for r in sub if fired(r, rule)]
        if len(f) >= min_f:
            tp = sum(r['nhan'] for r in f)
            cand.append((-(tp/len(f)), -(len(f)/len(sub)), rule))
    return sorted(cand)[0][2] if cand else None

def prec_on(sub, rule):
    if not rule: return 0.0, 0, 0
    f = [r for r in sub if fired(r, rule)]
    if not f: return 0.0, 0, 0
    tp = sum(r['nhan'] for r in f)
    return tp/len(f), len(f), tp

lock = select(train)
obs_prec, obs_fired, obs_tp = prec_on(test, lock)
nen = max(sum(r['nhan'] for r in test), len(test) - sum(r['nhan'] for r in test)) / len(test)
lo, hi = wilson(obs_tp, obs_fired)
rng = random.Random(20261217)
labels = [r['nhan'] for r in rows]
cnt = 0; N = 2000
for _ in range(N):
    perm = labels[:]; rng.shuffle(perm)
    for r, y in zip(rows, perm): r['nhan'] = y
    pr = prec_on([r for r in rows if r['split'] == 'test'], select(train))[0]
    if pr >= obs_prec: cnt += 1
for r, y in zip(rows, labels): r['nhan'] = y
pA = cnt / N

# ---- Câu B
events = list(csv.DictReader(open(BASE + '/SU_KIEN_HON_NHAN.csv', encoding='utf-8')))
def event_hits(evlist, year_override=None):
    hits = []
    for i, e in enumerate(evlist):
        m = mau[e['id_ca']]
        y = int(e['nam']) if year_override is None else year_override[i]
        h = timing_hit(m['ngay_sinh'], m['gio_sinh'], m['gioi'], y, None)
        hits.append(h)
    return hits

def baseline_rate(subject_ids):
    rates = []
    for sid in subject_ids:
        m = mau[sid]; by = int(m['ngay_sinh'][:4])
        end = by + 60
        if m['nam_mat'].isdigit(): end = min(end, int(m['nam_mat']))
        years = list(range(by+18, end+1))
        if not years: continue
        h = sum(timing_hit(m['ngay_sinh'], m['gio_sinh'], m['gioi'], y, None)['any'] for y in years)
        rates.append(h/len(years))
    return sum(rates)/len(rates) if rates else 0.0

def b_stats(evlist):
    hits = event_hits(evlist)
    n = len(evlist)
    out = {'n_events': n}
    for t in ('T1','T2','T3','T4','T5','any'):
        out[t] = sum(h[t] for h in hits) / n if n else 0.0
    out['baseline_any'] = baseline_rate(sorted({e['id_ca'] for e in evlist}))
    return out

test_ids = {r['id_ca'] for r in test}
ev_test = [e for e in events if e['id_ca'] in test_ids]
b_test = b_stats(ev_test)
b_all = b_stats(events)
# hoán vị B trên test: xáo năm sự kiện giữa các mệnh chủ cùng giới
rng2 = random.Random(20261217)
obs_any = b_test['any']; cntB = 0
by_sex = {}
for s in ('nam', 'nu'):
    by_sex[s] = [e for e in ev_test if mau[e['id_ca']]['gioi'] == s]
for _ in range(2000):
    years_by_sex = {s: [int(e['nam']) for e in v] for s, v in by_sex.items()}
    for s in years_by_sex: rng2.shuffle(years_by_sex[s])
    hits = 0
    for s, v in by_sex.items():
        hs = event_hits(v, years_by_sex[s])
        hits += sum(h['any'] for h in hs)
    if ev_test and hits/len(ev_test) >= obs_any: cntB += 1
pB = cntB/2000 if ev_test else 1.0

res = dict(lock=lock, n_test=len(test), fired=obs_fired, tp=obs_tp,
           precision=obs_prec, coverage=obs_fired/len(test),
           wilson=[lo, hi], nen=nen, pA=pA,
           B_test=b_test, B_all=b_all, pB=pB,
           train_n=len(train), train_unstable=sum(r['nhan'] for r in train))
print(json.dumps(res, ensure_ascii=False, indent=1))
json.dump(res, open(BASE + '/results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
