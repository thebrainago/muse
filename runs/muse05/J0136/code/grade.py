import json,csv,random
from pathlib import Path
rows=json.load(open('/home/hatch/workspace/J0136/raw/pred.json'))
T=[[1,1,1,0],[1,1,1,0],[1,0,1,0],[0,1,1,1],[0,0,1,0],[0,1,1,1],[0,0,0,1],[0,0,0,1],[1,1,1,0],[0,1,1,1],[0,1,1,1],[0,1,1,0],[1,1,1,0],[0,1,1,0],[1,0,1,0],
[0,1,1,0],[1,1,1,1],[0,1,1,1],[1,1,1,1],[0,1,1,1],[0,1,0,1],[1,1,1,1],[0,1,1,1],[0,1,1,1],[1,1,1,1],[0,1,1,1],[0,1,1,1],[0,1,1,1],[1,1,1,1],[1,1,1,1]]
for r,t in zip(rows,T): r['truth']=t; r['hits']=[r['pred'][j]==t[j] for j in range(4)]
stats={}
for j in range(4):
 p=sum(r['truth'][j] for r in rows)/len(rows); hit=sum(r['hits'][j] for r in rows)/len(rows)
 stats[f'V{j+1}']=dict(p=p,base=max(p,1-p),hit=hit)
overall=sum(sum(r['hits']) for r in rows)/(len(rows)*4)
base=sum(stats[f'V{j+1}']['base'] for j in range(4))/4
rng=random.Random(20261216); perm=[]
preds=[r['pred'] for r in rows]; truths=[r['truth'] for r in rows]
for _ in range(1000):
 idx=list(range(len(rows))); rng.shuffle(idx)
 perm.append(sum(preds[idx[i]][j]==truths[i][j] for i in range(len(rows)) for j in range(4))/(len(rows)*4))
perm.sort(); pmean=sum(perm)/len(perm); p95=perm[int(0.95*len(perm))]; pval=(sum(1 for x in perm if x>=overall)+1)/1001
json.dump(dict(rows=rows,stats=stats,overall=overall,base=base,perm_mean=pmean,perm_p95=p95,p=pval),open('/home/hatch/workspace/J0136/raw/scored.json','w'),ensure_ascii=False,indent=1)
print(stats); print('overall',round(overall,4),'base',round(base,4),'perm',round(pmean,4),round(p95,4),'p',round(pval,4))
out=Path.home()/'workspace/J0136/out'
def url(n): return 'https://en.wikipedia.org/wiki/'+n.replace(' ','_').replace('Brontë','Bront%C3%AB').replace('W._B._Yeats','W._B._Yeats')
with open(out/'NHAN_VAT.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['ma','nhan_vat','gioi','ngay_sinh','gio_sinh','chandra','nguon_url'])
 for r in rows: w.writerow([r['ma'],r['name'],r['sex'],r['date'],'không rõ, Chandra giữa ngày UTC',r['moon'],url(r['name'])])
with open(out/'SU_KIEN.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['ma','nhan_vat','V1_mat_truoc_60','V2_tung_ket_hon','V3_bien_co_30_60','V4_dinh_sau_40','nguon_url'])
 for r in rows: w.writerow([r['ma'],r['name']]+['có' if x else 'không' for x in r['truth']]+[url(r['name'])])
ca=["# CA — 30 ca Vedic mã hóa mù","","Đăng ký trước commit dcb89ca9465a1e10d01e038f181716f2d4ebfda2; nhận định commit 71eed4201897e6fac78877545a939c629c99e61d, sha256 12030e893e7cc50ead8e7a8884be63250605c8e5bdae1905c67d34eb9f9fb1c9. Chandra sidereal Lahiri giữa ngày UTC, không Lagna vì không giờ. Tượng pháp và đảng thế ở mức nhà từ Chandra, chủ nhà, đại vận Vimshottari.",""]
for r in rows:
 ca+=[f"## {r['ma']} {r['name']} ({r['sex']}, {r['date']}, Chandra {r['moon']})","",f"- Nguồn: {url(r['name'])}; điểm V1–V4 {r['scores']}; nhận định {r['pred']}; thật {r['truth']}; trúng {sum(r['hits'])}/4.",""]
(out/'CA.md').write_text("\n".join(ca))
ch=["# CHAM_DIEM","","| Ca | V1 | V2 | V3 | V4 | Trúng |","|---|---|---|---|---|---|"]
for r in rows: ch.append(f"| {r['ma']} {r['name']} | {'✓' if r['hits'][0] else '✗'} | {'✓' if r['hits'][1] else '✗'} | {'✓' if r['hits'][2] else '✗'} | {'✓' if r['hits'][3] else '✗'} | {sum(r['hits'])}/4 |")
(out/'CHAM_DIEM.md').write_text("\n".join(ch)+"\n")
ty=["# TY_LE — Nền và hoán vị","","| Mệnh đề | p thật có | Nền | Trúng |","|---|---|---|---|"]
for j in range(4):
 s=stats[f'V{j+1}']; ty.append(f"| V{j+1} | {s['p']:.1%} | {s['base']:.1%} | {s['hit']:.1%} |")
ty+=["",f"- Gộp trúng {overall:.1%} (120 mệnh đề), nền gộp {base:.1%}.",f"- Hoán vị 1000 lần seed 20261216: trung bình {pmean:.1%}, phân vị 95% {p95:.1%}, p={pval:.3f}.","",f"**Kết luận thẳng: {'vượt nền' if overall>base and pval<0.05 else 'không vượt nền'}.**"]
(out/'TY_LE.md').write_text("\n".join(ty)+"\n")
