#!/usr/bin/env python3
"""J0150 chọn bộ lọc trên phát triển J0145+J0149, chấm xác nhận."""
import csv,json,math,random,itertools
def load(p): return list(csv.DictReader(open(p,encoding='utf-8')))
def dev_cases():
    out=[]
    for job,path in [('J0145','/home/hatch/fleet/muse/runs/muse05/J0145'),('J0149','/home/hatch/fleet/muse/runs/muse05/J0149')]:
        mau={r['id_ca']:r for r in load(path+'/MAU.csv')}
        for r in load(path+'/DAC_TRUNG.csv'):
            out.append({'job':job,'id':r['id_ca'],'out':int(mau[r['id_ca']]['nhan_ket_cuc']),
                        **{k:int(r[k]) for k in ('luc_che','luc_hop','luc_xung','che_sach','co_che','co_hop','co_xung')}})
    return out
def conds(sub):
    out=[]
    for feat in ('luc_hop','luc_xung','luc_che','che_sach'):
        for thr in sorted({c[feat] for c in sub}):
            for d in ('>=','<='): out.append((feat,d,thr))
    return out
def fire(c,cond):
    f,d,t=cond; return c[f]>=t if d=='>=' else c[f]<=t
def score(sub,rule):
    f=[c for c in sub if all(fire(c,x) for x in rule)]
    if not f: return {'fired':0,'tp':0,'precision':0,'coverage':0}
    tp=sum(c['out'] for c in f)
    return {'fired':len(f),'tp':tp,'precision':tp/len(f),'coverage':len(f)/len(sub)}
def select(sub):
    cs=conds(sub); cand=[]
    rules=[(c,) for c in cs]+[tuple(x) for x in itertools.combinations(cs,2) if x[0][0]!=x[1][0]]
    for rule in rules:
        s=score(sub,rule)
        if s['fired']>=10: cand.append((s['precision'],s['coverage'],rule,s))
    cand.sort(key=lambda x:(x[0],x[1]),reverse=True)
    return cand,len(rules)
if __name__=='__main__':
    dev=dev_cases(); cand,n=select(dev)
    print('dev',len(dev),'out1',sum(c['out'] for c in dev),'rules',n)
    for r in cand[:5]: print(r[2],r[3])
    json.dump({'rule':cand[0][2],'dev':cand[0][3],'rules':n},open('/home/hatch/workspace/J0150/dev.json','w'),default=str)
