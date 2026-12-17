#!/usr/bin/env python3
"""J0147 đặc trưng hôn nhân Mạnh Phái theo DANG_KY_TRUOC.md. Tứ trụ sxtwl."""
import sxtwl

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
STEM_EL = [0,0,1,1,2,2,3,3,4,4]          # 0 mộc 1 hỏa 2 thổ 3 kim 4 thủy
BR_EL = [4,2,0,0,2,1,1,2,3,3,2,4]
HIDDEN = {0:[9],1:[5,9,7],2:[0,2,4],3:[1],4:[4,1,9],5:[2,6,4],
          6:[3,5],7:[5,3,1],8:[6,8,4],9:[7],10:[4,7,3],11:[8,0]}
KE = {0:2,2:4,4:1,1:3,3:0}               # hành này khắc hành kia
MO = {0:7,1:10,2:4,3:1,4:4}              # mộ: mộc Mùi(7) hỏa Tuất(10) thổ Thần(4) kim Sửu(1) thủy Thần(4)
STEM_HE = {(0,5),(1,6),(2,7),(3,8),(4,9)}
BR_HE = {(0,1),(2,11),(3,10),(4,9),(5,8),(6,7)}
BR_XUNG = {(0,6),(1,7),(2,8),(3,9),(4,10),(5,11)}
BR_HAI = {(0,7),(1,6),(2,5),(3,4),(8,11),(9,10)}
BR_PHA = {(0,9),(1,4),(2,11),(3,6),(5,8),(7,10)}
def _pairset(a,b,c): return {(a,b),(a,c),(b,c)}
BR_HINH_PAIRS = _pairset(1,7,10) | _pairset(2,5,8) | {(0,3)}

