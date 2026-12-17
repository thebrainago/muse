#!/usr/bin/env python3
"""J0148: lay nam mat P570, nguyen nhan P509, gioi P21 tu Wikidata cho khung J0142.
Tim QID qua Astro-Databank URL ten? Dung wbsearchentities theo ten (khop). Ghi raw jsonl."""
import csv, json, urllib.request, urllib.parse, time, sys
KHUNG='/home/hatch/fleet/muse/runs/muse02/J0142/KHUNG_MAU.csv'
OUT='/home/hatch/fleet/muse/runs/muse05/J0148/raw_wikidata.jsonl'
def get(u):
    req=urllib.request.Request(u,headers={'User-Agent':'muse05-J0148/1.0'})
    return json.load(urllib.request.urlopen(req,timeout=30))
def label(qid):
    if not qid: return ''
    try:
        e=get(f'https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=labels&languages=en&ids={qid}')
        return e['entities'][qid].get('labels',{}).get('en',{}).get('value','')
    except Exception as ex:
        return f'ERR:{ex}'
rows=list(csv.DictReader(open(KHUNG,encoding='utf-8')))
with open(OUT,'w',encoding='utf-8') as fh:
    for i,r in enumerate(rows):
        rec=dict(ma=r['ma_ung_vien'],ten=r['ngay_sinh'] and r['ten'])
        try:
            s=get('https://www.wikidata.org/w/api.php?action=wbsearchentities&format=json&language=en&type=item&limit=5&search='+urllib.parse.quote(r['ten']))
            cands=s.get('search',[])
            found=None
            for cand in cands:
                e=get(f"https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=claims|labels|claims&languages=en&ids={cand['id']}")
                ent=e['entities'][cand['id']]; c=ent.get('claims',{})
                # check birth date match if available
                def times(p):
                    out=[]
                    for cl in c.get(p,[]):
                        v=cl.get('mainsnak',{}).get('datavalue',{}).get('value',{})
                        if isinstance(v,dict) and 'time' in v: out.append(v['time'][1:11])
                    return out
                b=times('P569')
                if b and b[0][:10]!=r['ngay_sinh']:
                    continue
                found=(cand['id'],ent,c,times)
                break
            if not found:
                rec.update(qid='',nam_mat='',nguyen_nhan='',gioi='')
            else:
                qid,ent,c,times=found
                causes=[]
                for cl in c.get('P509',[]):
                    v=cl.get('mainsnak',{}).get('datavalue',{}).get('value',{})
                    if isinstance(v,dict): causes.append(v.get('id',''))
                cause_labels=[label(x) for x in causes]
                sexes=[]
                for cl in c.get('P21',[]):
                    v=cl.get('mainsnak',{}).get('datavalue',{}).get('value',{})
                    if isinstance(v,dict): sexes.append(v.get('id',''))
                sex_labels=[label(x) for x in sexes]
                rec.update(qid=qid,nam_mat=(times('P570') or [''])[0],nguyen_nhan=';'.join(cause_labels),nguyen_nhan_qid=';'.join(causes),gioi=';'.join(sex_labels))
        except Exception as ex:
            rec.update(qid='',nam_mat='',nguyen_nhan=f'ERR {ex}',gioi='')
        fh.write(json.dumps(rec,ensure_ascii=False)+'\n'); fh.flush()
        if i%20==0: print(i,rec)
        time.sleep(0.12)
print('done')
