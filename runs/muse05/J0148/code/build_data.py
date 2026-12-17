#!/usr/bin/env python3
"""J0148 dung MAU/DAC_TRUNG/SU_KIEN tu raw_wikidata.jsonl + khung J0142, theo DANG_KY_TRUOC.
Phan loai nguyen nhan: tu khoa Anh tren nhan P509."""
import csv, hashlib, json, re, sys
sys.path.insert(0,'/home/hatch/fleet/muse/runs/muse05/J0148/code')
from suckhoe import natal, year_features, RULES, fired
BASE='/home/hatch/fleet/muse/runs/muse05/J0148'
KHUNG='/home/hatch/fleet/muse/runs/muse02/J0142/KHUNG_MAU.csv'
SEED='J0148-20261217'
khung={r['ma_ung_vien']:r for r in csv.DictReader(open(KHUNG,encoding='utf-8'))}
raw=[json.loads(l) for l in open(BASE+'/raw_wikidata.jsonl',encoding='utf-8')]
SEVERE_PAT=re.compile(r'traffic collision|road traffic|car accident|car collision|vehicle collision|aviation|aircraft|plane crash|assassinat|homicide|murder|accidental drowning|drowning|train|railway|accident|died while racing',re.I)
# note: 'accident' chung gom ca nhan co accident; tu su/quá lieu loai rieng ben duoi
EXCLUDE_PAT=re.compile(r'suicide|overdose|drug overdose|alcohol|self-inflicted',re.I)
def classify(cause):
    c=cause.strip()
    if not c: return None,'thieu_nguyen_nhan_P509'
    if EXCLUDE_PAT.search(c): return None,'tu_tu_qua_lieu_loai_khoi_mau_chinh'
    if SEVERE_PAT.search(c): return 1,''
    return 0,''
cases=[]; excluded=[]
for rec in raw:
    ma=rec['ma']; k=khung[ma]
    if not rec.get('qid'): excluded.append([ma,k['ten'],'khong_tim_thay_qid_khop_ngay_sinh',rec.get('nguyen_nhan',''),k['url']]); continue
    if not rec.get('nam_mat'): excluded.append([ma,k['ten'],'con_song_khong_co_nam_mat',rec.get('nguyen_nhan',''),f"https://www.wikidata.org/wiki/{rec['qid']}"]); continue
    nhan,why=classify(rec.get('nguyen_nhan',''))
    MANUAL={'UV005':(1,'plane accident 1935 (Wikipedia: died in a plane accident)'),'UV043':(1,'killed in action Iwo Jima 1945 (Wikipedia)'),'UV049':(0,'died of intestinal cancer 2023 (Wikipedia)'),'UV052':(0,'died from cancer 2023 (Wikipedia)')}
    if nhan is None and ma in MANUAL and rec.get('nguyen_nhan','')=='':
        nhan,why_note=MANUAL[ma]; why=''
        rec=dict(rec); rec['nguyen_nhan']='MANUAL-WIKIPEDIA: '+why_note
    if nhan is None: excluded.append([ma,k['ten'],why,rec.get('nguyen_nhan',''),f"https://www.wikidata.org/wiki/{rec['qid']}"]); continue
    gioi_raw=(rec.get('gioi','') or '').lower()
    gioi='nam' if 'male' in gioi_raw and 'female' not in gioi_raw else ('nu' if 'female' in gioi_raw else '')
    if not gioi: excluded.append([ma,k['ten'],'thieu_gioi_P21',rec.get('gioi',''),f"https://www.wikidata.org/wiki/{rec['qid']}"]); continue
    by=int(k['ngay_sinh'][:4]); dy=int(rec['nam_mat'][:4])
    if dy<by+18: excluded.append([ma,k['ten'],'mat_truoc_18_tuoi',rec['nam_mat'],'']); continue
    h=int(hashlib.sha256(f"{SEED}|{ma}".encode()).hexdigest(),16)
    cases.append(dict(id=ma,ten=k['ten'],ngay=k['ngay_sinh'],gio=k['gio_sinh'],rodden=k['muc_tin_cay'],url=k['url'],
                      qid=rec['qid'],url_wd=f"https://www.wikidata.org/wiki/{rec['qid']}",gioi=gioi,nhan=nhan,
                      nammat=dy,ngay_mat=rec['nam_mat'],nguyen_nhan=rec.get('nguyen_nhan',''),
                      split='train' if h%2==0 else 'test'))
from collections import Counter
print('n=',len(cases),Counter((c['nhan'],c['split']) for c in cases),'excluded',len(excluded))
print(Counter(e[2] for e in excluded))
# MAU.csv
with open(BASE+'/MAU.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['id','ten','ngay_sinh','gio_sinh','hang_rodden','url_nguon','url_wikidata','gioi','nhan','nam_mat','nguyen_nhan_P509_en','split'])
    for c in cases: w.writerow([c['id'],c['ten'],c['ngay'],c['gio'],c['rodden'],c['url'],c['url_wd'],c['gioi'],c['nhan'],c['nammat'],c['nguyen_nhan'],c['split']])
with open(BASE+'/SU_KIEN_SUC_KHOE.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['id','ten','nam','loai','nguyen_nhan','url'])
    for c in cases:
        if c['nhan']==1: w.writerow([c['id'],c['ten'],c['nammat'],'chet_tai_nan_bao_luc',c['nguyen_nhan'],c['url_wd']])
with open(BASE+'/excluded.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['id','ten','ly_do_loai','chi_tiet','url']); w.writerows(excluded)
# DAC_TRUNG ca-nguoi (natal) + ca-nam features json for cham
feat_rows=[]; years=[]
for c in cases:
    nat=natal(c['ngay'],c['gio'],c['gioi']); c['nat']=nat
    feat_rows.append([c['id'],c['gioi'],c['nhan'],c['split'],c['nammat'],nat['tu_tru'],nat['loc_chi'],nat['loc_bi_xung'],nat['nhat_chi_bi_pha'],nat['phuc_am_nhat'],nat['luc_hop'],nat['luc_xung']])
    by=int(c['ngay'][:4])
    for Y in range(by+18,c['nammat']+1):
        yf=year_features(nat,c['gioi'],by,Y)
        yf.update(id=c['id'],nam=Y,split=c['split'],nhan_nguoi=c['nhan'],su_kien=1 if (c['nhan']==1 and Y==c['nammat']) else 0)
        years.append(yf)
with open(BASE+'/DAC_TRUNG.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['id','gioi','nhan','split','nam_mat','tu_tru','loc_chi','loc_bi_xung','nhat_chi_bi_pha','phuc_am_nhat','luc_hop','luc_xung']); w.writerows(feat_rows)
with open(BASE+'/years.json','w',encoding='utf-8') as f: json.dump({'cases':[{k:v for k,v in c.items() if k!='nat'} for c in cases],'years':years},f,ensure_ascii=False,indent=1)
print('person-years',len(years),'events',sum(y['su_kien'] for y in years))
