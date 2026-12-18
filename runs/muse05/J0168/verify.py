#!/usr/bin/env python3
import csv,json
a=list(csv.DictReader(open('KET_QUA_FIXED.csv',encoding='utf-8')))
assert len(a)==8 and all(r['gate_dat']=='False' for r in a)
tv02=[r for r in a if r['ma_luat']=='TV02'][0]
assert abs(float(tv02['precision'])-7/9)<1e-9
print('VERIFY OK J0168: 8 luat, 0 dat cong, TV02 precision 7/9')
