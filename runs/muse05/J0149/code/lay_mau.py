#!/usr/bin/env python3
"""Mẫu công ty cố định tên, ngày thành lập/giải thể Wikidata P571/P576 (SPARQL 429 nên dùng API entity)."""
import json,urllib.request,urllib.parse,csv,hashlib,time
DISSOLVED=['Enron','Lehman Brothers','Bear Stearns','Washington Mutual','Sears Holdings','Toys "R" Us','Blockbuster LLC','Borders Group','Circuit City','RadioShack','Pan American World Airways','Trans World Airlines','Eastern Air Lines','F. W. Woolworth Company','Montgomery Ward','Compaq','Sun Microsystems','Netscape','Arthur Andersen','WorldCom','Texaco','Amoco','Merrill Lynch','Countrywide Financial','General Growth Properties','Chrysler Financial','Delphi Corporation','LyondellBasell','MF Global','Hostess Brands']
ALIVE=['Apple Inc.','Microsoft','Amazon','Alphabet Inc.','Meta Platforms','Berkshire Hathaway','JPMorgan Chase','Walmart','ExxonMobil','Chevron Corporation','Pfizer','The Coca-Cola Company','PepsiCo','McDonald\'s','The Walt Disney Company','Nike, Inc.','IBM','Intel','Cisco','Oracle Corporation','Salesforce','Adobe Inc.','Netflix','Tesla, Inc.','Boeing','Ford Motor Company','General Motors','AT&T','Verizon','Home Depot']
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'muse05-J0149/1.0'}),timeout=30))
def fetch(name):
    s=get('https://www.wikidata.org/w/api.php?action=wbsearchentities&format=json&language=en&type=item&limit=3&search='+urllib.parse.quote(name))
    for cand in s.get('search',[]):
        e=get(f"https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=claims|labels&languages=en&ids={cand['id']}")
        ent=e['entities'][cand['id']]; c=ent.get('claims',{})
        def times(p):
            out=[]
            for cl in c.get(p,[]):
                v=cl.get('mainsnak',{}).get('datavalue',{}).get('value',{})
                if isinstance(v,dict) and v.get('precision',0)>=11: out.append(v['time'][1:11])
            return sorted(out)
        inc=times('P571')
        if inc:
            return {'qid':cand['id'],'ten':ent.get('labels',{}).get('en',{}).get('value',name),
                    'ngay_thanh_lap':inc[0],'ngay_giai_the':(times('P576') or [''])[0]}
    return None
out=[]
for label,names in [(1,DISSOLVED),(0,ALIVE)]:
    for name in names:
        v=fetch(name); time.sleep(0.15)
        print(name,v)
        if not v: continue
        ma=f"D{len(out)+1:03d}"
        split='train' if int(hashlib.sha256(f'J0149-20261217|{ma}'.encode()).hexdigest(),16)%2==0 else 'test'
        out.append({'id_ca':ma,'ten':v['ten'],'ngay_thanh_lap':v['ngay_thanh_lap'],'ngay_giai_the':v['ngay_giai_the'],
                    'url':f"https://www.wikidata.org/wiki/{v['qid']}",'split':split,'nhan_ket_cuc':label})
with open('MAU.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
with open('SU_KIEN_CONG_TY.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['id_ca','ten','nam','loai','url'])
    for r in out:
        if r['ngay_giai_the']: w.writerow([r['id_ca'],r['ten'],r['ngay_giai_the'][:4],'giai_the',r['url']])
from collections import Counter; print(Counter((r['nhan_ket_cuc'],r['split']) for r in out),len(out))
