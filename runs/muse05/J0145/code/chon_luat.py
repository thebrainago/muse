#!/usr/bin/env python3
"""J0145 chọn luật trên train, khóa, chấm test. Kết cục đoản thọ <70 từ J0144 SU_KIEN."""
import csv, json, math, random, sys
from datetime import datetime

def load(p): return list(csv.DictReader(open(p,encoding='utf-8')))
mau={r['id_ca']:r for r in load('MAU.csv')}
dac={r['id_ca']:r for r in load('DAC_TRUNG.csv')}
sk={r['ma_ca']:r for r in load('/home/hatch/fleet/muse/runs/muse05/J0144/SU_KIEN.csv')}
def outcome(ma):
    b=datetime.strptime(mau[ma]['ngay_sinh'],'%Y-%m-%d').date(); r=sk[ma]
    if r['ngay_mat']:
        d=datetime.strptime(r['ngay_mat'],'%Y-%m-%d').date()
        age=d.year-b.year-((d.month,d.day)<(b.month,b.day))
    else: age=int(r['nam_mat'])-b.year
    return 1 if age<70 else 0
cases=[]
for ma in sorted(mau):
    f=dac[ma]
    cases.append({'id':ma,'split':mau[ma]['split'],'out':outcome(ma),
        'luc_xung':int(f['luc_xung']),'luc_che':int(f['luc_che']),'luc_hop':int(f['luc_hop']),
        'che_sach':int(f['che_sach']),'xung_tru_che':int(f['luc_xung'])-int(f['luc_che']),
        'co_xung':int(f['co_xung']),'co_che':int(f['co_che']),'co_hop':int(f['co_hop'])})
train=[c for c in cases if c['split']=='train']; test=[c for c in cases if c['split']=='test']

def rules(sub):
    out=[]
    for feat in ('luc_xung','luc_che','luc_hop','che_sach','xung_tru_che'):
        vals=sorted({c[feat] for c in sub})
        for thr in vals:
            for direc in ('>=','<='):
                out.append((feat,direc,thr))
    for feat in ('co_xung','co_che','co_hop'):
        out.append((feat,'==',1))
    return out
def fired(c,rule):
    feat,direc,thr=rule
    return c[feat]>=thr if direc=='>=' else (c[feat]<=thr if direc=='<=' else c[feat]==thr)
def score(sub,rule):
    f=[c for c in sub if fired(c,rule)]
    if not f: return {'fired':0,'precision':0,'coverage':0}
    tp=sum(c['out'] for c in f)
    return {'fired':len(f),'tp':tp,'precision':tp/len(f),'coverage':len(f)/len(sub)}
def select(sub):
    cand=[]
    for rule in rules(sub):
        s=score(sub,rule)
        if s['fired']>=5: cand.append((s['precision'],s['coverage'],rule,s))
    cand.sort(key=lambda x:(x[0],x[1]),reverse=True)
    return cand
cand=select(train)
best=cand[0]
# hoán vị train lặp chọn luật
rng=random.Random(20261217); outs=[c['out'] for c in train]; ge=0; N=1000
for _ in range(N):
    o=outs[:]; rng.shuffle(o)
    sub=[{**c,'out':o[i]} for i,c in enumerate(train)]
    if select(sub)[0][0]>=best[0]: ge+=1
p_train=(ge+1)/(N+1)
# test locked rule
rule=best[2]; s_test=score(test,rule)
base_test=max(sum(c['out'] for c in test),len(test)-sum(c['out'] for c in test))/len(test)
rng=random.Random(20261217); outs_t=[c['out'] for c in test]; ge=0
for _ in range(10000):
    o=outs_t[:]; rng.shuffle(o)
    sub=[{**c,'out':o[i]} for i,c in enumerate(test)]
    if score(sub,rule)['precision']>=s_test['precision']: ge+=1
p_test=(ge+1)/10001
def wilson(tp,n):
    if n==0: return (0,0)
    z=1.96; p=tp/n; den=1+z*z/n; cen=(p+z*z/(2*n))/den
    half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return (round(cen-half,4),round(cen+half,4))
# binary baselines test + precision-coverage thresholds on locked feature
bin_test={f:score(test,(f,'==',1)) for f in ('co_xung','co_che','co_hop')}
curve=[]
feat,direc,_=rule
for thr in sorted({c[feat] for c in test}):
    s=score(test,(feat,direc,thr))
    if s['fired']: curve.append({'thr':thr,**{k:round(v,4) if isinstance(v,float) else v for k,v in s.items()}})
res={'n_train':len(train),'n_test':len(test),'out1_train':sum(c['out'] for c in train),'out1_test':sum(c['out'] for c in test),
 'rules_tried':len(rules(train)),'best_rule':rule,'train_score':best[3],'p_train_select':round(p_train,4),
 'test_score':s_test,'wilson95':wilson(s_test.get('tp',0),s_test['fired']),'base_test':round(base_test,4),
 'p_test':round(p_test,4),'binary_test':bin_test,'curve':curve,
 'top5_train':[(r[2],r[3]) for r in cand[:5]]}
print(json.dumps(res,ensure_ascii=False,indent=1,default=str))
json.dump(res,open('ket_qua.json','w'),ensure_ascii=False,indent=1,default=str)
# DU_DOAN_TEST + MAU labels
with open('DU_DOAN_TEST.csv','w',newline='',encoding='utf-8') as fh:
    w=csv.writer(fh); w.writerow(['id_ca','luat_ban','du_doan_doan_tho'])
    for c in test: w.writerow([c['id'],1 if fired(c,rule) else 0,1 if fired(c,rule) else ''])
rows=load('MAU.csv')
for r in rows: r['nhan_ket_cuc']=outcome(r['id_ca'])
with open('MAU.csv','w',newline='',encoding='utf-8') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
