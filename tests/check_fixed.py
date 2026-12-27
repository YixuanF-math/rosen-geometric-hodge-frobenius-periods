"""Finite arithmetic checks for the fixed-prime part, using only Python 3.9+.
They do not establish the approximation or comparison arguments.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

def deriv(P,p):
    # The operator y(y-p) d/dy divided by p in ascending order.
    out=[F(0) for _ in range(len(P)+1)]
    for j,h in enumerate(P):
        out[j]-=j*h
        out[j+1]+=F(j,p)*h
    return out

def apply_filter(P,p,M,e0,d):
    for j in range(1,e0*M+1):
        for _ in range(d):
            Q=deriv(deriv(P,p),p)
            P=[a-F(e0**2,j**2)*b for a,b in zip(P+[F(0),F(0)],Q)]
    return P

def at(P,p,j):
    return sum(h*comb(i,j)*p**(i-j) for i,h in enumerate(P) if i>=j)

def validate():
    count=0
    for p,N,M,e0,d in product([3,5,101],[1,4,12],[1,3,6],[1,2],[1,2]):
        H=[F((-3)**i,i+1) for i in range(N+4)]
        z=at(H,p,0)
        b=z+F(p**(N+2),2)
        P=H[:N]+[(b-at(H[:N],p,0))/p**N]
        assert P[-1]==at(H[N:],p,0)+(b-z)/p**N
        R=apply_filter(P,p,M,e0,d)
        assert R[:N]==apply_filter(H,p,M,e0,d)[:N]
        assert at(R,p,0)==b
        assert not any(at(R,p,j) for j in range(1,M+1))
        x=p**5
        E=b-at(R,p+x,0)
        assert at(R,p+x,0)+E==b
        assert E==-sum(at(R,p,j)*x**j for j in range(M+1,len(R)))
        count+=1
    print(count,'terminal values, Taylor jets and residuals checked.')

def scales():
    K=F('0.61')
    H=K*F('0.85')
    D=K*F('0.7')
    beta=F('0.80')
    mu=F('0.31')
    a0=F('0.4')
    g0=F('0.97')
    t=F('0.004')
    gaps={}
    for a,g in product([a0-t,a0+t],[g0-t,g0+t]):
        vals=dict(precision=K-(1-a), height=1-a-H, jets=beta+mu-1,
            base=beta-a, ordinary=g-a-mu, scalar=g-a-H, density=1-a-D,
            active=1-g, filter=beta-a, cusp=1-beta, pole=g-beta)
        assert min(vals.values())>0
        for name,value in vals.items():
            gaps[name]=min(value,gaps.get(name,value))
    assert F('0.85')>2*F('0.15')+F('0.45')
    assert 1+F('.15')-F('.70')==F('.45')
    print('Minimum exponent margins including the endpoints')
    for k,v in gaps.items():print(' ',k,str(v))

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions are required.')
    scales()
    validate()
