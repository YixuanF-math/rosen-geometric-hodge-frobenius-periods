"""Sanity checks for the conventions in Sections 3-4.
The finite loops test identities, never the density statements.
"""
from fractions import Fraction
from itertools import permutations
from math import gcd
from random import Random

def check_kummer():
    checked=0
    for p in range(3,1500,2):
        if any(p%d==0 for d in range(3,int(p**0.5)+1,2)):
            continue
        for a,b in [(2,1),(3,1),(-2,1),(7,5),(13,2),(-17,31)]:
            if gcd(p,a*b*(a-b))!=1:
                continue
            m=p**3
            z=a*pow(b,-1,m)%m
            A=pow(z,p-1,m)
            c=(pow(A,-1,m)-1)*pow(z-1,-1,m)%m
            u=(1+c*(z-1))%m
            assert c%p==0 and pow(z,p,m)*u%m==z
            # Mod p^2 log(1+pc)=pc for odd p.
            assert (-(u-1)-(A-1))%(p*p)==0
            assert (((A-1)//p)%p==0)==(A%(p*p)==1)
            checked+=1
    return checked

def cycles(p):
    used=set()
    for i in range(len(p)):
        if i in used: continue
        a=[]; j=i
        while j not in used:
            used.add(j);a.append(j);j=p[j]
        yield a

def check_newton():
    # The characteristic polynomial of n mu(t) factors by cycles.
    # Compute every Laurent coefficient, including any cancellations.
    rng=Random(1177)
    checked=0
    for d in range(1,8):
        for p in permutations(range(d)):
            w=[rng.randint(-5,7) for _ in p]
            slopes=[];terms={(0,0):1}
            for a in cycles(p):
                exponent=sum(w[i] for i in a)
                slopes.extend([Fraction(exponent,len(a))]*len(a))
                new=terms.copy()
                for (degree,k),v in terms.items():
                    i=(degree+len(a),k+exponent)
                    new[i]=new.get(i,0)-v
                terms=new
            slopes.sort(); total=0
            for i in range(1,d+1):
                total+=slopes[i-1]
                vals=[k for (deg,k),v in terms.items() if deg==i and v!=0]
                assert not vals or min(vals)>=total
                if i==d or slopes[i-1]<slopes[i]:
                    assert vals and min(vals)==total
            checked+=1
    return checked

def compose(p,q):
    return tuple(p[j] for j in q)

def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))

def check_artin():
    # e(tau) tensor delta_tau is invariant under the diagonal action.
    # In split coordinates the pullback sends delta_tau to delta_(rho^-1 tau).
    G=list(permutations(range(4)))
    checked=0
    for rho in G:
        for tau in G:
            image=compose(inverse(rho),tau)
            for i in G:
                assert (compose(rho,i)==tau)==(i==image)
            checked+=1
    return checked

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    print('Kummer lift and logarithm congruences:',check_kummer())
    print('Artin permutations in a noncommutative group:',check_artin())
    print('Newton polygons of cyclic weight permutations:',check_newton())
