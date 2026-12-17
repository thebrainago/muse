#!/usr/bin/env python3
"""J0148 dot 2: voi ca da mat thieu P509, lay enwiki title tu Wikidata sitelinks,
fetch extract (dau bai) va tim cau co tu khoa nguyen nhan. Ghi raw2.jsonl de doi chieu thu cong."""
import csv, json, urllib.request, urllib.parse, time, re
BASE='/home/hatch/fleet/muse/runs/muse05/J0148'
KHUNG='/home/hatch/fleet/muse/runs/muse02/J0142/KHUNG_MAU.csv'
khung={r['ma_ung_vien']:r for r in csv.DictReader(open(KHUNG,encoding='utf-8'))}
raw=[json.loads(l) for l in open(BASE+'/raw_wikidata.jsonl',encoding='utf-8')]
def get(u):
    req=urllib.request.Request(u,headers={'User-Agent':'muse05-J0148/1.0'})
    return json.load(urllib.request.urlopen(req,timeout=30))
def get_text(u):
    req=urllib.request.Request(u,headers={'User-Agent':'muse05-J0148/1.0'})
    return urllib.request.urlopen(req,timeout=30).read().decode('utf-8','ignore')
targets=[r for r in raw if r.get('qid') and r.get('nam_mat') and not r.get('nguyen_nhan')]
print('targets',len(targets))
out=open(BASE+'/raw2.jsonl','w',encoding='utf-8')
for i,r in enumerate(targets):
    rec=dict(ma=r['ma'],qid=r['qid'],nam_mat=r['nam_mat'])
    try:
        e=get(f"https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=sitelinks&languages=en&ids={r['qid']}")
        title=e['entities'][r['qid']].get('sitelinks',{}).get('enwiki',{}).get('title','')
        rec['wiki_title']=title
        if title:
            u='https://en.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext=1&exintro=1&format=json&titles='+urllib.parse.quote(title)
            d=get(u); pages=d['query']['pages']; txt=''
            for p in pages.values(): txt=p.get('extract','')
            rec['extract_head']=txt[:1200].replace('\n',' ')
            rec['url_wiki']='https://en.wikipedia.org/wiki/'+urllib.parse.quote(title.replace(' ','_'))
    except Exception as ex:
        rec['err']=str(ex)
    out.write(json.dumps(rec,ensure_ascii=False)+'\n'); out.flush()
    if i%10==0: print(i,r['ma'],rec.get('wiki_title'))
    time.sleep(0.15)
out.close(); print('done')
