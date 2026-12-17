#!/usr/bin/env python3
"""J0148 dac trung suc khoe/tai nan Manh Phai theo DANG_KY_TRUOC.md. Tu tru sxtwl."""
import sxtwl
STEMS="甲乙丙丁戊己庚辛壬癸"; BRANCHES="子丑寅卯辰巳午未申酉戌亥"
STEM_EL=[0,0,1,1,2,2,3,3,4,4]; BR_EL=[4,2,0,0,2,1,1,2,3,3,2,4]
HIDDEN={0:[9],1:[5,9,7],2:[0,2,4],3:[1],4:[4,1,9],5:[2,6,4],6:[3,5],7:[5,3,1],8:[6,8,4],9:[7],10:[4,7,3],11:[8,0]}
KE={0:2,2:4,4:1,1:3,3:0}; SHENG={0:1,1:2,2:3,3:4,4:0}
MO={0:7,1:10,2:4,3:1,4:4}
STEM_HE={(0,5),(1,6),(2,7),(3,8),(4,9)}
BR_HE={(0,1),(2,11),(3,10),(4,9),(5,8),(6,7)}
BR_XUNG={(0,6),(1,7),(2,8),(3,9),(4,10),(5,11)}
BR_HAI={(0,7),(1,6),(2,5),(3,4),(8,11),(9,10)}
BR_PHA={(0,9),(1,4),(2,11),(3,6),(5,8),(7,10)}
def _ps(a,b,c): return {(a,b),(a,c),(b,c)}
BR_HINH=_ps(1,7,10)|_ps(2,5,8)|{(0,3)}
LOC={0:2,1:3,2:5,3:6,4:5,5:6,6:8,7:9,8:11,9:0}
# truong sinh: sinh chi theo hanh, thu tu 12 buoc thuan
SINH={0:11,1:2,2:2,3:5,4:8}
def pillars(date,time):
    y,m,d=map(int,date.split('-')); hh=int(time.split(':')[0])
    day=sxtwl.fromSolar(y,m,d); gz=[day.getYearGZ(),day.getMonthGZ(),day.getDayGZ()]
    stems=[g.tg for g in gz]; branches=[g.dz for g in gz]
    hb=((hh+1)//2)%12; hs=((stems[2]%5)*2+hb)%10
    stems.append(hs); branches.append(hb); return stems,branches
def year_pillar(y):
    g=sxtwl.fromSolar(y,6,1).getYearGZ(); return g.tg,g.dz
def thang_luc(stems,branches):
    def score(i,j,el_i):
        s=2; dist=abs(i-j); s+=2 if dist==1 else (1 if dist==2 else 0)
        mel=BR_EL[branches[1]]
        if el_i==mel or SHENG[mel]==el_i: s+=1
        elif KE[mel]==el_i: s-=1
        if i>=2 or j>=2: s+=1
        sup=sum(1 for k in range(4) if k not in (i,j) and STEM_EL[stems[k]]==el_i); s+=min(sup,2); return s
    hop=xung=0
    for i in range(4):
        for j in range(i+1,4):
            if tuple(sorted((stems[i],stems[j]))) in STEM_HE: hop+=score(i,j,STEM_EL[stems[i]])
            p=tuple(sorted((branches[i],branches[j])))
            if p in BR_HE: hop+=score(i,j,BR_EL[branches[i]])
            if p in BR_XUNG: xung+=score(i,j,BR_EL[branches[i]])
    return hop,xung
def stage_of(dm_el, dm_yang, br):
    # stage index 0=sinh ... 10=tu, 11=tuyet? sequence: sinh truong quan dai lam quan de vuong suy benh tu mo tuyet thai duong
    start=SINH[dm_el]; step=1 if dm_yang else -1
    idx=((br-start)*step)%12
    return idx  # 0 sinh,1 truong,2 quan,3 dai,4 lamquan,5 de vuong,6 suy,7 benh,8 tu,9 mo,10 tuyet,11 thai
def natal(date,time,gioi):
    stems,branches=pillars(date,time); dm=stems[2]; dm_el=STEM_EL[dm]; db=branches[2]
    loc=LOC[dm]; others=[branches[i] for i in (0,1,3)]
    def rel(pairs,selfh=False):
        for o in others:
            if tuple(sorted((db,o))) in pairs: return 1
        return 1 if (selfh and db in others) else 0
    hop,xung=thang_luc(stems,branches)
    out={'tu_tru':' '.join(STEMS[stems[k]]+BRANCHES[branches[k]] for k in range(4)),
         'loc_chi':BRANCHES[loc],
         'loc_bi_xung':1 if any(tuple(sorted((loc,o))) in BR_XUNG for o in others) else 0,
         'nhat_chi_bi_pha':1 if (rel(BR_XUNG) or rel(BR_HINH,True) or rel(BR_HAI) or rel(BR_PHA)) else 0,
         'phuc_am_nhat':1 if (db in others or dm in [stems[i] for i in (0,1,3)]) else 0,
         'luc_hop':hop,'luc_xung':xung,'co_xung':1 if xung else 0,
         '_dm':dm,'_dm_el':dm_el,'_db':db,'_loc':loc,'_stems':stems,'_branches':branches}
    return out
def year_features(nat, gioi, birth_year, year):
    dm=nat['_dm']; dm_el=nat['_dm_el']; db=nat['_db']; loc=nat['_loc']
    ys,yb=year_pillar(year)
    # dai van approx
    can_year=nat['_stems'][0]; yang_year=(can_year%2==0)
    shun = (gioi=='nam' and yang_year) or (gioi=='nu' and not yang_year)
    k=max(0,(year-birth_year)//10)
    month_br=nat['_branches'][1]
    dv_br=(month_br + (k if shun else -k))%12
    idx=stage_of(dm_el, dm%2==0, dv_br)
    can_main=HIDDEN[db][0]
    return {
      'ln_xung_nhat_chi':1 if tuple(sorted((yb,db))) in BR_XUNG else 0,
      'ln_xung_loc':1 if tuple(sorted((yb,loc))) in BR_XUNG else 0,
      'ln_trung_nhat_chi':1 if yb==db else 0,
      'ln_xung_can':1 if any(tuple(sorted((yb,b))) in BR_XUNG for b in nat['_branches'] if dm in HIDDEN[b]) else 0,
      'ln_hop_nhat_chi':1 if tuple(sorted((yb,db))) in BR_HE else 0,
      'dv_tu_tuyet_mo':1 if idx in (8,9,10) else 0,
      'dv_mo':1 if idx==9 else 0,
      'dv_chi':BRANCHES[dv_br],'dv_stage_idx':idx,
      'loc_bi_xung':nat['loc_bi_xung'],'nhat_chi_bi_pha':nat['nhat_chi_bi_pha'],
      'phuc_am_nhat':nat['phuc_am_nhat'],'luc_hop':nat['luc_hop'],'luc_xung':nat['luc_xung']}
# filters R01-R12 as registered
def fired(rule,f):
    g=lambda k:f.get(k,0)
    return {
 'R01': g('ln_xung_loc') and g('dv_tu_tuyet_mo'),
 'R02': g('ln_xung_nhat_chi') and g('dv_tu_tuyet_mo'),
 'R03': g('loc_bi_xung') and g('ln_xung_loc') and g('dv_tu_tuyet_mo'),
 'R04': g('nhat_chi_bi_pha') and g('ln_xung_nhat_chi') and g('dv_tu_tuyet_mo'),
 'R05': g('ln_trung_nhat_chi') and g('dv_mo'),
 'R06': g('ln_xung_loc') and g('ln_xung_nhat_chi'),
 'R07': (g('ln_xung_loc') or g('ln_xung_nhat_chi')) and g('dv_tu_tuyet_mo') and g('luc_hop')<=3,
 'R08': g('loc_bi_xung') and g('dv_tu_tuyet_mo') and g('luc_hop')<=3,
 'R09': g('phuc_am_nhat') and g('ln_xung_loc'),
 'R10': g('ln_xung_can') and g('dv_tu_tuyet_mo'),
 'R11': g('ln_xung_loc') and g('dv_mo') and g('loc_bi_xung'),
 'R12': g('ln_xung_nhat_chi') and g('ln_xung_loc') and g('dv_tu_tuyet_mo'),
    }[rule]
RULES=[f'R{i:02d}' for i in range(1,13)]
