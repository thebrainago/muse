#!/usr/bin/env python3
"""Thang lực Chế/Hợp/Xung v1 J0145. Tứ trụ sxtwl, điểm nguyên nhỏ theo DANG_KY_TRUOC.md."""
import sxtwl

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
STEM_EL = [0,0,1,1,2,2,3,3,4,4]          # mộc hỏa thổ kim thủy
BR_EL = [4,2,0,0,2,1,1,2,3,3,2,4]
HIDDEN = {0:[9],1:[5,9,7],2:[0,2,4],3:[1],4:[4,1,9],5:[2,6,4],
          6:[3,5],7:[5,3,1],8:[6,8,4],9:[7],10:[4,7,3],11:[8,0]}  # tàng can (chỉ số can)
KE = {0:2,2:4,4:1,1:3,3:0}               # khắc: mộc>thổ>thủy>hỏa>kim>mộc
SHENG = {0:1,1:2,2:3,3:4,4:0}            # sinh
STEM_HE = {(0,5),(1,6),(2,7),(3,8),(4,9)}
BR_HE = {(0,1),(2,11),(3,10),(4,9),(5,8),(6,7)}
BR_XUNG = {(0,6),(1,7),(2,8),(3,9),(4,10),(5,11)}

def pillars(date, time):
    y,m,d = map(int,date.split('-')); hh = int(time.split(':')[0])
    day = sxtwl.fromSolar(y,m,d)
    gz = [day.getYearGZ(), day.getMonthGZ(), day.getDayGZ()]
    stems = [g.tg for g in gz]; branches = [g.dz for g in gz]
    hour_br = ((hh+1)//2) % 12
    hour_stem = ((stems[2]%5)*2 + hour_br) % 10
    stems.append(hour_stem); branches.append(hour_br)
    return stems, branches

def rel_score(i,j,el_i,el_j,stems,branches,rooted):
    s = 2
    dist = abs(i-j)
    s += 2 if dist==1 else (1 if dist==2 else 0)
    if rooted: s += 1
    month_el = BR_EL[branches[1]]
    if el_i==month_el or SHENG[month_el]==el_i: s += 1
    elif KE[month_el]==el_i: s -= 1
    if i>=2 or j>=2: s += 1                    # chạm chủ vị ngày/giờ
    support = sum(1 for k in range(4) if k not in (i,j) and
                  (STEM_EL[stems[k]]==el_i or BR_EL[branches[k]]==el_i))
    s += min(support,2)
    return s

def features(date,time):
    stems,branches = pillars(date,time)
    rels = {'che':[],'hop':[],'xung':[]}
    # can-can: chế / hợp
    for i in range(4):
        for j in range(i+1,4):
            a,b = stems[i],stems[j]; ea,eb = STEM_EL[a],STEM_EL[b]
            rooted = any(a in HIDDEN[branches[k]] or b in HIDDEN[branches[k]] for k in range(4))
            if KE[ea]==eb or KE[eb]==ea:
                rels['che'].append((i,j,rel_score(i,j,ea,eb,stems,branches,rooted)))
            if tuple(sorted((a,b))) in STEM_HE:
                rels['hop'].append((i,j,rel_score(i,j,ea,eb,stems,branches,rooted)))
    # chi-chi: hợp / xung
    for i in range(4):
        for j in range(i+1,4):
            a,b = branches[i],branches[j]
            pair = tuple(sorted((a,b)))
            if pair in BR_HE:
                rels['hop'].append((i,j,rel_score(i,j,BR_EL[a],BR_EL[b],stems,branches,True)))
            if pair in BR_XUNG:
                rels['xung'].append((i,j,rel_score(i,j,BR_EL[a],BR_EL[b],stems,branches,True)))
    # giải: chữ tham gia quan hệ loại khác bị -1 mỗi quan hệ
    out = {}
    for kind in rels:
        total = 0
        for (i,j,s) in rels[kind]:
            giai = sum(1 for k2 in rels if k2!=kind for (x,y,_) in rels[k2] if x in (i,j) or y in (i,j))
            total += s - (1 if giai else 0)
        out['luc_'+kind] = total
        out['co_'+kind] = 1 if rels[kind] else 0
        out['n_'+kind] = len(rels[kind])
    if rels['che']:
        i,j,s = max(rels['che'],key=lambda r:r[2])
        hop_touch = sum(1 for (x,y,_) in rels['hop'] if x in (i,j) or y in (i,j))
        out['che_sach'] = s - hop_touch
    else:
        out['che_sach'] = 0
    out['tu_tru'] = ' '.join(STEMS[stems[k]]+BRANCHES[branches[k]] for k in range(4))
    return out

if __name__ == '__main__':
    print(features('1990-01-01','12:00'))
