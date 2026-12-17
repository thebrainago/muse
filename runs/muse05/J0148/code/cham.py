#!/usr/bin/env python3
"""J0148 cham test mot lan: precision/coverage/Wilson/nen/p hoan vi (xao nam su kien trong doi tung nguoi test)."""
import json, random, math, sys
sys.path.insert(0,'/home/hatch/fleet/muse/runs/muse05/J0148/code')
from suckhoe import RULES, fired
BASE='/home/hatch/fleet/muse/runs/muse05/J0148'
D=json.load(open(BASE+'/years.json',encoding='utf-8')); years=D['years']; cases=D['cases']
locked=json.load(open(BASE+'/train_rules.json',encoding='utf-8'))['locked']
def wilson(h,n):
    if n==0: return (0,0,0)
    z=1.96; p=h/n; den=1+z*z/n; c=(p+z*z/(2*n))/den; hwh=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return p,max(0,c-hwh),min(1,c+hwh)
def score(rule,ys,event_year_by_id):
    fr=[y for y in ys if fired(rule,y)]; hits=sum(1 for y in fr if event_year_by_id.get(y['id'])==y['nam'])
    nev=sum(1 for y in ys if event_year_by_id.get(y['id'])==y['nam'])
    return len(fr),hits,(hits/len(fr) if fr else 0),(hits/nev if nev else 0)
test=[y for y in years if y['split']=='test']; train=[y for y in years if y['split']=='train']
ev={c['id']:(c['nammat'] if c['nhan']==1 else None) for c in cases}
out={'locked':locked}
for name,ys in [('train',train),('test',test),('all',years)]:
    f,h,p,cov=score(locked,ys,ev); prec,wlo,whi=wilson(h,f)
    nen=sum(1 for y in ys if ev.get(y['id'])==y['nam'])/len(ys) if ys else 0
    out[name]={'n_nam':len(ys),'fired':f,'hits':h,'precision':p,'wilson_lo':wlo,'wilson_hi':whi,'coverage':cov,'nen':nen,'su_kien':sum(1 for y in ys if ev.get(y['id'])==y['nam'])}
    print(name,out[name])
# tat ca bo loc tren test (mo ta, khong chon lai)
out['all_rules_test']={}
for r in RULES:
    f,h,p,cov=score(r,test,ev); out['all_rules_test'][r]={'fired':f,'hits':h,'precision':p,'coverage':cov}
# hoan vi: xao nam su kien trong doi moi nguoi test nhan1 (18..nammat)
rng=random.Random(20261217)
test_cases=[c for c in cases if c['split']=='test' and c['nhan']==1]
fired_by_id={}
for c in cases:
    if c['split']!='test': continue
    fired_by_id[c['id']]=[y['nam'] for y in test if y['id']==c['id'] and fired(locked,y)]
obs=out['test']['precision']; cnt=0; N=2000
for _ in range(N):
    hits=0; tot=0
    for c in test_cases:
        by=int(c['ngay'][:4]); fake=rng.randint(by+18,c['nammat'])
        tot+=len(fired_by_id[c['id']]); hits+= 1 if fake in fired_by_id[c['id']] else 0
    p_fake=hits/tot if tot else 0
    if p_fake>=obs: cnt+=1
out['perm_p']=(cnt+1)/(N+1); out['perm_N']=N
# ca-nguoi phu: nguoi nhan1 test duoc ban dung nam mat / tong nhan1 test; precision nguoi: trong so nguoi co it nhat 1 lan ban, ty le nhan1 va ban dung nam
tp=sum(1 for c in test_cases if c['nammat'] in fired_by_id.get(c['id'],[]))
out['ca_nguoi']={'n1_test':len(test_cases),'ban_dung_nam':tp,'coverage_nguoi':tp/len(test_cases) if test_cases else 0}
print(out['ca_nguoi'],'perm_p',out['perm_p'])
json.dump(out,open(BASE+'/results.json','w',encoding='utf-8'),indent=1,ensure_ascii=False)
