import swisseph as swe,csv,hashlib,json,random
from pathlib import Path
swe.set_sid_mode(swe.SIDM_LAHIRI)
P=[("Mary Shelley","nu","1797-08-30"),("Charlotte Brontë","nu","1816-04-21"),("Emily Brontë","nu","1818-07-30"),("George Eliot","nu","1819-11-22"),("Christina Rossetti","nu","1830-12-05"),("Edith Wharton","nu","1862-01-24"),("Willa Cather","nu","1873-12-07"),("Gertrude Stein","nu","1874-02-03"),("Katherine Mansfield","nu","1888-10-14"),("Zora Neale Hurston","nu","1891-01-07"),("Pearl S. Buck","nu","1892-06-26"),("Dorothy Parker","nu","1893-08-22"),("Margaret Mitchell","nu","1900-11-08"),("Daphne du Maurier","nu","1907-05-13"),("Simone Weil","nu","1909-02-03"),
("Herman Melville","nam","1819-08-01"),("Fyodor Dostoevsky","nam","1821-11-11"),("Leo Tolstoy","nam","1828-09-09"),("Anton Chekhov","nam","1860-01-29"),("Joseph Conrad","nam","1857-12-03"),("W. B. Yeats","nam","1865-06-13"),("Rainer Maria Rilke","nam","1875-12-04"),("Thomas Mann","nam","1875-06-06"),("Hermann Hesse","nam","1877-07-02"),("James Joyce","nam","1882-02-02"),("T. S. Eliot","nam","1888-09-26"),("William Faulkner","nam","1897-09-25"),("Ernest Hemingway","nam","1899-07-21"),("George Orwell","nam","1903-06-25"),("Albert Camus","nam","1913-11-07")]
SIGNS=['Mesha','Vrishabha','Mithuna','Karka','Simha','Kanya','Tula','Vrishchika','Dhanu','Makara','Kumbha','Meena']
LORDS=['Mars','Venus','Mercury','Moon','Sun','Mercury','Venus','Mars','Jupiter','Saturn','Saturn','Jupiter']
PLANETS={'Sun':swe.SUN,'Moon':swe.MOON,'Mars':swe.MARS,'Mercury':swe.MERCURY,'Jupiter':swe.JUPITER,'Venus':swe.VENUS,'Saturn':swe.SATURN}
DASHA=[('Ketu',7),('Venus',20),('Sun',6),('Moon',10),('Mars',7),('Rahu',18),('Jupiter',16),('Saturn',19),('Mercury',17)]
def pos(date):
 y,m,d=map(int,date.split('-')); jd=swe.julday(y,m,d,12.0)
 out={}
 for name,code in PLANETS.items():
  lon=swe.calc_ut(jd,code,swe.FLG_SIDEREAL)[0][0]; out[name]=lon
 # Rahu mean node
 out['Rahu']=swe.calc_ut(jd,swe.MEAN_NODE,swe.FLG_SIDEREAL)[0][0]
 out['Ketu']=(out['Rahu']+180)%360
 return out
def sign(lon): return int(lon//30)
def house(planet_sign,moon_sign): return (planet_sign-moon_sign)%12+1
def dashas(moon_lon):
 nak=int(moon_lon//(360/27)); frac=(moon_lon%(360/27))/(360/27)
 order=[DASHA[(nak+i)%9] for i in range(9)]
 age=0; res=[]
 first=order[0][1]*(1-frac); res.append((order[0][0],0,first)); age=first
 for name,yrs in order[1:]+order[:1]:
  res.append((name,age,age+yrs)); age+=yrs
 return res
rows=[]
for i,(name,sex,date) in enumerate(P,1):
 pp=pos(date); ms=sign(pp['Moon']); ss=sign(pp['Sun'])
 H={k:house(sign(v),ms) for k,v in pp.items()}
 ds=dashas(pp['Moon'])
 def dasha_overlap(lords,a,b): return any(n in lords and s<b and e>a for n,s,e in ds)
 v1=sum([H['Saturn']==8,H['Mars'] in (1,7),house(ms,ss) in (6,8,12),dasha_overlap(('Saturn','Mars','Rahu'),50,60)])
 lord7=LORDS[(ms+6)%12]; lord10=LORDS[(ms+9)%12]
 v2=sum([H['Venus'] in (1,4,5,7,9,10),H[lord7] in (1,4,7,10),house(sign(pp['Jupiter']),(ms+6)%12) in (5,7,9)])-(1 if H['Saturn']==7 else 0)
 v3=sum([dasha_overlap(('Saturn','Rahu','Ketu'),30,60),H['Mars']==8,H['Saturn'] in (1,7)])
 v4=sum([H[lord10] in (1,4,5,7,9,10),H['Saturn'] in (10,11),dasha_overlap(('Jupiter','Venus'),40,80)])
 pred=[1 if v1>=2 else 0,1 if v2>=1 else 0,1 if v3>=2 else 0,1 if v4>=2 else 0]
 rows.append(dict(ma=f'NV{i:02d}',name=name,sex=sex,date=date,moon=SIGNS[ms],sun=SIGNS[ss],houses=H,scores=[v1,v2,v3,v4],pred=pred,dashas=[(n,round(s,1),round(e,1)) for n,s,e in ds]))
out=Path.home()/'workspace/J0136/out'
with open(out/'NHAN_DINH_TRUOC.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['ma','ngay_sinh','chandra','mat_troi','V1_mat_truoc_60','V2_tung_ket_hon','V3_bien_co_30_60','V4_dinh_sau_40','diem'])
 for r in rows: w.writerow([r['ma'],r['date'],r['moon'],r['sun']]+['có' if x else 'không' for x in r['pred']]+['/'.join(map(str,r['scores']))])
json.dump(rows,open('/home/hatch/workspace/J0136/raw/pred.json','w'),ensure_ascii=False,indent=1)
print('sha256',hashlib.sha256((out/'NHAN_DINH_TRUOC.csv').read_bytes()).hexdigest())
for r in rows: print(r['ma'],r['name'],r['moon'],r['scores'],r['pred'])
