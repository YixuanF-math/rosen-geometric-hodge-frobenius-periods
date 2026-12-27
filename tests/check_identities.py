"""Exact finite checks for selected identities in the article.

Run with python check_identities.py using Python 3.9 or newer. These checks
do not establish the geometric or analytic comparison theorems.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

def binomial(n, j):
    """Binomial coefficient of an integer exponent, for j nonnegative."""
    return comb(n, j) if n >= 0 else (-1) ** j * comb(j - n - 1, j)

def check_inverse(pole, degree):
    # Columns have exponents m=-pole,...,degree-pole. The row j is
    # the j-th coefficient in (1+w)^m. After multiplying by
    # (1+w)^pole, translate w back to X-1.
    powers = range(-pole, degree - pole + 1)
    data = [[binomial(m, j) for m in powers] for j in range(degree+1)]
    inverse = [
        [sum((-1)**(h-i) * comb(h, i) * binomial(pole, h-j)
             for h in range(max(i,j), degree+1)) for j in range(degree+1)]
        for i in range(degree+1)
    ]
    for i, row in enumerate(inverse):
        for j, column in enumerate(zip(*data)):
            assert sum(a*b for a,b in zip(row, column)) == int(i == j)

def check_jets():
    # The truncated expansion of P^a around p has constant jet
    # after replacing each summand by binom(a,h) P^(a-h)(p-P)^h.
    # With P=p(1+X) the coefficient below is the one of X^j.
    for a, order in product([-300,-19,-1,0,1,18,99,999],range(1,22)):
        for j in range(order):
            value = sum((-1)**h * binomial(a,h) * binomial(a-h,j-h)
                        for h in range(j+1))
            assert value == (1 if j == 0 else 0)
        # 1-(1-HL)^order at HL=1+X.
        for n in range(order):
            value = sum((-1)**(j-1)*comb(order,j)*comb(j,n)
                        for j in range(1,order+1))
            assert value == (1 if n == 0 else 0)
    # In (z-x^p)^m the smallest TOTAL degree is m.
    for p,m in product([3,5,7,11,13,101],range(1,100)):
        assert min(p*(m-j)+j for j in range(m+1)) == m

def check_exponents():
    # Orders in k only. No claim is made for logarithmic constants.
    d = 8
    cases = 0
    for delta,ratio in product([F(1,200),F(1,500),F(1,100000)],[100,200,10000000]):
        eps = delta/ratio
        for aa,ss in product([0,F(1,10)],[5,F(51,10)]):
            a0 = 1-d*delta
            a, s = a0-aa*eps, 1-delta+ss*eps
            beta, w = 1-delta+3*eps,1-delta+2*eps
            a1, m, l0 = a0+delta+eps,delta-eps,d*delta
            b0 = -eps/2+l0-delta
            assert a<=a0 and s>beta>w and 1-s<delta
            assert beta+m-1 == 2*eps and w+m-1 == eps
            assert -eps/2+a1-delta-a0 == eps/2
            assert w+m-a1-b0 == eps/2
            assert a1-eps/2+m < s-2*eps and a1+delta < m+beta
            assert s-beta >= 2*eps and beta+delta-1 == 3*eps
            assert F(2,100)*eps+eps/20 < eps/4
            assert a>F(2,3) and (2*(d+2)+1)*delta < F(1,3)
            cases += 1
    return cases

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that assertions are enabled.")
    for pole, degree in product(range(22), range(23)):
        check_inverse(pole,degree)
    print("Integer inversion matrices: 506 products passed.")
    check_jets()
    print("Jet identities and transverse total-degree checks passed.")
    print("Exponent configurations checked:",check_exponents())

