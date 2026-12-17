import json,urllib.request,urllib.parse,time,re
BASE='/home/hatch/fleet/muse/runs/muse05/J0148'
rows=[json.loads(l) for l in open(BASE+'/raw2.jsonl',encoding='utf-8')]
def get(u):
    req=urllib.request.Request(u,headers={'User-Agent':'muse05-J0148/1.0'})
    return json.load(urllib.request.urlopen(req,timeout=30))
out=open(BASE+'/raw3.jsonl','w',encoding='utf-8')
for i,r in enumerate(rows):
    title=r.get('wiki_title','')
    rec=dict(ma=r['ma'],qid=r['qid'],nam_mat=r['nam_mat'],wiki_title=title,url_wiki=r.get('url_wiki',''))
    if title:
        try:
            u='https://en.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext=1&format=json&titles='+urllib.parse.quote(title)
            d=get(u); txt=''
            for p in d['query']['pages'].values(): txt=p.get('extract','')
            # sentences with died/killed/death
            sents=re.findall(r'[^.!?]{0,180}(?:died|killed|death)[^.!?]{0,180}\.',txt,re.I)
            rec['death_sentences']=sents[:6]
        except Exception as e:
            rec['err']=str(e)
    out.write(json.dumps(rec,ensure_ascii=False)+'\n'); out.flush()
    if i%20==0: print(i)
    time.sleep(0.12)
out.close(); print('done')
