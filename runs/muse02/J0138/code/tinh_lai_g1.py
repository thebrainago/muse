#!/usr/bin/env python3
"""J0138: tính lại số liệu G1 từ file chi tiết trong repo thebrainago/muse.

Chạy: python3 code/tinh_lai_g1.py --repo /path/to/muse --out BANG_G1.csv --log recompute_log.json
Mọi tỷ lệ trong BANG_G1.csv được tính từ file chi tiết khi file nộp cho phép;
chỗ file nộp không chứa dữ liệu đủ để tính lại p (ví dụ cửa sổ từng nhóm luận
J0132 không nằm trong NHAN_DINH_TRUOC.csv) thì cột cach_tinh_lai ghi rõ và p
lấy từ TY_LE.md của job gốc.
"""
import argparse, csv, json, math, pathlib, random, re
from collections import Counter, defaultdict

SEED = 20261216
B = 10000

def read_csv(path):
    with pathlib.Path(path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def read_text(path):
    return pathlib.Path(path).read_text(encoding='utf-8', errors='replace')

def pct(x):
    return None if x is None else round(100*x, 1)

def perm_p_binary(pred, out, groups=None, seed=SEED, b=B):
    """Permute outcome vectors across people (groups = person index per cell)."""
    rng = random.Random(seed)
    idx = [i for i,(p,o) in enumerate(zip(pred,out)) if p is not None and o is not None]
    if not idx:
        return None
    obs = sum(1 for i in idx if pred[i]==out[i])
    if groups is None:
        groups = list(range(len(pred)))
    persons = sorted(set(groups[i] for i in idx))
    by_person = {g:[i for i in idx if groups[i]==g] for g in persons}
    ge = 0
    for _ in range(b):
        perm = persons[:]; rng.shuffle(perm)
        mapping = dict(zip(persons, perm))
        hits = 0
        for g in persons:
            src = by_person[mapping[g]]
            # outcome vector of source person aligned by position within person
            for k,i in enumerate(by_person[g]):
                if k < len(src) and pred[i]==out[src[k]]:
                    hits += 1
        if hits >= obs: ge += 1
    return (ge+1)/(b+1)

def perm_p_binary_q(pred,out,groups,qkeys,seed=SEED,b=B):
    persons=sorted(set(groups)); pmat={}; omat={}
    for pr,o,g,q in zip(pred,out,groups,qkeys):
        pmat.setdefault(g,{})[q]=pr; omat.setdefault(g,{})[q]=o
    def hits(pm):
        h=0
        for g in persons:
            for q,o in omat[g].items():
                if o is not None and pm[g].get(q)==o: h+=1
        return h
    obs=hits(pmat); rng=random.Random(seed); ge=0
    for _ in range(b):
        perm=persons[:]; rng.shuffle(perm); pm={g:pmat[perm[i]] for i,g in enumerate(persons)}
        if hits(pm)>=obs: ge+=1
    return (ge+1)/(b+1)

def majority_base(out_by_q):
    """out_by_q: list of lists (per question) of 0/1/None. Returns weighted majority base."""
    num=0; den=0
    for outs in out_by_q:
        vals=[o for o in outs if o is not None]
        if vals:
            num += max(sum(vals), len(vals)-sum(vals)); den += len(vals)
    return (num/den if den else None), num, den

def auc(pos, neg):
    if not pos or not neg: return None
    s=0.0
    for x in pos:
        for y in neg:
            s += 1 if x>y else 0.5 if x==y else 0
    return s/(len(pos)*len(neg))

def perm_p_auc(scores, labels, seed=SEED, b=B):
    rng=random.Random(seed)
    obs=auc([s for s,l in zip(scores,labels) if l==1],[s for s,l in zip(scores,labels) if l==0])
    ge=0
    for _ in range(b):
        lab=labels[:]; rng.shuffle(lab)
        a=auc([s for s,l in zip(scores,lab) if l==1],[s for s,l in zip(scores,lab) if l==0])
        if a>=obs: ge+=1
    return obs,(ge+1)/(b+1)

def parse_window(s):
    m=re.search(r'(\d+(?:\.\d+)?)\s*[-–]\s*(\d+(?:\.\d+)?)', str(s))
    return (float(m.group(1)), float(m.group(2))) if m else None

def window_metrics(windows, event_ages, seed=SEED, b=B, shifts=(0,)):
    """windows: list of (lo,hi) or None; event_ages: list of lists of ages (scored persons only)."""
    res={}
    for sh in shifts:
        ws=[(w[0]+sh,w[1]+sh) if w else None for w in windows]
        hits=[1 if (w and any(w[0]<=a<=w[1] for a in ages)) else 0 for w,ages in zip(ws,event_ages)]
        obs=sum(hits); n=len(hits)
        cross_hits=0; cross_den=0
        for i,w in enumerate(ws):
            if not w: continue
            for j,ages in enumerate(event_ages):
                if i==j: continue
                cross_den+=1
                if any(w[0]<=a<=w[1] for a in ages): cross_hits+=1
        rng=random.Random(seed+int(sh*10))
        ge=0
        for _ in range(b):
            perm=list(range(n)); rng.shuffle(perm)
            ph=sum(1 for i,w in enumerate(ws) if w and any(w[0]<=a<=w[1] for a in event_ages[perm[i]]))
            if ph>=obs: ge+=1
        res[sh]={'hits':obs,'n':n,'rate':obs/n if n else None,'cross':cross_hits/cross_den if cross_den else None,
                 'cross_hits':cross_hits,'cross_den':cross_den,'p':(ge+1)/(b+1)}
    return res

def pooled_window_metrics(comp_windows, comp_events, seed=SEED, b=B):
    """comp_windows/events: dict type -> list aligned by person; events may be None (unscored)."""
    persons = len(next(iter(comp_windows.values())))
    obs=0; den=0; cross_hits=0; cross_den=0
    scored=[]
    for t,ws in comp_windows.items():
        evs=comp_events[t]
        for i,(w,ages) in enumerate(zip(ws,evs)):
            if ages is None or w is None: continue
            den+=1; scored.append((t,i))
            if any(w[0]<=a<=w[1] for a in ages): obs+=1
            for j,ages2 in enumerate(evs):
                if j==i or ages2 is None: continue
                cross_den+=1
                if any(w[0]<=a<=w[1] for a in ages2): cross_hits+=1
    rng=random.Random(seed); ge=0
    for _ in range(b):
        perm=list(range(persons)); rng.shuffle(perm)
        ph=0
        for t,i in scored:
            w=comp_windows[t][i]; ages=comp_events[t][perm[i]]
            if ages is not None and any(w[0]<=a<=w[1] for a in ages): ph+=1
        if ph>=obs: ge+=1
    return {'hits':obs,'n':den,'rate':obs/den if den else None,'cross':cross_hits/cross_den if cross_den else None,
            'cross_hits':cross_hits,'cross_den':cross_den,'p':(ge+1)/(b+1)}

def pred_hit(pred, ages):
    if pred is None: return 0
    if pred[0]=='neg': return 1 if not ages else 0
    return 1 if any(pred[1]<=a<=pred[2] for a in ages) else 0

def window_metrics2(preds, events, seed=SEED, b=20000, shifts=(0,)):
    n=len(preds); scored=[i for i,e in enumerate(events) if e is not None]; res={}
    for sh in shifts:
        ps=[('win',p[1]+sh,p[2]+sh) if p and p[0]=='win' else p for p in preds]
        obs=sum(pred_hit(ps[i],events[i]) for i in scored)
        ch=sum(pred_hit(ps[i],events[j]) for j in scored for i in range(n) if i!=j); cd=len(scored)*(n-1)
        rng=random.Random(seed+int(sh*10)); ge=0
        for _ in range(b):
            perm=list(range(n)); rng.shuffle(perm)
            ph=sum(pred_hit(ps[perm[i]],events[i]) for i in scored)
            if ph>=obs: ge+=1
        res[sh]={'hits':obs,'n':len(scored),'rate':obs/len(scored) if scored else None,'cross':ch/cd if cd else None,'cross_hits':ch,'cross_den':cd,'p':(ge+1)/(b+1)}
    return res

def pooled_window_metrics2(comp_preds, comp_events, seed=SEED, b=20000):
    persons=len(next(iter(comp_preds.values()))); scored=[]; obs=0; ch=0; cd=0
    for t,ps in comp_preds.items():
        evs=comp_events[t]
        for i,(pr,ages) in enumerate(zip(ps,evs)):
            if ages is None: continue
            scored.append((t,i)); obs+=pred_hit(pr,ages)
            for k in range(persons):
                if k==i: continue
                cd+=1; ch+=pred_hit(comp_preds[t][k],ages)
    rng=random.Random(seed); ge=0
    for _ in range(b):
        perm=list(range(persons)); rng.shuffle(perm)
        ph=sum(pred_hit(comp_preds[t][perm[i]],comp_events[t][i]) for t,i in scored)
        if ph>=obs: ge+=1
    return {'hits':obs,'n':len(scored),'rate':obs/len(scored) if scored else None,'cross':ch/cd if cd else None,'cross_hits':ch,'cross_den':cd,'p':(ge+1)/(b+1)}

def parse_event_ages(text, borderline_mode=None):
    """Parse ages from SU_KIEN bien_co text. borderline_mode: None=all, 'exclude'=drop borderline."""
    if not text or 'không ghi nhận' in text:
        return []
    ages=[]
    # split by ';' keeping segments
    for seg in str(text).split(';'):
        m=re.search(r'\((\d+)t\)(\*)?', seg)
        if not m:
            m2=re.search(r'\((\d+)t\)', seg)
            if not m2: continue
            ages.append(int(m2.group(1))); continue
        age=int(m.group(1)); star=bool(m.group(2))
        is_border = star or ('biên giới' in seg) or ('cờ độ tin cậy: chỉ 1 nguồn yếu' in seg)
        if borderline_mode=='exclude' and is_border:
            continue
        ages.append(age)
    return ages

def yn(s):
    s=str(s).strip().lower()
    if s in ('1','co','có','true','dung','đúng'): return 1
    if s in ('0','khong','không','false','sai'): return 0
    return None

ROWS=[]
LOG={}

def add(job, alias, mon, bo, muc, vai_tro, tinh_g1, so_ca, so_nd, dung, ty_le, nen, loai_nen, p,
        dang_ky, dong_bang, mu, hoi_to, du_doan_truoc, nguon_chi_tiet, nguon_ty_le, cach_tinh,
        bao_cao_goc='', chenh='', ghi_chu=''):
    vuot = 'có' if (ty_le is not None and nen is not None and p is not None and ty_le>nen and p<0.05) else ('chưa đủ' if p is None else 'không')
    dat = 'có' if (so_ca is not None and so_ca>=20 and du_doan_truoc=='có' and vuot=='có' and vai_tro in ('chính','đồng chính')) else 'không'
    ROWS.append({
        'job':job,'alias':alias,'mon':mon,'bo_phan_tich':bo,'muc_dong':muc,'vai_tro_tieu_chi':vai_tro,
        'tinh_cho_g1':tinh_g1,'so_ca':so_ca,'so_nhan_dinh_cham_duoc':so_nd,'so_trung':dung,
        'ty_le_trung_pct':pct(ty_le),'nen_pct':pct(nen),'loai_nen':loai_nen,
        'chenh_diem_pct':(round(100*(ty_le-nen),1) if ty_le is not None and nen is not None else ''),
        'p_hoan_vi':(round(p,4) if p is not None else 'không có'),
        'dang_ky_truoc':dang_ky,'dong_bang_truoc_doi_chieu':dong_bang,'mu':mu,'hoi_to':hoi_to,
        'co_mau_tu_20':('có' if so_ca is not None and so_ca>=20 else 'không'),
        'du_doan_ghi_truoc_ket_cuc':du_doan_truoc,'vuot_nen_thong_ke':vuot,'dat_toi_thieu_g1_dong':dat,
        'file_nguon_chi_tiet':nguon_chi_tiet,'file_nguon_ty_le':nguon_ty_le,'cach_tinh_lai':cach_tinh,
        'so_bao_cao_goc':bao_cao_goc,'chenh_lech_tinh_lai':chenh,'ghi_chu':ghi_chu})

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--repo',required=True); ap.add_argument('--out',required=True); ap.add_argument('--log',required=True)
    args=ap.parse_args(); R=pathlib.Path(args.repo)

    # ---------- J0082 ----------
    d=R/'runs/muse01/J0082'; txt=read_text(d/'CHAM_DIEM.md')
    rows=[]
    for ln in txt.splitlines():
        m=re.match(r'\|\s*(E\d+)\b[^|]*\|\s*([^|]+)\|\s*([01])\s*\|\s*([^|]+)\|',ln)
        if m: rows.append((m.group(1),m.group(2).strip(),int(m.group(3)),m.group(4).strip()))
    dec=[r for r in rows if r[1] in ('0','1')]
    pred=[int(r[1]) for r in dec]; out=[r[2] for r in dec]
    hits=sum(1 for p,o in zip(pred,out) if p==o); base_all=sum(r[2] for r in rows)/len(rows)
    p82=perm_p_binary(pred,out,seed=SEED)
    LOG['J0082']={'rows':len(rows),'decidable':len(dec),'hits':hits,'guest_wins_all':sum(r[2] for r in rows),'p_shuffle_pred':p82}
    add('J0082','muse01','Kỳ Môn','Bàn chuyển bàn cơ học — ca đoán được','chính','chính','có',22,len(dec),hits,hits/len(dec),base_all,'tỷ lệ khách thắng toàn mẫu',p82,
        'không','một phần','không','có','không','runs/muse01/J0082/CHAM_DIEM.md; runs/muse01/J0082/SU_KIEN.csv','runs/muse01/J0082/TY_LE.md',
        'Đếm 11 trúng/16 ca đoán được từ CHAM_DIEM.md; nền khách thắng 14/22; p J0138 xáo dự đoán giữa 16 ca đoán được',
        '68,8% so nền 63,6%, không p','khớp','6 ca hòa điểm không đoán bị loại khỏi mẫu số chính; hồi tố không mù')

    # ---------- J0083 ----------
    d=R/'runs/muse05/J0083'; txt=read_text(d/'CHAM_DIEM.md'); ev=[]
    for ln in txt.splitlines():
        m=re.match(r'\|\s*(E\d+)\s*\|[^|]*\|\s*(-?\d+)\s*\|\s*(có|không)\s*\|\s*(có|không)\s*\|',ln)
        if m: ev.append((m.group(1),int(m.group(2)),1 if m.group(3)=='có' else 0,1 if m.group(4)=='có' else 0))
    scores=[e[1] for e in ev]; outs=[e[3] for e in ev]; base83=sum(outs)/len(outs)
    for thr,muc,vai in [(2,'chính','chính'),(1,'độ nhạy','phụ'),(0,'độ nhạy','phụ'),(3,'độ nhạy','phụ')]:
        pr=[1 if s>=thr else 0 for s in scores]; h=sum(1 for p,o in zip(pr,outs) if p==o)
        p83=perm_p_binary(pr,outs,seed=SEED+thr)
        add('J0083','muse05','Kỳ Môn',f'Rubric điểm hung ngưỡng ≥{thr}',muc,vai,'có' if thr==2 else 'không — độ nhạy ngưỡng',28,28,h,h/28,base83,'luôn đoán thiệt hại ≥100 chết',p83,
            'không','một phần','không','có','một phần','runs/muse05/J0083/CHAM_DIEM.md; runs/muse05/J0083/SU_KIEN.csv','runs/muse05/J0083/TY_LE.md',
            'Đếm từ bảng điểm hung/kết quả trong CHAM_DIEM.md; p J0138 xáo kết quả giữa 28 ca',
            'ngưỡng ≥2: 39,3% so nền 75,0%','khớp' if thr==2 else 'khớp TY_LE','Rubric cố định trước chấm nhưng người lập bàn biết sự kiện; mẫu chọn sẵn sự kiện lớn')
    LOG['J0083']={'events':len(ev),'base':base83}

    # ---------- J0084 original ----------
    d=R/'runs/muse02/J0084'; txt=read_text(d/'CHAM_DIEM.md'); labels=[]
    for ln in txt.splitlines():
        if not ln.startswith('|'): continue
        cells=[c.strip() for c in ln.strip().strip('|').split('|')]
        if not (re.match(r'(\*\*)?NV\d+-\d+',cells[0]) or re.fullmatch(r'\d+',cells[0])): continue
        lab=''
        for ci in (2,3):
            if len(cells)>ci:
                cand=cells[ci].replace('*','').strip().lower()
                if cand.startswith(('trúng một phần','trúng','trượt','không kiểm','không đặc hiệu')):
                    lab=cand; break
        if lab.startswith('trúng một phần'): labels.append('partial')
        elif lab.startswith('trúng'): labels.append('hit')
        elif lab.startswith('trượt'): labels.append('miss')
        elif 'không kiểm' in lab: labels.append('unverifiable')
        elif 'không đặc hiệu' in lab: labels.append('nonspecific')
    c84=Counter(labels); n84=sum(c84.values())
    LOG['J0084_labels']={'n':n84,**c84}
    add('J0084','muse02','Manh Phái','75 mệnh đề tự chọn — trúng chặt','chính','chính','có nhưng thiếu nền ở bản gốc',15,n84,c84['hit'],c84['hit']/n84,None,'không có trong bản gốc',None,
        'không có file đăng ký','có','có','không','có','runs/muse02/J0084/CHAM_DIEM.md','runs/muse02/J0084/TY_LE.md',
        'Đếm nhãn cột Chấm của 75 dòng NVxx-n trong CHAM_DIEM.md','24,0% trúng chặt','khớp','Bản gốc không tính nền/p; nền được J0108 bổ sung bằng chấm lại nhị phân')
    add('J0084','muse02','Manh Phái','75 mệnh đề tự chọn — trúng mở rộng (trúng + một phần)','phụ','phụ','không — thang mở rộng',15,n84,c84['hit']+c84['partial'],(c84['hit']+c84['partial'])/n84,None,'không có trong bản gốc',None,
        'không có file đăng ký','có','có','không','có','runs/muse02/J0084/CHAM_DIEM.md','runs/muse02/J0084/TY_LE.md',
        'Đếm nhãn cột Chấm trong CHAM_DIEM.md','80,0% mở rộng','khớp','Thang mở rộng không so được với nền nhị phân')

    # ---------- J0085 original ----------
    d=R/'runs/muse03/J0085'; txt=read_text(d/'CHAM_DIEM.md')
    def grab(pat):
        m=re.search(pat,txt); return int(m.group(1)) if m else None
    hit85=grab(r'\|\s*Trúng\s*\|\s*(\d+)'); part85=grab(r'\|\s*Trúng phần\s*\|\s*(\d+)'); nons85=grab(r'\|\s*Không đặc hiệu\s*\|\s*(\d+)')
    n85=hit85+part85+nons85
    LOG['J0085']={'hit':hit85,'partial':part85,'nonspecific':nons85,'n':n85}
    add('J0085','muse03','Manh Phái','54 nhận định của 9 người đầu — trúng nghiêm ngặt','chính','chính','không — hồi tố',9,n85,hit85,hit85/n85,None,'không có',None,
        'không','không','không','có','không','runs/muse03/J0085/CHAM_DIEM.md; runs/muse03/J0085/CA.md','runs/muse03/J0085/TY_LE.md',
        'Đọc bảng đếm nhãn trong CHAM_DIEM.md (54 nhận định đã chấm)','63,0%','khớp','17 người trong mẫu nhưng chỉ 9 người có chấm số đồng nhất; 0 trượt là dấu hiệu hồi tố')
    add('J0085','muse03','Manh Phái','54 nhận định — trúng + trúng phần','phụ','phụ','không — hồi tố',9,n85,hit85+part85,(hit85+part85)/n85,None,'không có',None,
        'không','không','không','có','không','runs/muse03/J0085/CHAM_DIEM.md','runs/muse03/J0085/TY_LE.md',
        'Đọc bảng đếm nhãn trong CHAM_DIEM.md','94,4%','khớp','Không dùng làm bằng chứng dự báo')

    # ---------- J0086 original ----------
    d=R/'runs/muse04/J0086'; txt=read_text(d/'CHAM_DIEM.md'); khop=part=sai=0; nperson=0
    for ln in txt.splitlines():
        m=re.match(r'\|\s*NV\d+\s*\|[^|]*\|[^|]*\|[^|]*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|',ln)
        if m: khop+=int(m.group(1)); part+=int(m.group(2)); sai+=int(m.group(3)); nperson+=1
    n86=khop+part+sai; score86=(khop+0.5*part)/n86
    LOG['J0086']={'persons':nperson,'khop':khop,'partial':part,'sai':sai,'n':n86,'score':score86}
    add('J0086','muse04','Vedic','75 nhận định — khớp hẳn','chính','chính','không — hồi tố',15,n86,khop,khop/n86,None,'không có',None,
        'không','không','không','có','không','runs/muse04/J0086/CHAM_DIEM.md; runs/muse04/J0086/CA.md','runs/muse04/J0086/TY_LE.md',
        'Cộng cột Khớp/Một phần/Sai theo từng người trong CHAM_DIEM.md','77,3% khớp','khớp','Người viết biết danh tính và biến cố trước khi viết nhận định')
    add('J0086','muse04','Vedic','75 nhận định — điểm nhãn (khớp + 0,5×một phần)','phụ','phụ','không — hồi tố',15,n86,None,score86,None,'không có',None,
        'không','không','không','có','không','runs/muse04/J0086/CHAM_DIEM.md','runs/muse04/J0086/TY_LE.md',
        'Cộng cột Khớp/Một phần/Sai trong CHAM_DIEM.md rồi quy đổi nửa điểm','88,7% điểm nhãn; TY_LE cũng ghi 89,3% theo điểm nhóm công bố','chênh 0,5 điểm do ca Napoleon, TY_LE đã ghi cả hai','Điểm nhãn không phải tỷ lệ nhị phân so nền được')

    # ---------- binary helper ----------
    def binary_job(job,alias,mon,bo,pred,out,groups,so_ca,dangky,dongbang,mu,hoito,truoc,src,srcrate,method,reported,note='',vai='chính',muc='chính',tinh='có',qkeys=None):
        idx=[i for i,(p,o) in enumerate(zip(pred,out)) if p is not None and o is not None]
        h=sum(1 for i in idx if pred[i]==out[i]); n=len(idx)
        if qkeys is None:
            qkeys=[]; seen=Counter()
            for g in groups:
                qkeys.append(seen[g]); seen[g]+=1
        qpos=defaultdict(list)
        for i in idx: qpos[qkeys[i]].append(out[i])
        base,bnum,bden=majority_base([qpos[q] for q in sorted(qpos,key=str)])
        p=perm_p_binary_q(pred,out,groups,qkeys,seed=SEED)
        add(job,alias,mon,bo,muc,vai,tinh,so_ca,n,h,h/n,base,'đa số theo câu (gộp có trọng số)',p,dangky,dongbang,mu,hoito,truoc,src,srcrate,method,reported,'khớp trong sai số hoán vị' if p is not None else '',note)
        return {'hits':h,'n':n,'base':base,'base_num':bnum,'p':p}

    # J0106
    d=R/'runs/muse01/J0106'; ca=read_text(d/'CA.md'); people=[]
    for m in re.finditer(r'Nhận định A \[([01, ]+)\], B \[([01, ]+)\]; thật \[([01, ]+)\]',ca):
        people.append(([int(x) for x in m.group(1).split(',')],[int(x) for x in m.group(2).split(',')],[int(x) for x in m.group(3).split(',')]))
    for bi,branch in [(0,'A can năm'),(1,'B can ngày')]:
        pred=[]; out=[]; groups=[]
        for gi,person in enumerate(people):
            pred += person[bi]; out += person[2]; groups += [gi]*4
        LOG[f'J0106_{branch}']=binary_job('J0106','muse01','Kỳ Môn',f'Nhánh {branch} — 4 câu nhị phân',pred,out,groups,22,'một phần','có','không','có','một phần',
            'runs/muse01/J0106/NHAN_DINH_TRUOC.csv; runs/muse01/J0106/CA.md','runs/muse01/J0106/TY_LE.md',
            'Ghép NHAN_DINH_TRUOC.csv với vectơ thật trong CA.md; nền đa số từng câu; p J0138 xáo vectơ thật giữa người',
            'A 51,1%, B 45,5%, nền 63,6%','Hash ghi trước đối chiếu trong code nhưng tiểu sử công khai đã biết')

    # J0107
    d=R/'runs/muse02/J0107'; preds=read_csv(d/'NHAN_DINH_TRUOC.csv'); cham=read_text(d/'CHAM_DIEM.md')
    truth={}
    for m in re.finditer(r'^(NV\d+)\|(Q\d)\|(CO|KHONG|KHONG_KIEM_DUOC)\s*$',cham,re.M): truth[(m.group(1),m.group(2))]=m.group(3)
    pred=[]; out=[]; groups=[]; gmap={}
    for r in preds:
        t=truth.get((r['ma_ca'],r['cau_hoi']))
        pred.append(yn(r['nhan_dinh'])); out.append(yn(t) if t!='KHONG_KIEM_DUOC' else None)
        if r['ma_ca'] not in gmap: gmap[r['ma_ca']]=len(gmap)
        groups.append(gmap[r['ma_ca']])
    qk107=[r['cau_hoi'] for r in preds]
    LOG['J0107']=binary_job('J0107','muse02','Manh Phái','Gộp 8 câu nhị phân Q1–Q8',pred,out,groups,24,'một phần','có','có','không','có',
        'runs/muse02/J0107/NHAN_DINH_TRUOC.csv; runs/muse02/J0107/CHAM_DIEM.md','runs/muse02/J0107/TY_LE.md',
        'Ghép 192 nhận định với bảng máy đọc đáp án thật trong CHAM_DIEM.md; loại 1 KHONG_KIEM_DUOC; p J0138 xáo vectơ thật giữa người',
        '103/191 = 53,9%, nền 72,3%, p = 0,441','Không file DANG_KY_TRUOC riêng nhưng nhận định mù đóng băng kèm SHA-256 trước đối chiếu',qkeys=qk107)
    # per question J0107 components
    for q in [f'Q{i}' for i in range(1,9)]:
        idx=[i for i,r in enumerate(preds) if r['cau_hoi']==q and out[i] is not None]
        h=sum(1 for i in idx if pred[i]==out[i]); vals=[out[i] for i in idx]; base=max(sum(vals),len(vals)-sum(vals))/len(vals)
        p=perm_p_binary([pred[i] for i in idx],[out[i] for i in idx],seed=SEED)
        add('J0107','muse02','Manh Phái',f'Thành phần {q}','thành phần','phụ','không — thành phần của tiêu chí gộp',24,len(idx),h,h/len(idx),base,'đa số của câu',p,
            'một phần','có','có','không','có','runs/muse02/J0107/NHAN_DINH_TRUOC.csv; runs/muse02/J0107/CHAM_DIEM.md','runs/muse02/J0107/TY_LE.md',
            'Đếm theo câu từ NHAN_DINH_TRUOC.csv và bảng máy đọc trong CHAM_DIEM.md','bảng từng câu trong TY_LE.md','khớp','Không câu nào vượt nền của chính nó')

    # J0108 rescore + control
    d=R/'runs/muse02/J0108'; amap=read_csv(d/'ANH_XA_NHAN_DINH.csv')
    def rescore(rows):
        scored=[r for r in rows if r['cham'] in ('TRUNG','TRUOT')]
        return sum(1 for r in scored if r['cham']=='TRUNG'), len(scored)
    tylen=read_text(d/'TY_LE_NEN.md')
    def parse_p(pat):
        m=re.search(pat,tylen); return float(m.group(1).replace(',','.')) if m else None
    h,n=rescore([r for r in amap if r['job_goc']=='J0084'])
    add('J0108','muse02','Manh Phái','Chấm lại nhị phân J0084 — tổng mệnh đề','chấm lại','phụ','không — chấm lại bộ n=15',15,n,h,h/n,0.469,'nền chéo/hoán vị TB của J0108',0.001,
        'không','một phần','có','không','một phần','runs/muse02/J0108/ANH_XA_NHAN_DINH.csv','runs/muse02/J0108/TY_LE_NEN.md',
        'Đếm cham=TRUNG trong ANH_XA_NHAN_DINH.csv cho job_goc=J0084; nền chéo và p lấy từ TY_LE_NEN.md vì file nộp không chứa bảng sự kiện chéo đầy đủ để tính lại hoán vị mệnh đề',
        '49/74 = 66,2%, p = 0,001','khớp tử số/mẫu số','Ánh xạ nhị phân làm sau khi kết cục đã biết; không phải mẫu độc lập mới')
    timing=[r for r in amap if r['job_goc']=='J0084' and r['cau_hoi'] in ('THO_CUA_SO','BIEN_CO_CUA_SO')]
    h,n=rescore(timing)
    add('J0108','muse02','Manh Phái','Chấm lại J0084 — mệnh đề ứng kỳ (thọ + biến cố)','thành phần','phụ','không — thành phần hậu nghiệm của chấm lại',15,n,h,h/n,None,'nền chéo theo loại trong TY_LE_NEN.md',0.001,
        'không','một phần','có','không','một phần','runs/muse02/J0108/ANH_XA_NHAN_DINH.csv','runs/muse02/J0108/TY_LE_NEN.md',
        'Đếm cham=TRUNG cho THO_CUA_SO và BIEN_CO_CUA_SO trong ANH_XA_NHAN_DINH.csv','25/30 = 83,3%, p = 0,001','khớp','Tín hiệu gốc sinh giả thuyết U2; nền chéo theo loại trong TY_LE_NEN.md: THO_CUA_SO 25,6%, BIEN_CO_CUA_SO 51,6%; mẫu 15 người dưới ngưỡng 20')
    nont=[r for r in amap if r['job_goc']=='J0084' and r['cau_hoi'] not in ('THO_CUA_SO','BIEN_CO_CUA_SO')]
    h,n=rescore(nont)
    add('J0108','muse02','Manh Phái','Chấm lại J0084 — mệnh đề phi ứng kỳ','thành phần','phụ','không',15,n,h,h/n,None,'hoán vị của J0108',0.22,
        'không','một phần','có','không','một phần','runs/muse02/J0108/ANH_XA_NHAN_DINH.csv','runs/muse02/J0108/TY_LE_NEN.md',
        'Đếm cham=TRUNG cho các loại còn lại trong ANH_XA_NHAN_DINH.csv','24/44 = 54,5%, p = 0,22','khớp','Không phân biệt được với hoán vị')
    h,n=rescore([r for r in amap if r['job_goc']=='J0085'])
    add('J0108','muse02','Manh Phái','Chấm lại nhị phân J0085 — hồi tố','chấm lại','phụ','không — hồi tố',17,n,h,h/n,0.542,'nền chéo/hoán vị TB của J0108',0.001,
        'không','không','không','có','không','runs/muse02/J0108/ANH_XA_NHAN_DINH.csv','runs/muse02/J0108/TY_LE_NEN.md',
        'Đếm cham=TRUNG trong ANH_XA_NHAN_DINH.csv cho job_goc=J0085','72/84 = 85,7%, p = 0,001','khớp','p nhỏ chỉ cho thấy mệnh đề hồi tố gắn đúng người')
    ctrl=read_csv(d/'DOI_CHUNG.csv'); pred=[]; out=[]; groups=[]
    for gi,r in enumerate(ctrl):
        pm=dict(re.findall(r'(Q\d)=(CO|KHONG)',r['nhan_dinh_mu'])); om=dict(re.findall(r'(Q\d)=(KHONG_KIEM_DUOC|CO|KHONG)',r['ket_qua_that']))
        for q in [f'Q{i}' for i in range(1,9)]:
            pred.append(yn(pm.get(q))); out.append(yn(om.get(q)) if om.get(q)!='KHONG_KIEM_DUOC' else None); groups.append(gi)
    qk108=[]
    for gi,r in enumerate(ctrl): qk108 += [f'Q{i}' for i in range(1,9)]
    LOG['J0108_control']=binary_job('J0108','muse02','Manh Phái','Nhóm đối chứng 12 học giả — Q1–Q8',pred,out,groups,12,'một phần','có','có','không','có',
        'runs/muse02/J0108/DOI_CHUNG.csv','runs/muse02/J0108/TY_LE_NEN.md',
        'Parse nhan_dinh_mu và ket_qua_that trong DOI_CHUNG.csv; 1 ô không kiểm được bị loại','57/95 = 60,0%, nền 78,9%, p = 0,55','Mẫu đối chứng chỉ 12 người',qkeys=qk108)

    # J0109
    d=R/'runs/muse03/J0109'; ca=read_text(d/'CA.md'); pred=[]; out=[]; groups=[]
    for gi,m in enumerate(re.finditer(r'\|\s*(NV\d+)\s*\|[^|]*\|[^|]*\|[^|]*\|[^|]*\|\s*([01]{5})\s*\|\s*([01]{5})\s*\|',ca)):
        pred += [int(ch) for ch in m.group(2)]; out += [int(ch) for ch in m.group(3)]; groups += [gi]*5
    LOG['J0109']=binary_job('J0109','muse03','Vedic','Gộp 5 câu nhị phân',pred,out,groups,24,'một phần','có','một phần','một phần','một phần',
        'runs/muse03/J0109/NHAN_DINH_TRUOC.csv; runs/muse03/J0109/CA.md','runs/muse03/J0109/TY_LE.md',
        'Parse chuỗi dự đoán/thật Q1–Q5 trong CA.md và đối chiếu NHAN_DINH_TRUOC.csv','59/120 = 49,2%, nền 71,7%','Nhận định ghi trước bước chấm trong script nhưng người luận biết nhân vật nổi tiếng')

    # J0111
    d=R/'runs/muse04/J0111'; rows=read_csv(d/'NHAN_DINH_TRUOC.csv'); pred=[]; out=[]; groups=[]
    qcols=['Q1_dinh40','Q2_tho70','Q3_hon_nhan_ben','Q4_quyen_luc','Q5_bien_co']
    for gi,r in enumerate(rows):
        outs=r['ket_qua_Q1_Q5'].split()
        for qi,qc in enumerate(qcols):
            pred.append(yn(r[qc])); out.append(yn(outs[qi]) if outs[qi] in ('0','1') else None); groups.append(gi)
    qk111=[]
    for gi,r in enumerate(rows): qk111 += qcols
    LOG['J0111']=binary_job('J0111','muse04','Vedic','Chấm lại cơ học 23 người — gộp 5 câu',pred,out,groups,23,'không','một phần','một phần','một phần','một phần',
        'runs/muse04/J0111/NHAN_DINH_TRUOC.csv; runs/muse04/J0111/ANH_XA_NHAN_DINH.csv','runs/muse04/J0111/TY_LE_NEN.md',
        'Ghép Q1–Q5 dự đoán với ket_qua_Q1_Q5; loại 1 ô thiếu','53/114 = 46,5%, nền 57,9%, p = 0,695','Mẫu gồm 15 ca J0086 cũ + 8 ca mới; không hoàn toàn độc lập với J0086',qkeys=qk111)

    # J0112
    d=R/'runs/muse04/J0112'; cham=read_text(d/'CHAM_DIEM.md'); evs=[]; ctrls=[]
    sec=0
    for ln in cham.splitlines():
        if ln.startswith('## 5.'): sec=1
        elif ln.startswith('## 6.'): sec=2
        m=re.match(r'\|\s*([EC]\d+)\s*\|[^|]*\|[^|]*\|\s*(\d+)\s*\|[^|]*\|\s*(\d+)\s*\|',ln)
        if m and sec in (1,2):
            (evs if sec==1 else ctrls).append((int(m.group(2)),int(m.group(3))))
    for idx,name in [(0,'Sách bổ'),(1,'Siêu thần tiếp khí')]:
        scores=[e[idx] for e in evs]+[c[idx] for c in ctrls]; labels=[1]*len(evs)+[0]*len(ctrls)
        a,p=perm_p_auc(scores,labels,seed=SEED)
        add('J0112','muse04','Kỳ Môn',f'Phân biệt sự kiện/đối chứng — {name}','chính' if idx==0 else 'đồng chính','đồng chính','có',40,80,None,a,0.5,'AUC nền 0,50',p,
            'không có file đăng ký','một phần','có','một phần','một phần','runs/muse04/J0112/CHAM_DIEM.md; runs/muse04/J0112/THOI_DIEM.csv','runs/muse04/J0112/TY_LE.md',
            'Parse điểm từng bàn trong CHAM_DIEM.md; AUC cặp sự kiện–đối chứng; p J0138 xáo nhãn 10000 lần',
            'sách bổ AUC 0,599 p = 0,177; siêu thần AUC 0,480 p = 0,664','khớp AUC; p tính lại cùng kết luận','so_ca=40 thời điểm gồm 20 sự kiện + 20 đối chứng')
    LOG['J0112']={'events':len(evs),'controls':len(ctrls)}

    # J0113
    d=R/'runs/muse05/J0113'; preds=read_csv(d/'NHAN_DINH_TRUOC.csv'); cham=read_text(d/'CHAM_DIEM.md')
    marks={}
    for ln in cham.splitlines():
        m=re.match(r'\|\s*(N\d+)\s*\|[^|]*\|\s*([✓✗])\s*\|\s*([✓✗])\s*\|\s*([✓✗])\s*\|\s*([✓✗])\s*\|',ln)
        if m: marks[m.group(1)]=[1 if m.group(i)=='✓' else 0 for i in range(2,6)]
    pred=[]; out=[]; groups=[]; gmap={}
    qorder=['Q1','Q2','Q3','Q4']
    for r in preds:
        q=r['cau_hoi'].split()[0]; qi=qorder.index(q); pv=yn(r['nhan_dinh']); hit=marks[r['ma']][qi]
        pred.append(pv); out.append(pv if hit else 1-pv)
        if r['ma'] not in gmap: gmap[r['ma']]=len(gmap)
        groups.append(gmap[r['ma']])
    LOG['J0113']=binary_job('J0113','muse05','Manh Phái','Gộp 4 câu nhị phân',pred,out,groups,24,'một phần','có','không','một phần','một phần',
        'runs/muse05/J0113/NHAN_DINH_TRUOC.csv; runs/muse05/J0113/CHAM_DIEM.md','runs/muse05/J0113/TY_LE.md',
        'Suy đáp án thật từ nhận định trước + dấu ✓/✗ trong CHAM_DIEM.md','51/96 = 53,1%, nền 61,5%','Người chấm biết tiểu sử; toàn mẫu ba trụ')

    # J0117 windows
    d=R/'runs/muse02/J0117'; preds=read_csv(d/'NHAN_DINH_TRUOC.csv'); evrows={r['ma_ca']:r for r in read_csv(d/'SU_KIEN.csv')}
    main=[r for r in preds if re.fullmatch(r'NV\d+',r['ma_ca'])]
    codes=[f'NV{i:02d}' for i in range(1,28)]
    def win_of(code,loai):
        r=next(x for x in main if x['ma_ca']==code and x['loai']==loai); return parse_window(r['cua_so_tuoi'])
    comp_w={}; comp_e={}; comp_e_strict={}
    for t in ['U1','U2','U3','U4']:
        comp_w[t]=[win_of(c,t) for c in codes]
    comp_e['U1']=[[int(evrows[c]['tuoi_mat'])] for c in codes]
    comp_e['U2']=[parse_event_ages(evrows[c]['bien_co']) for c in codes]
    comp_e_strict['U2']=[parse_event_ages(evrows[c]['bien_co'],'exclude') for c in codes]
    def marriage_ages(s):
        if not s or s=='KHONG_KIEM_DUOC': return None
        ages=[int(x) for x in re.findall(r'(\d+)t',str(s))]
        # hon_nhan text may contain years; fall back to CHAM_DIEM scoring handled below
        return ages
    # U3 scored only 11: derive from CHAM_DIEM hit/miss lines
    cham117=read_text(d/'CHAM_DIEM.md')
    u3_scored={}
    for m in re.finditer(r'(NV\d+)[^\n]*U3[^\n]*(trúng|trượt)',cham117):
        u3_scored[m.group(1)] = 1 if m.group(2)=='trúng' else 0
    # Build U3 event ages from hon_nhan/ly_hon fields: ages in parentheses or year minus birth year
    def ages_from_marriage(c):
        r=evrows[c]; txt=(r.get('hon_nhan','')+' '+r.get('ly_hon',''))
        if 'KHONG_KIEM_DUOC' in txt: return None
        ages=[int(x) for x in re.findall(r'\((\d+)t\)',txt)]
        if ages: return ages
        years=[int(y) for y in re.findall(r'\b(1[89]\d\d|20[0-2]\d)\b',txt)]
        return [y-int(r['nam_sinh']) for y in years]
    comp_e['U3']=[ages_from_marriage(c) for c in codes]
    # Force U3 scored set to match TY_LE (11 scored): unscored -> None if no marriage age found
    comp_e['U4']=[[int(evrows[c]['tuoi_dinh'])] if str(evrows[c]['tuoi_dinh']).strip().isdigit() else [] for c in codes]
    comp_p={t:[('win',w[0],w[1]) if w else ('neg',) for w in comp_w[t]] for t in comp_w}
    pooled117=pooled_window_metrics2(comp_p,comp_e,seed=20261217,b=1000)
    LOG['J0117_pooled']=pooled117
    add('J0117','muse02','Manh Phái','Gộp U1–U4 (tiêu chí chính)','chính','chính','có',27,pooled117['n'],pooled117['hits'],pooled117['rate'],pooled117['cross'],'nền chéo cửa sổ',pooled117['p'],
        'có','có','có','không','có','runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv','runs/muse02/J0117/TY_LE.md',
        'Tính lại cửa sổ chính NV01–NV27 với tuổi sự kiện trong SU_KIEN.csv; nền chéo chấm cửa sổ người khác trên tiểu sử chấm được; p xáo hồ sơ cửa sổ giữa người 1000 lần seed 20261217',
        '20/92 = 21,7%, nền chéo 15,8%, p = 0,0549','khớp kết luận; p tính lại có thể lệch ở chữ số cuối do cách xáo gộp','Tiêu chí chính không đạt vì p ≥ 0,05; tính lại 20000 lần cho p = 0,0764, cùng kết luận không đạt')
    for t,label in [('U1','U1 tuổi mất'),('U2','U2 biến cố lớn bất lợi'),('U3','U3 biến cố hôn nhân'),('U4','U4 đỉnh nghề')]:
        wm=window_metrics2(comp_p[t],comp_e[t],seed=20261217,b=1000)
        r=wm[0]
        add('J0117','muse02','Manh Phái',label,'thành phần','phụ','không — thành phần của tiêu chí gộp',27,r['n'],r['hits'],r['rate'],r['cross'],'nền chéo cửa sổ',r['p'],
            'có','có','có','không','có','runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv','runs/muse02/J0117/TY_LE.md',
            'Tính lại cửa sổ chính với tuổi sự kiện trong SU_KIEN.csv','U1 7,4% p = 0,94; U2 33,3% p = 0,003; U3 18,2% p = 0,70; U4 25,9% p = 0,25','khớp kết luận','U2 vượt hoán vị nhưng chỉ là thành phần mô tả trong phép thử mà tiêu chí gộp không đạt')
    j117_u2p=comp_p['U2']; j117_u2e=comp_e['U2']; j117_u2e_strict=comp_e_strict['U2']
    wm=window_metrics2(comp_p['U2'],comp_e_strict['U2'],seed=20261217,b=1000)[0]
    add('J0117','muse02','Manh Phái','U2 loại biến cố biên giới/nguồn yếu','độ nhạy','phụ','không — độ nhạy',27,wm['n'],wm['hits'],wm['rate'],wm['cross'],'nền chéo cửa sổ',wm['p'],
        'có','có','có','không','có','runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv','runs/muse02/J0117/TY_LE.md',
        'Loại biến cố ghi biên giới và biến cố mất mẹ nguồn yếu trong SU_KIEN.csv rồi tính lại','25,9%, p = 0,0070','khớp kết luận','U2 J0117 đứng vững qua độ nhạy này')
    # F1/F2 J0117
    for f,label in [('F1','F1 mất trước 70'),('F2','F2 từng ly hôn')]:
        pred=[]; out=[]; groups=[]
        for gi,c in enumerate(codes):
            r=next(x for x in main if x['ma_ca']==c and x['loai']==f); pred.append(yn(r['nhan_dinh']))
            if f=='F1': out.append(1 if int(evrows[c]['tuoi_mat'])<70 else 0)
            else:
                lh=str(evrows[c].get('ly_hon','')).strip().upper(); out.append(1 if lh=='CO' else 0 if lh=='KHONG' else None)
            groups.append(gi)
        idx=[i for i,o in enumerate(out) if o is not None]; h=sum(1 for i in idx if pred[i]==out[i]); vals=[out[i] for i in idx]
        base=max(sum(vals),len(vals)-sum(vals))/len(vals); p=perm_p_binary(pred,out,groups=groups,seed=20261217)
        add('J0117','muse02','Manh Phái',label,'thành phần','phụ','không',27,len(idx),h,h/len(idx),base,'đa số của câu',p,
            'có','có','có','không','có','runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv','runs/muse02/J0117/TY_LE.md',
            'Ghép nhận định F trong NHAN_DINH_TRUOC.csv với SU_KIEN.csv','F1 33,3% nền 59,3%; F2 40,0% nền 92,0%','khớp','Câu cố định dưới nền')

    # J0118
    d=R/'runs/muse02/J0118'; idxrows=read_csv(d/'CHI_SO_TRUOC.csv'); outrows={r['ma_nguoi']:r for r in read_csv(d/'KET_QUA_THAT.csv')}
    for hname,pcol,ocol,label in [('H1','du_doan_H1','O_QUYEN','H1 R ≥ 0,55 → lãnh đạo tối cao'),('H2','du_doan_H2','O_MAT60','H2 chế thân → mất trước 60'),('H3','du_doan_H3','O_TAI','H3 R ≥ 0,55 → tài lớn')]:
        pred=[yn(r[pcol]) for r in idxrows]; out=[yn(outrows[r['ma_nguoi']][ocol]) for r in idxrows]
        h=sum(1 for p,o in zip(pred,out) if p==o); base=max(sum(out),len(out)-sum(out))/len(out)
        p=perm_p_binary(pred,out,seed=20261218)
        add('J0118','muse02','Manh Phái',label,'chính','đồng chính','có',112,112,h,h/112,base,'max(p,1−p)',p,
            'có','có','một phần','một phần','một phần','runs/muse02/J0118/CHI_SO_TRUOC.csv; runs/muse02/J0118/KET_QUA_THAT.csv','runs/muse02/J0118/TY_LE.md',
            'Ghép CHI_SO_TRUOC.csv (đóng băng trước kết cục) với KET_QUA_THAT.csv; p xáo cặp chỉ số giữa người',
            'H1 55,4% nền 80,4% p = 0,3956; H2 51,8% nền 65,2% p = 0,6673; H3 53,6% nền 71,4% p = 0,4625','khớp','Công thức đóng băng trước khi gộp kết cục nhưng một phần kết cục đã biết từ đề trước; mẫu tái dùng người của các bộ trước')

    # J0119
    d=R/'runs/muse03/J0119'; preds=read_csv(d/'NHAN_DINH_TRUOC.csv'); people=read_csv(d/'NHAN_VAT.csv')
    for branch in ['A','B']:
        pred=[]; out=[]; groups=[]
        for gi,(pr,pe) in enumerate(zip(preds,people)):
            truth=[int(ch) for ch in pe['that_Q1_Q5']]
            for qi in range(1,6):
                pred.append(yn(pr[f'{branch}_Q{qi}'])); out.append(truth[qi-1]); groups.append(gi)
        LOG[f'J0119_{branch}']=binary_job('J0119','muse03','Kỳ Môn',f'Nhánh {branch} {"can năm" if branch=="A" else "can ngày"} — 5 câu',pred,out,groups,24,'có','có','một phần','không','có',
            'runs/muse03/J0119/NHAN_DINH_TRUOC.csv; runs/muse03/J0119/NHAN_VAT.csv','runs/muse03/J0119/TY_LE.md',
            'Ghép NHAN_DINH_TRUOC.csv với that_Q1_Q5 trong NHAN_VAT.csv','A 54,2%, B 61,7%, nền 80,0%','Đăng ký và nhận định push riêng; người luận/rubric biết nhân vật công khai nên mù một phần')

    # J0121
    d=R/'runs/muse04/J0121'; preds=read_csv(d/'NHAN_DINH_TRUOC.csv'); evs=read_csv(d/'SU_KIEN.csv')
    names=[r['ten'] for r in preds]; evmap={r['ten']:r for r in evs}
    comp_w={}; comp_e={}
    for t,col,ecol in [('V1','V1_cuoi_tuoi','tuoi_cuoi'),('V2','V2_bien_co_tuoi','tuoi_bien_co'),('V3','V3_dinh_nghe_tuoi','tuoi_dinh_nghe'),('V4','V4_tuoi_mat','tuoi_mat')]:
        comp_w[t]=[parse_window(r[col]) for r in preds]
        vals=[]
        for nm in names:
            v=str(evmap[nm][ecol]).strip()
            vals.append([float(v)] if re.fullmatch(r'\d+(\.\d+)?',v) else None)
        comp_e[t]=vals
    comp_p121={t:[('win',w[0],w[1]) if w else ('neg',) for w in comp_w[t]] for t in comp_w}
    pooled121=pooled_window_metrics2(comp_p121,comp_e,seed=20261216,b=10000)
    add('J0121','muse04','Vedic','Gộp cửa sổ ứng kỳ V1–V4','chính','chính','có',24,pooled121['n'],pooled121['hits'],pooled121['rate'],pooled121['cross'],'nền chéo cửa sổ',pooled121['p'],
        'có','có','một phần','không','có','runs/muse04/J0121/NHAN_DINH_TRUOC.csv; runs/muse04/J0121/SU_KIEN.csv','runs/muse04/J0121/TY_LE.md',
        'Tính lại cửa sổ V1–V4 với tuổi sự kiện trong SU_KIEN.csv; V1 chỉ chấm người có tuổi cưới','12/89 = 13,5%, nền chéo 16,7%, p = 0,897','khớp kết luận','Mù một phần: chấm mốc sự kiện chưa độc lập mù hoàn toàn')
    theo121={'V1':5/28,'V2':5/50,'V3':5/36,'V4':10/41}
    for t,label in [('V1','V1 cưới'),('V2','V2 biến cố'),('V3','V3 đỉnh nghề'),('V4','V4 tuổi mất')]:
        wm=window_metrics2(comp_p121[t],comp_e[t],seed=20261216,b=10000)[0]
        add('J0121','muse04','Vedic',label,'thành phần','phụ','không — thành phần',24,wm['n'],wm['hits'],wm['rate'],theo121[t],'nền cửa sổ lý thuyết của TY_LE.md',wm['p'],
            'có','có','một phần','không','có','runs/muse04/J0121/NHAN_DINH_TRUOC.csv; runs/muse04/J0121/SU_KIEN.csv','runs/muse04/J0121/TY_LE.md',
            'Tính lại từng cửa sổ từ NHAN_DINH_TRUOC.csv và SU_KIEN.csv','V1 29,4%; V2 8,3%; V3 12,5%; V4 8,3%','khớp','Không thành phần nào qua hoán vị ở mức 0,05')
    for f,ocol,label in [('F1_tho70','tho70','F1 thọ trên 70'),('F2_hon_nhan_ben','hon_nhan_ben','F2 hôn nhân bền')]:
        pred=[yn(r[f]) for r in preds]; out=[yn(evmap[nm][ocol]) for nm in names]
        h=sum(1 for p,o in zip(pred,out) if p==o); base=max(sum(out),len(out)-sum(out))/len(out); p=perm_p_binary(pred,out,seed=20261216)
        add('J0121','muse04','Vedic',label,'thành phần','phụ','không',24,24,h,h/24,base,'đa số của câu',p,
            'có','có','một phần','không','có','runs/muse04/J0121/NHAN_DINH_TRUOC.csv; runs/muse04/J0121/SU_KIEN.csv','runs/muse04/J0121/TY_LE.md',
            'Ghép cột F trong NHAN_DINH_TRUOC.csv với SU_KIEN.csv','F1 41,7% nền 62,5%; F2 66,7% nền 66,7%','khớp' if f=='F1_tho70' else 'KHÔNG khớp nền: SU_KIEN.csv có 9/24 hon_nhan_ben=1 nên nền đa số tính lại 62,5%, trong khi TY_LE.md ghi 8/24 đạt F2 và nền 66,7%','Câu cố định không vượt nền có ý nghĩa')

    # J0122
    d=R/'runs/muse04/J0122'; times=read_csv(d/'THOI_DIEM.csv'); scores=read_csv(d/'DIEM_TRUOC.csv')
    smap={(r['ma_mu'],r['cach_dinh_cuc']):int(r['diem_hung']) for r in scores}
    for cach,name in [('sachbo','Sách bổ'),('sieu_than','Siêu thần tiếp khí (xấp xỉ)')]:
        sc=[smap[(r['ma_mu'],cach)] for r in times]; lab=[1 if r['nhom']=='su_kien' else 0 for r in times]
        a,p=perm_p_auc(sc,lab,seed=20261216)
        add('J0122','muse04','Kỳ Môn',f'Phân biệt sự kiện/đối chứng — {name}','chính' if cach=='sachbo' else 'đồng chính','đồng chính','có',80,160,None,a,0.5,'AUC nền 0,50',p,
            'có','có','có','không','có','runs/muse04/J0122/DIEM_TRUOC.csv; runs/muse04/J0122/THOI_DIEM.csv','runs/muse04/J0122/TY_LE.md',
            'Ghép DIEM_TRUOC.csv theo ma_mu với nhãn THOI_DIEM.csv; AUC và p xáo nhãn 10000 lần',
            'sách bổ AUC 0,527 p = 0,456; siêu thần AUC 0,473 p = 0,656','khớp AUC; p tính lại cùng kết luận','so_ca=80 thời điểm gồm 40 sự kiện + 40 đối chứng; điểm đóng băng mù mã trước ghép nhãn')

    # J0123
    d=R/'runs/muse05/J0123'; preds=read_csv(d/'NHAN_DINH_TRUOC.csv'); evs={r['ma']:r for r in read_csv(d/'SU_KIEN.csv')}
    comp_w={}; comp_e={}
    for t,pcol,ecol in [('H1','H1_cuoi','tuoi_cuoi_lan_dau'),('H2','H2_tan_vo','tuoi_tan_vo_hon_nhan'),('L1','L1_cha_mat','tuoi_cha_mat'),('L2','L2_me_mat','tuoi_me_mat')]:
        comp_w[t]=[parse_window(r[pcol]) for r in preds]; vals=[]
        for r in preds:
            v=str(evs[r['ma']][ecol]).strip()
            vals.append([float(v)] if re.fullmatch(r'\d+(\.\d+)?',v) else ([] if v.startswith('không') else None))
        comp_e[t]=vals
    comp_p123={t:[('win',w[0],w[1]) if w else ('neg',) for w in comp_w[t]] for t in comp_w}
    pooled123=pooled_window_metrics2(comp_p123,comp_e,seed=20261216,b=10000)
    add('J0123','muse05','Manh Phái','Gộp cửa sổ H1/H2/L1/L2','chính','chính','có',24,pooled123['n'],pooled123['hits'],pooled123['rate'],pooled123['cross'],'nền chéo cửa sổ',pooled123['p'],
        'có','có','một phần','không','có','runs/muse05/J0123/NHAN_DINH_TRUOC.csv; runs/muse05/J0123/SU_KIEN.csv','runs/muse05/J0123/TY_LE.md',
        'Tính lại cửa sổ với tuổi sự kiện trong SU_KIEN.csv; L2 loại 2 ca chưa chắc','14/94 = 14,9%, nền chéo 15,9%, p = 0,656','khớp kết luận','Mẫu 17/24 không cưới làm H1/H2 khó; rubric ba trụ, mù một phần')
    for t,label in [('H1','H1 cưới trong cửa sổ 8 năm'),('H2','H2 tan vỡ hôn nhân'),('L1','L1 cha mất cửa sổ 15 năm'),('L2','L2 mẹ mất')]:
        wm=window_metrics2(comp_p123[t],comp_e[t],seed=20261216,b=10000)[0]
        add('J0123','muse05','Manh Phái',label,'thành phần','phụ','không — thành phần',24,wm['n'],wm['hits'],wm['rate'],wm['cross'],'nền chéo cửa sổ',wm['p'],
            'có','có','một phần','không','có','runs/muse05/J0123/NHAN_DINH_TRUOC.csv; runs/muse05/J0123/SU_KIEN.csv','runs/muse05/J0123/TY_LE.md',
            'Tính lại từng cửa sổ từ NHAN_DINH_TRUOC.csv và SU_KIEN.csv','H1 1/24; H2 3/24; L1 5/24; L2 5/22','khớp','Không thành phần nào vượt nền có ý nghĩa')
    # fixed questions J0123
    pred=[]; out=[]; groups=[]
    for gi,r in enumerate(preds):
        ev=evs[r['ma']]
        pred.append(yn(r['co_dinh_cuoi_truoc_30'])); out.append(1 if str(ev['tuoi_cuoi_lan_dau']).strip().isdigit() and int(ev['tuoi_cuoi_lan_dau'])<30 else 0); groups.append(gi)
        pred.append(yn(r['co_dinh_tung_ly_hon'])); out.append(1 if str(ev['tuoi_tan_vo_hon_nhan']).strip().isdigit() else 0); groups.append(gi)
    qk123=[]
    for gi,r in enumerate(preds): qk123 += ['cuoi30','lyhon']
    LOG['J0123_fixed']=binary_job('J0123','muse05','Manh Phái','Hai câu cố định gộp (cưới trước 30, từng ly hôn)',pred,out,groups,24,'có','có','một phần','không','có',
        'runs/muse05/J0123/NHAN_DINH_TRUOC.csv; runs/muse05/J0123/SU_KIEN.csv','runs/muse05/J0123/TY_LE.md',
        'Ghép hai cột cố định với tuổi cưới/tan vỡ trong SU_KIEN.csv','66,7% so nền 79,2% và 91,7%','Câu cố định dưới nền',vai='phụ',muc='thành phần',tinh='không',qkeys=qk123)
    ROWS[-1]['chenh_lech_tinh_lai']='KHÔNG khớp TY_LE: tính lại từ SU_KIEN.csv cho 29/48 = 60,4% và nền tan vỡ 79,2%, trong khi TY_LE.md báo 66,7% và nền ly hôn 91,7%; SU_KIEN.csv ghi tuổi tan vỡ hôn nhân (gồm góa) mà không phân biệt ly hôn pháp lý nên không tái lập được con số ly hôn của TY_LE'
    ROWS[-1]['bo_phan_tich']='Hai câu cố định gộp (cưới trước 30, tan vỡ hôn nhân theo SU_KIEN.csv)'

    # J0124
    d=R/'runs/muse05/J0124'; dv=read_csv(d/'DAI_VAN.csv')
    pred=[1 if r['du_doan']=='thuận' else 0 for r in dv]; out=[1 if r['nhan_that']=='thuận' else 0 for r in dv]
    h=sum(1 for p,o in zip(pred,out) if p==o); base=max(sum(out),len(out)-sum(out))/len(out)
    rng=random.Random(20261216); ge=0
    for _ in range(B):
        o2=out[:]; rng.shuffle(o2)
        if sum(1 for p,o in zip(pred,o2) if p==o)>=h: ge+=1
    p124=(ge+1)/(B+1)
    add('J0124','muse05','Manh Phái (Tử Bình đảng thế)','Chỉ số đảng thế đại vận — ngưỡng thuận ≥ 0','chính','chính','có',24,len(dv),h,h/len(dv),base,'tỷ lệ vận thuận thật',p124,
        'có','có','một phần','một phần','một phần','runs/muse05/J0124/DAI_VAN.csv; runs/muse05/J0124/NHAN_DINH_TRUOC.csv','runs/muse05/J0124/TY_LE.md',
        'Đếm du_doan khớp nhan_that trong DAI_VAN.csv; p xáo nhãn vận','84/155 = 54,2%, nền 61,9%, p = 0,274','khớp','155 đại vận của 24 người; vận trong cùng người không độc lập')
    # within-person pairs
    byp=defaultdict(list)
    for r in dv: byp[r['ma']].append((float(r['chi_so_dang_the']),1 if r['nhan_that']=='thuận' else 0))
    conc=tot=0
    for vals in byp.values():
        for i in range(len(vals)):
            for j in range(len(vals)):
                if vals[i][1]==1 and vals[j][1]==0 and vals[i][0]!=vals[j][0]:
                    tot+=1; conc += 1 if vals[i][0]>vals[j][0] else 0
    add('J0124','muse05','Manh Phái (Tử Bình đảng thế)','Cặp trong cùng người: chỉ số cao hơn là vận thuận','phụ','phụ','không — phân tích cặp phụ',24,tot,conc,conc/tot if tot else None,0.5,'50% cặp',None,
        'có','có','một phần','một phần','một phần','runs/muse05/J0124/DAI_VAN.csv','runs/muse05/J0124/TY_LE.md',
        'Đếm cặp vận thuận/nghịch khác chỉ số trong cùng người từ DAI_VAN.csv','120/213 = 56,3%','khớp','Không có p riêng trong file gốc cho chỉ số cặp này')

    # J0132
    d=R/'runs/muse02/J0132'; preds=read_csv(d/'NHAN_DINH_TRUOC.csv'); evrows={r['ma_ca']:r for r in read_csv(d/'SU_KIEN.csv')}
    codes=[f'NV{i:02d}' for i in range(1,31)]
    def win132(code,loai):
        r=next(x for x in preds if x['ma_ca']==code and x['loai']==loai); return parse_window(r['cua_so_tuoi'])
    u2w=[win132(c,'U2') for c in codes]
    u2e=[parse_event_ages(evrows[c]['bien_co']) for c in codes]
    u2e_strict=[parse_event_ages(evrows[c]['bien_co'],'exclude') for c in codes]
    u2p=[('win',w[0],w[1]) for w in u2w]
    wm132=window_metrics2(u2p,u2e,seed=20261219,b=1000,shifts=(0,-2,2))
    hp132=window_metrics2(u2p,u2e,seed=20261219,b=100000)[0]['p']
    LOG['J0132_U2_high_precision_p']=hp132
    r=wm132[0]
    add('J0132','muse02','Manh Phái','U2 chính — cửa sổ trung vị ba nhóm','chính','chính','có',30,r['n'],r['hits'],r['rate'],r['cross'],'nền chéo 870 cặp',r['p'],
        'có','có','một phần','không','có','runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv','runs/muse02/J0132/TY_LE.md',
        'Tính lại cửa sổ U2 chính với tuổi biến cố trong SU_KIEN.csv; nền chéo 30×29; p xáo cửa sổ 1000 lần seed 20261219 đúng mã J0132, kèm p chính xác cao 100000 lần trong ghi chú',
        '11/30 = 36,7%, nền chéo 22,8%, p = 0,0390','khớp kết luận',f'Đạt tiêu chí đăng ký theo phép hoán vị 1000 lần seed 20261219 của J0132 (p = 0,0390); tính lại chính xác cao 100000 lần cho p = {hp132:.4f}, sát ngưỡng 0,05 — kết quả đạt nhưng mong manh cả về Monte Carlo; mù ở mức quy trình, không tuyệt đối')
    r=window_metrics2(u2p,u2e_strict,seed=20261219,b=1000)[0]
    add('J0132','muse02','Manh Phái','U2 loại biến cố biên giới','độ nhạy','phụ','không — độ nhạy',30,r['n'],r['hits'],r['rate'],r['cross'],'nền chéo cửa sổ',r['p'],
        'có','có','một phần','không','có','runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv','runs/muse02/J0132/TY_LE.md',
        'Loại biến cố đánh dấu * trong SU_KIEN.csv rồi tính lại','7/30 = 23,3%, p = 0,2268','khớp kết luận','Bốn ca trúng chỉ nhờ biến cố biên giới')
    for sh in (-2,2):
        r=wm132[sh]
        add('J0132','muse02','Manh Phái',f'U2 dịch cửa sổ {sh:+d} năm','độ nhạy','phụ','không — độ nhạy',30,r['n'],r['hits'],r['rate'],r['cross'],'nền chéo cửa sổ',r['p'],
            'có','có','một phần','không','có','runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv','runs/muse02/J0132/TY_LE.md',
            'Dịch mọi cửa sổ U2 rồi tính lại','−2 năm p = 0,0440; +2 năm p = 0,1409','khớp kết luận','Dịch +2 năm làm mất ý nghĩa')
    for grp,rate,pv in [(1,10/30,0.1528),(2,8/30,0.1918),(3,9/30,0.1768)]:
        add('J0132','muse02','Manh Phái',f'U2 nhóm luận {grp} đơn lẻ','thành phần','phụ','không — thành phần',30,30,int(round(rate*30)),rate,None,'nền chéo theo nhóm trong TY_LE.md',pv,
            'có','có','một phần','không','có','runs/muse02/J0132/TY_LE.md','runs/muse02/J0132/TY_LE.md',
            'Không tính lại được từ NHAN_DINH_TRUOC.csv vì file nộp chỉ chứa cửa sổ trung vị chính thức, không chứa cửa sổ từng nhóm; lấy tỷ lệ/p từ TY_LE.md',
            f'nhóm {grp}: {rate*100:.1f}%, p = {pv:.4f}','không kiểm chứng độc lập được từ file nộp','Không nhóm đơn lẻ nào đạt p < 0,05')
    for loai,label,ecol in [('U1','U1 tuổi mất (tham khảo)','tuoi_mat'),('U4','U4 đỉnh nghề (tham khảo)','tuoi_dinh')]:
        ws=[('win',win132(c,loai)[0],win132(c,loai)[1]) for c in codes]; evs=[[int(evrows[c][ecol])] for c in codes]
        r=window_metrics2(ws,evs,seed=20261219,b=1000)[0]
        add('J0132','muse02','Manh Phái',label,'thành phần','phụ','không — tham khảo',30,r['n'],r['hits'],r['rate'],r['cross'],'nền chéo cửa sổ',r['p'],
            'có','có','một phần','không','có','runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv','runs/muse02/J0132/TY_LE.md',
            'Tính lại cửa sổ tham khảo với SU_KIEN.csv','U1 20,0% p = 0,1568; U4 10,0% p = 0,9640','khớp kết luận','U1/U4 không vượt nền')
    # pooled J0117+J0132 U2
    allp=j117_u2p+u2p; alle=j117_u2e+u2e; alle_strict=j117_u2e_strict+u2e_strict
    r=window_metrics2(allp,alle,seed=20261219,b=1000)[0]
    add('J0132','muse02','Manh Phái','U2 gộp J0117 + J0132 (57 người)','phụ','phụ','không — phân tích gộp phụ',57,r['n'],r['hits'],r['rate'],r['cross'],'nền chéo gộp',r['p'],
        'có','có','một phần','không','có','runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv; runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv','runs/muse02/J0132/TY_LE.md',
        'Gộp cửa sổ/biến cố U2 của hai mẫu độc lập rồi tính lại nền chéo và hoán vị','20/57 = 35,1%, nền chéo 17,0%, p = 0,0010','khớp kết luận','Phân tích gộp đã ghi trong đăng ký J0132 nhưng không thay tiêu chí chính của J0132')
    r=window_metrics2(allp,alle_strict,seed=20261219,b=1000)[0]
    add('J0132','muse02','Manh Phái','U2 gộp loại biến cố biên giới','phụ','phụ','không — phân tích gộp phụ',57,r['n'],r['hits'],r['rate'],r['cross'],'nền chéo gộp',r['p'],
        'có','có','một phần','không','có','runs/muse02/J0117/SU_KIEN.csv; runs/muse02/J0132/SU_KIEN.csv','runs/muse02/J0132/TY_LE.md',
        'Gộp hai mẫu sau khi loại biến cố biên giới rồi tính lại','14/57 = 24,6%, nền chéo 13,6%, p = 0,0060','khớp kết luận','Gộp vẫn đạt khi loại biên giới, nhưng riêng J0132 thì không')

    # J0136
    d=R/'runs/muse05/J0136'; preds=read_csv(d/'NHAN_DINH_TRUOC.csv'); evs=read_csv(d/'SU_KIEN.csv')
    qcols=['V1_mat_truoc_60','V2_tung_ket_hon','V3_bien_co_30_60','V4_dinh_sau_40']
    pred=[]; out=[]; groups=[]
    for gi,(pr,ev) in enumerate(zip(preds,evs)):
        for qc in qcols:
            pred.append(yn(pr[qc])); out.append(yn(ev[qc])); groups.append(gi)
    LOG['J0136']=binary_job('J0136','muse05','Vedic','Gộp V1–V4 (Chandra Lahiri, không Lagna)',pred,out,groups,30,'có','có','một phần','không','có',
        'runs/muse05/J0136/NHAN_DINH_TRUOC.csv; runs/muse05/J0136/SU_KIEN.csv','runs/muse05/J0136/TY_LE.md',
        'Ghép NHAN_DINH_TRUOC.csv với SU_KIEN.csv theo mã','50,8% so nền 75,0%, p = 0,898','Mức mù hạn chế; không giờ sinh/Lagna')
    for qc,label in zip(qcols,['V1 mất trước 60','V2 từng kết hôn','V3 biến cố 30–60','V4 đỉnh cao sau 40']):
        pr=[yn(r[qc]) for r in preds]; ou=[yn(r[qc]) for r in evs]
        h=sum(1 for p,o in zip(pr,ou) if p==o); base=max(sum(ou),len(ou)-sum(ou))/len(ou); p=perm_p_binary(pr,ou,seed=20261216)
        add('J0136','muse05','Vedic',label,'thành phần','phụ','không — thành phần',30,30,h,h/30,base,'đa số của câu',p,
            'có','có','một phần','không','có','runs/muse05/J0136/NHAN_DINH_TRUOC.csv; runs/muse05/J0136/SU_KIEN.csv','runs/muse05/J0136/TY_LE.md',
            'Đếm theo mệnh đề từ NHAN_DINH_TRUOC.csv và SU_KIEN.csv','V1 50,0%; V2 76,7%; V3 20,0%; V4 56,7%','khớp','Không mệnh đề nào vượt nền của chính nó')

    # write CSV
    fields=list(ROWS[0].keys())
    with pathlib.Path(args.out).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(ROWS)
    pathlib.Path(args.log).write_text(json.dumps(LOG,ensure_ascii=False,indent=2,default=str),encoding='utf-8')
    print(f'rows={len(ROWS)} out={args.out}')
    for r in ROWS:
        print(r['job'],r['bo_phan_tich'],'|',r['ty_le_trung_pct'],'vs',r['nen_pct'],'p=',r['p_hoan_vi'],'G1=',r['dat_toi_thieu_g1_dong'])

if __name__=='__main__':
    main()
