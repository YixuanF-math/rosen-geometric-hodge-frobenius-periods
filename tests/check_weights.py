from fractions import Fraction as F
from itertools import combinations
from random import Random
rng=Random(127)
delta=F(1,240)
eps=F(1,36000)
s=1-delta+F(101,20)*eps
eta=1-s
beta=1-delta+3*eps
mu=F(75)
rho=delta+beta-1
ns=0; np=0
for n in range(1,5):
 for ws in combinations(range(-7,8),n):
  b=-min(ws); A=max(ws)
  for a in ws:
   for r in ws:
    if r>a: continue
    # Hodge pair (p,q) and (p',q'), and their conjugates
    p=rng.randrange(-12,12);pp=rng.randrange(-12,12)
    assert (p-pp)+(r-p-a+pp)==r-a
    assert -pp + (pp-a)==-a
    actual_t=[];actual_v=[];ideal_t=[];ideal_v=[]
    for u in ws:
     if a>u:continue
     d=u+b
     t=mu+delta*d/2-F(d,2)+beta*(u-a+b+r)/2
     v=t-delta*u/2
     ti=mu+s*(r-a)/2
     vi=ti-eta*u/2
     assert abs(t-ti)<=36*eps and abs(v-vi)<=54*eps
     assert mu-delta*(A+b)-delta*max(0,-b)/2-1+F(r-a,2) < min(t,v,ti,vi)
     actual_t.append(t); actual_v.append(v);ideal_t.append(ti);ideal_v.append(vi)
    assert max(actual_v)==mu+rho*b/2+(beta*r-a)/2
    assert max(ideal_v)==mu+(s*r-a)/2
    assert max(ideal_v)==mu+(s*(r-a)-eta*a)/2
    if a==r:
     assert max(actual_t)==mu+rho*(A+b)/2
     assert max(ideal_t)==mu
    np+=1
  ns+=1
print('Weight lists',ns,'prefix blocks',np,'including both signs, odd weights and mixed non-Tate types.')

