#!/usr/bin/env python3
import csv,json,hashlib,datetime,os
base=list(csv.DictReader(open('/home/hatch/fleet/muse/shared/datasets/adb_master_400.csv',encoding='utf-8')))
new=list(csv.DictReader(open('/home/hatch/workspace/J0175/candidates.csv',encoding='utf-8')))+list(csv.DictReader(open('/home/hatch/workspace/J0175/candidates2.csv',encoding='utf-8')))
cols=['id','ten','wikidata_qid','gioi_tinh','ngay_sinh','gio_sinh_dong_ho','noi_sinh','quoc_gia','vi_do','kinh_do','ten_mui_gio','mui_gio_lech_chuan','utc_datetime','rodden','url_nguon_sinh','ngay_mat','tuoi_tho','nghe_nghiep_chinh','linh_vuc_su_nghiep','moc_su_nghiep','url_moc_su_nghiep','giau_lon','url_giau_lon','noi_tieng_lon','url_noi_tieng','so_lan_ket_hon','so_lan_ly_hon','url_hon_nhan','nguyen_nhan_mat_som','url_nguyen_nhan','nguon_ca','split']
rows=[]; prov=[]
for r in base:
    utc=''
    if r['mui_gio_lech_chuan'] and r['gio_sinh_dong_ho']:
        dt=datetime.datetime.fromisoformat(r['ngay_sinh']+'T'+r['gio_sinh_dong_ho'])-datetime.timedelta(hours=float(r['mui_gio_lech_chuan']))
        utc=dt.strftime('%Y-%m-%dT%H:%M:%SZ')
    tuoi=''
    if len(r['ngay_mat'])==10 and '-00' not in r['ngay_mat']:
        b=datetime.date.fromisoformat(r['ngay_sinh']); d=datetime.date.fromisoformat(r['ngay_mat'])
        tuoi=str(d.year-b.year-((d.month,d.day)<(b.month,b.day)))
    rows.append(dict(id=r['id'],ten=r['ten'],wikidata_qid=r['wikidata_qid'],gioi_tinh=r['gioi_tinh'],ngay_sinh=r['ngay_sinh'],gio_sinh_dong_ho=r['gio_sinh_dong_ho'],noi_sinh=r['noi_sinh'],quoc_gia=r['noi_sinh'].split(',')[-1].strip(),vi_do=r['vi_do'],kinh_do=r['kinh_do'],ten_mui_gio=r['ten_mui_gio'],mui_gio_lech_chuan=r['mui_gio_lech_chuan'],utc_datetime=utc,rodden=r['rodden'],url_nguon_sinh=r['adb_url'],ngay_mat=r['ngay_mat'],tuoi_tho=tuoi,nghe_nghiep_chinh='',linh_vuc_su_nghiep='',moc_su_nghiep='',url_moc_su_nghiep='',giau_lon=r['giau_lon'],url_giau_lon=r['url_giau_lon'],noi_tieng_lon=r['tai_tieng'],url_noi_tieng=r['url_tai_tieng'],so_lan_ket_hon='',so_lan_ly_hon='',url_hon_nhan=r['url_hon_nhan'],nguyen_nhan_mat_som='',url_nguyen_nhan='',nguon_ca='master213',split=r['split']))
    prov.append([r['id'],r['nguon_ca'],r['adb_url'],'2026-12-19',r['rodden'],'nen J0152'])
seen={(r['ten'].lower(),r['ngay_sinh']) for r in rows}
i=len(rows)
for r in new:
    if (r['ten'].lower(),r['ngay_sinh']) in seen: continue
    i+=1; ma=f'P{i:04d}'
    split='train' if int(hashlib.sha256(f"J0175-20261219|{ma}".encode()).hexdigest(),16)%2==0 else 'test'
    rows.append(dict(id=ma,ten=r['ten'],wikidata_qid='',gioi_tinh=r['gioi_tinh'],ngay_sinh=r['ngay_sinh'],gio_sinh_dong_ho=r['gio_sinh'],noi_sinh=r['noi_sinh'],quoc_gia=r['noi_sinh'].split(',')[-1].strip(),vi_do=r['vi_do'],kinh_do=r['kinh_do'],ten_mui_gio='',mui_gio_lech_chuan='',utc_datetime='',rodden=r['rodden'],url_nguon_sinh=r['url'],ngay_mat='',tuoi_tho='',nghe_nghiep_chinh='',linh_vuc_su_nghiep='',moc_su_nghiep='',url_moc_su_nghiep='',giau_lon='',url_giau_lon='',noi_tieng_lon='',url_noi_tieng='',so_lan_ket_hon='',so_lan_ly_hon='',url_hon_nhan='',nguyen_nhan_mat_som='',url_nguyen_nhan='',nguon_ca='mới',split=split))
    prov.append([ma,'vedastro mirror',r['url'],'2026-12-19',r['rodden'],'badge Rodden AA tren trang; chua doi chieu ADB goc'])
out='/home/hatch/workspace/J0175/out'
with open(out+'/DATASET_v3.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); w.writerows(rows)
json.dump(rows,open(out+'/DATASET_v3.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
with open(out+'/PROVENANCE.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['id','nguon','url','ngay_truy_cap','rodden_tren_nguon','ghi_chu']); w.writerows(prov)
from collections import Counter
stats={'n':len(rows),'rodden':dict(Counter(r['rodden'] for r in rows)),'nguon_ca':dict(Counter(r['nguon_ca'] for r in rows)),'split':dict(Counter(r['split'] for r in rows)),
 'giau_lon':dict(Counter(r['giau_lon'] for r in rows)),'noi_tieng_lon':dict(Counter(r['noi_tieng_lon'] for r in rows)),
 'co_toa_do':sum(1 for r in rows if r['vi_do'] and r['kinh_do']),'co_mui_gio':sum(1 for r in rows if r['ten_mui_gio'])}
json.dump(stats,open(out+'/THONG_KE.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(stats)