def pillars(date, time):
    y,m,d = map(int,date.split('-')); hh = int(time.split(':')[0])
    day = sxtwl.fromSolar(y,m,d)
    gz = [day.getYearGZ(), day.getMonthGZ(), day.getDayGZ()]
    stems = [g.tg for g in gz]; branches = [g.dz for g in gz]
    hour_br = ((hh+1)//2) % 12
    hour_stem = ((stems[2]%5)*2 + hour_br) % 10
    stems.append(hour_stem); branches.append(hour_br)
    return stems, branches

def year_pillar(year):
    day = sxtwl.fromSolar(year,6,1)
    g = day.getYearGZ()
    return g.tg, g.dz

def _rel(db, others, pairs, self_hinh=False):
    for o in others:
        if tuple(sorted((db,o))) in pairs: return 1
    if self_hinh and db in others: return 1
    return 0

def features(date, time, gioi):
    stems, branches = pillars(date, time)
    dm = stems[2]; dm_el = STEM_EL[dm]; db = branches[2]
    others = [branches[i] for i in (0,1,3)]
    out = {}
    out['db_xung'] = _rel(db, others, BR_XUNG)
    out['db_hinh'] = _rel(db, others, BR_HINH_PAIRS, self_hinh=True)
    out['db_hai'] = _rel(db, others, BR_HAI)
    out['db_pha'] = _rel(db, others, BR_PHA)
    out['db_hop'] = _rel(db, others, BR_HE)
    out['db_phuc_am'] = 1 if db in others else 0
    out['can_day_phuc_am'] = 1 if dm in [stems[i] for i in (0,1,3)] else 0
    # sao phối ngẫu
    if gioi == 'nam':
        sao_el = KE[dm_el]                 # Tài: hành nhật chủ khắc được
    else:
        sao_el = [e for e,k in KE.items() if k == dm_el][0]  # Quan Sát khắc nhật chủ
    sao_idx = [i for i in range(4) if STEM_EL[stems[i]] == sao_el and i != 2]
    out['sao_n'] = len(sao_idx)
    out['sao_trong_nhat_chi'] = 1 if any(STEM_EL[h] == sao_el for h in HIDDEN[db]) else 0
    mo_br = MO[sao_el]
    out['sao_nhap_mo'] = 1 if mo_br in branches else 0
    out['db_la_mo_sao'] = 1 if db == mo_br else 0
    # sao bị hợp đi: can sao hợp ngũ hợp với can khác nhật can
    hop_di = 0
    for i in sao_idx:
        for j in range(4):
            if j != i and j != 2 and tuple(sorted((stems[i],stems[j]))) in STEM_HE:
                hop_di = 1
    out['sao_bi_hop_di'] = hop_di
    # nam: tỷ kiếp tranh tài; nữ: chính quan + thất sát cùng có
    if gioi == 'nam':
        ty_kiep = any(STEM_EL[stems[i]] == dm_el for i in range(4) if i != 2)
        out['ty_kiep_tranh_tai'] = 1 if (ty_kiep and out['sao_n'] >= 1) else 0
        out['hon_tap_quan_sat'] = 0
    else:
        quan_el = sao_el
        chinh = any(STEM_EL[stems[i]] == quan_el and (stems[i]%2) != (dm%2) for i in range(4) if i != 2)
        sat = any(STEM_EL[stems[i]] == quan_el and (stems[i]%2) == (dm%2) for i in range(4) if i != 2)
        out['hon_tap_quan_sat'] = 1 if (chinh and sat) else 0
        out['ty_kiep_tranh_tai'] = 0
    out['sao_el'] = sao_el
    out['mo_br'] = mo_br
    out['tu_tru'] = ' '.join(STEMS[stems[k]]+BRANCHES[branches[k]] for k in range(4))
    return out

def thang_luc(date, time):
    """Thang lực v1 như J0145 (rút gọn: luc_hop/luc_xung/co_xung)."""
    stems, branches = pillars(date, time)
    SHENG = {0:1,1:2,2:3,3:4,4:0}
    def rel_score(i,j,el_i):
        s = 2; dist = abs(i-j)
        s += 2 if dist==1 else (1 if dist==2 else 0)
        month_el = BR_EL[branches[1]]
        if el_i==month_el or SHENG[month_el]==el_i: s += 1
        elif KE[month_el]==el_i: s -= 1
        if i>=2 or j>=2: s += 1
        support = sum(1 for k in range(4) if k not in (i,j) and STEM_EL[stems[k]]==el_i)
        s += min(support,2)
        return s
    hop = xung = 0
    for i in range(4):
        for j in range(i+1,4):
            if tuple(sorted((stems[i],stems[j]))) in STEM_HE: hop += rel_score(i,j,STEM_EL[stems[i]])
            p = tuple(sorted((branches[i],branches[j])))
            if p in BR_HE: hop += rel_score(i,j,BR_EL[branches[i]])
            if p in BR_XUNG: xung += rel_score(i,j,BR_EL[branches[i]])
    return {'luc_hop': hop, 'luc_xung': xung, 'co_xung': 1 if xung else 0}

def timing_hit(date, time, gioi, year, feat):
    """Hit ứng kỳ năm Y theo T1-T5 đã đăng ký. Trả dict từng loại."""
    stems, branches = pillars(date, time)
    db = branches[2]
    ys, yb = year_pillar(year)
    t1 = 1 if tuple(sorted((yb,db))) in BR_XUNG else 0
    t2 = 1 if tuple(sorted((yb,db))) in BR_HE else 0
    if gioi == 'nam': sao_el = KE[STEM_EL[stems[2]]]
    else: sao_el = [e for e,k in KE.items() if k == STEM_EL[stems[2]]][0]
    t3 = 0
    for i in range(4):
        if i != 2 and STEM_EL[stems[i]] == sao_el and tuple(sorted((ys,stems[i]))) in STEM_HE: t3 = 1
    t4 = 1 if yb == db else 0
    t5 = 0
    mo_br = MO[sao_el]
    if mo_br in branches and tuple(sorted((yb,mo_br))) in BR_XUNG: t5 = 1
    return {'T1':t1,'T2':t2,'T3':t3,'T4':t4,'T5':t5,'any':1 if (t1 or t2 or t3 or t4 or t5) else 0}

if __name__ == '__main__':
    print(features('1990-01-01','12:00','nam'))
    print(timing_hit('1990-01-01','12:00','nam',2020,None))
