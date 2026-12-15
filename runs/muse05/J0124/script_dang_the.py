import json,csv,hashlib,random
from pathlib import Path
pred=json.load(open('/home/hatch/workspace/J0123/raw/pred.json'))
GAN='甲乙丙丁戊己庚辛壬癸'; ZHI='子丑寅卯辰巳午未申酉戌亥'
WX={'甲':'木','乙':'木','丙':'火','丁':'火','戊':'土','己':'土','庚':'金','辛':'金','壬':'水','癸':'水'}
SHENG={'木':'火','火':'土','土':'金','金':'水','水':'木'}; KE={'木':'土','土':'水','水':'火','火':'金','金':'木'}
HIDDEN={'子':'癸','丑':'己癸辛','寅':'甲丙戊','卯':'乙','辰':'戊乙癸','巳':'丙戊庚','午':'丁己','未':'己丁乙','申':'庚壬戊','酉':'辛','戌':'戊辛丁','亥':'壬甲'}
HOP={'子':'丑','丑':'子','寅':'亥','亥':'寅','卯':'戌','戌':'卯','辰':'酉','酉':'辰','巳':'申','申':'巳','午':'未','未':'午'}
XUNG={z:ZHI[(i+6)%12] for i,z in enumerate(ZHI)}
def tt(day,gan):
 dw,gw=WX[day],WX[gan]; same=(GAN.index(day)%2)==(GAN.index(gan)%2)
 if gw==dw: return 'Tỷ' if same else 'Kiếp'
 if SHENG[dw]==gw: return 'Thực' if same else 'Thương'
 if KE[dw]==gw: return 'Thiên Tài' if same else 'Chính Tài'
 if KE[gw]==dw: return 'Thất Sát' if same else 'Chính Quan'
 return 'Thiên Ấn' if same else 'Chính Ấn'
THE=('Tỷ','Kiếp','Chính Ấn','Thiên Ấn'); DUNG=('Chính Tài','Thiên Tài','Chính Quan','Thất Sát')
def side(day,gan):
 t=tt(day,gan); return 1 if t in THE else (-1 if t in DUNG else 0)
rows=[]
for r in pred:
 pil=r['pillars'].split(); gans=[p[0] for p in pil]; zhis=[p[1] for p in pil]; day=gans[2]
 natal=sum(side(day,g) for g in gans+[h for z in zhis for h in HIDDEN[z]])
 yang_year=GAN.index(gans[0])%2==0
 forward=(yang_year and r['sex']=='nam') or ((not yang_year) and r['sex']=='nu')
 # month pillar index in 60 cycle
 mi=[i for i in range(60) if GAN[i%10]==gans[1] and ZHI[i%12]==zhis[1]][0]
 for k in range(9):
  age0=5+10*k; age1=age0+9
  idx=(mi+(k+1 if forward else -(k+1)))%60
  vg,vz=GAN[idx%10],ZHI[idx%12]
  score=natal/3 + 2*side(day,vg) + sum(side(day,h) for h in HIDDEN[vz])
  if vz==HOP[zhis[2]]: score+=1
  if vz==XUNG[zhis[2]]: score-=1
  if vz==HOP[zhis[1]]: score+=1
  if vz==XUNG[zhis[1]]: score-=1
  rows.append(dict(ma=r['ma'],name=r['name'],sex=r['sex'],age0=age0,age1=age1,van=vg+vz,index=round(score,2),pred='thuận' if score>=0 else 'nghịch',natal=natal))
out=Path.home()/'workspace/J0124/out'
with open(out/'NHAN_DINH_TRUOC.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['ma','nhan_vat','tuoi_dai_van','can_chi_van','chi_so_dang_the','du_doan'])
 for r in rows: w.writerow([r['ma'],r['name'],f"{r['age0']}-{r['age1']}",r['van'],r['index'],r['pred']])
json.dump(rows,open('/home/hatch/workspace/J0124/raw/pred.json','w'),ensure_ascii=False,indent=1)
print(len(rows),'van; sha256',hashlib.sha256((out/'NHAN_DINH_TRUOC.csv').read_bytes()).hexdigest())
