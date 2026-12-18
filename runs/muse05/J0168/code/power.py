#!/usr/bin/env python3
"""Mô phỏng công suất cổng J0156: precision>=.70, coverage>=.15, fired>=15, Wilson_lo>base, q<.05 (xấp xỉ Fisher p<.05/8)."""
import math,random
def wilson_lo(k,n):
    if n==0: return 0
    p=k/n; z=1.96; d=1+z*z/n
    return (p+z*z/(2*n)-z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)))/d
def fisher_p(k,n,base):
    # binom tail approx one-sided
    return sum(math.comb(n,i)*base**i*(1-base)**(n-i) for i in range(k,n+1))
for base in (0.5,0.31,0.222):
    for fired in (9,15,25,40,60):
        need=None
        for k in range(fired+1):
            if k/fired>=0.70 and wilson_lo(k,fired)>base and fisher_p(k,fired,base)<0.05/8:
                need=k; break
        print(f"base={base} fired={fired} hits_can={need} precision_can={need/fired if need else None}")
    # sim power true precision .8, fired rate .2
    for ntest in (42,100,200,400):
        rng=random.Random(20261218); ok=0; T=2000
        for _ in range(T):
            fired=sum(1 for _ in range(ntest) if rng.random()<0.2)
            if fired<15: continue
            k=sum(1 for _ in range(fired) if rng.random()<0.8)
            if k/fired>=0.70 and wilson_lo(k,fired)>base and fisher_p(k,fired,base)<0.05/8: ok+=1
        print(f"  sim base={base} n_test={ntest} power_prec.8_cov.2={ok/T:.3f}")
