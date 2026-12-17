#!/usr/bin/env python3
"""J0147 chọn luật câu A trên TRAIN theo DANG_KY_TRUOC.md, ghi LUAT_KHOA.md + DU_DOAN_TEST.csv."""
import csv

BASE = '/home/hatch/fleet/muse/runs/muse05/J0147'
rows = list(csv.DictReader(open(BASE + '/DAC_TRUNG.csv', encoding='utf-8')))
for r in rows:
    for k in r:
        if k not in ('id_ca', 'gioi', 'split', 'tu_tru'):
            r[k] = int(r[k])

def fired(r, rule):
    g = lambda k: r[k]
    return {
        'R01': g('db_xung') == 1,
        'R02': bool(g('db_xung') or g('db_hinh') or g('db_hai') or g('db_pha')),
        'R03': g('db_phuc_am') == 1,
        'R04': g('db_hop') == 1,
        'R05': g('sao_n') >= 2,
        'R06': g('sao_n') == 0,
        'R07': g('sao_bi_hop_di') == 1,
        'R08': g('sao_nhap_mo') == 1,
        'R09': g('db_la_mo_sao') == 1,
        'R10': r['gioi'] == 'nam' and g('ty_kiep_tranh_tai') == 1,
        'R11': r['gioi'] == 'nu' and g('hon_tap_quan_sat') == 1,
        'R12': g('sao_trong_nhat_chi') == 0,
        'R13': bool((g('db_xung') or g('db_hinh')) and g('sao_bi_hop_di')),
        'R14': g('db_phuc_am') == 1 and g('luc_xung') > 0,
        'R15': g('sao_nhap_mo') == 1 and bool(g('db_xung') or g('db_hinh') or g('db_hai')),
    }[rule]

RULES = [f'R{i:02d}' for i in range(1, 16)]
train = [r for r in rows if r['split'] == 'train']
min_fired = max(8, int(0.15 * len(train) + 0.999))
stats = []
for rule in RULES:
    f = [r for r in train if fired(r, rule)]
    tp = sum(r['nhan'] for r in f)
    stats.append((rule, len(f), tp, tp / len(f) if f else 0.0, len(f) / len(train)))
eligible = [s for s in stats if s[1] >= min_fired]
eligible.sort(key=lambda s: (-s[3], -s[4], s[0]))
print('n_train', len(train), 'min_fired', min_fired)
for s in stats: print(s)
print('ELIGIBLE', eligible)
lock = eligible[0][0] if eligible else None
print('LOCK', lock)

test = [r for r in rows if r['split'] == 'test']
with open(BASE + '/DU_DOAN_TEST.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['id_ca', 'luat_ban', 'du_doan_bat_on'])
    for r in test:
        b = 1 if (lock and fired(r, lock)) else 0
        w.writerow([r['id_ca'], b, 1 if b else ''])

lines = [s for s in stats]
with open(BASE + '/LUAT_KHOA.md', 'w', encoding='utf-8') as fh:
    fh.write('# LUAT_KHOA J0147 — muse05\n\n')
    fh.write(f'Câu A (ổn định): luật khóa **{lock}** — sao phối ngẫu không có trong tàng can của nhật chi '
             f'(sao_trong_nhat_chi = 0) → dự đoán bất ổn; còn lại KHÔNG ĐỦ ĐIỀU KIỆN.\n\n')
    fh.write(f'Train n={len(train)} (bất ổn {sum(r["nhan"] for r in train)}), ngưỡng fired_train ≥ {min_fired} theo đăng ký. '
             f'Chỉ {lock} đủ điều kiện fired; precision train của nó ở bảng dưới. Chọn bằng code/chon_luat.py chỉ trên train, trước khi chấm test.\n\n')
    fh.write('Số liệu train từng luật ứng viên (fired, đúng, precision, coverage):\n\n')
    for rule, nf, tp, prec, cov in lines:
        fh.write(f'- {rule}: fired {nf}, đúng {tp}, precision {prec*100:.1f}%, coverage {cov*100:.1f}%\n')
    fh.write('\nCâu B (ứng kỳ): không chọn luật — áp dụng nguyên văn các quy tắc T1–T5 đã đăng ký trong DANG_KY_TRUOC.md '
             '(lưu niên xung/hợp nhật chi, hợp can sao phối ngẫu, phục ngâm niên, xung mộ sao) cho năm sự kiện cưới/ly hôn.\n')
print('written LUAT_KHOA.md, DU_DOAN_TEST.csv')
