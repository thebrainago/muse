#!/usr/bin/env python3
"""J0148 chon bo loc tren train (ca-nam), khoa, ghi DU_DOAN_TEST.csv (truoc cham test)."""
import json, csv, sys
sys.path.insert(0,'/home/hatch/fleet/muse/runs/muse05/J0148/code')
from suckhoe import RULES, fired
BASE='/home/hatch/fleet/muse/runs/muse05/J0148'
D=json.load(open(BASE+'/years.json',encoding='utf-8')); years=D['years']
rows=[]
for r in RULES:
    tr=[y for y in years if y['split']=='train']
    fr=[y for y in tr if fired(r,y)]; hits=sum(y['su_kien'] for y in fr)
    prec=hits/len(fr) if fr else 0; cov=hits/sum(y['su_kien'] for y in tr) if sum(y['su_kien'] for y in tr) else 0
    rows.append((r,len(fr),hits,prec,cov)); print(r,'fired',len(fr),'hits',hits,f'prec={prec:.3f} cov={cov:.3f}')
elig=[x for x in rows if x[1]>=5]
pool=elig if elig else rows
best=sorted(pool,key=lambda x:(-x[3],-x[4],x[0]))[0]
print('LOCKED',best)
with open(BASE+'/train_rules.json','w',encoding='utf-8') as f: json.dump({'rows':rows,'locked':best[0]},f,indent=1)
# DU_DOAN_TEST: tung ca-nam test co ban? Theo giao thuc: du doan cho tung ca test. Ghi tung nguoi test: co ban dung nam mat khong + cac nam ban
test_years=[y for y in years if y['split']=='test']
with open(BASE+'/DU_DOAN_TEST.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['id','split','bo_loc_khoa','cac_nam_ban','so_nam_ban'])
    ids=sorted(set(y['id'] for y in test_years))
    for i in ids:
        ys=[y['nam'] for y in test_years if y['id']==i and fired(best[0],y)]
        w.writerow([i,'test',best[0],';'.join(map(str,ys)),len(ys)])
