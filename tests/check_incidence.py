"""Integral stalk bases and twists in the construction of Section 7."""
from itertools import combinations
from math import comb

def incidence(s,q):
    cols=list(combinations(range(s),q))
    rows=list(combinations(range(s),q+1))
    D=[[sum((-1)**j for j in range(q+1) if v[:j]+v[j+1:]==u) for u in cols] for v in rows]
    return cols,rows,D

def verify(s,q):
    b,c,T=incidence(s,q-1)
    d,e,D=incidence(s,q)
    assert c==d
    I=[i for i,a in enumerate(b) if 0 not in a]
    J=[j for j,a in enumerate(c) if 0 in a]
    assert len(I)==len(J)==comb(s-1,q-1)
    assert all(T[j][i]==int(u==v) for u,i in enumerate(I) for v,j in enumerate(J))
    # D restricted to the complementary columns has a unit minor,
    # so the kernel basis above is saturated and of the correct rank.
    I2=[i for i,a in enumerate(d) if 0 not in a]
    J2=[j for j,a in enumerate(e) if 0 in a]
    assert len(I2)==len(J2)==comb(s-1,q)
    assert all(D[j][i]==int(u==v) for u,i in enumerate(I2) for v,j in enumerate(J2))
    for row in D:
        support=[(a,c) for a,c in enumerate(row) if c]
        assert all(sum(c*T[a][b0] for a,c in support)==0 for b0 in I)

def twist():
    count=0
    for ydim in range(8):
        for d in range(2*ydim+1):
            for t in range(-3,5):
                a=ydim+1
                ell=d+2*a
                N=2*(ydim+a+1)
                for c in range(max(1,N-ell+1),max(1,N-ell+1)+4):
                    m=2*N-ell-1
                    u=m-N+a+t
                    assert m-1-2*u==d-2*t
                    assert 2*(N+c)-m==ell+1+2*c
                    assert m>=3 and N+c>=m
                    assert u+N+c-m==c+a+t
                    count+=1
    return count

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    count=0
    for s in range(1,10):
        for q in range(1,s+1):
            verify(s,q)
            count+=1
    print('Saturated incidence kernels:',count)
    print('Cohomological degrees and Tate shifts:',twist())
