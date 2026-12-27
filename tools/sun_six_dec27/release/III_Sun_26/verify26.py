"""Finite direct checks for both parts of Sun 26, using exact integers.
No prime-length formula, power-series division or p-adic inverse is used.
"""
from math import comb,isqrt
from fractions import Fraction as Q
from functools import lru_cache

@lru_cache(None)
def g(k):
    return comb(2*k,k)**2*comb(3*k,k)

def valuation(a,p):
    assert a
    v=0
    while a%p==0:
        a//=p
        v+=1
    return v

@lru_cache(None)
def prefix(length):
    # A_N = 8^N S(N), hence A_{k+1}=8(A_k+(10k+3)g(k)).
    s=0
    # Use g(k) from its exact recurrence, independently of the normalization.
    a=1
    for k in range(length):
        s=8*(s+(10*k+3)*a)
        a,rem=divmod(a*6*(2*k+1)*(3*k+1)*(3*k+2),(k+1)**3)
        assert rem==0
        if k<12: assert a==g(k+1)
    return Q(s,8**length)

if not __debug__: raise RuntimeError('Run with assertions enabled')
count=0
weighted=0
nonunit=0
for p in range(3,101,2):
    if any(p%i==0 for i in range(2,isqrt(p)+1)):continue
    count+=1
    y2=[p-2*y*y for y in range(isqrt(p//2)+1) if isqrt(p-2*y*y)**2==p-2*y*y]
    assert bool(y2)==(pow(-2,(p-1)//2,p)==1)
    expected=4*y2[0]-2*p if y2 else 0
    plain=sum(Q(g(k),8**k) for k in range(p))
    assert (plain-expected).numerator%(p*p)==0
    if p in (3,5,7,13,47):
        print('unweighted',p,expected%(p*p))
    H=sum(Q(1,j) for j in range(1,p))
    indices={1,2,3,4,5,p-1,p,p+1}
    if p<=11: indices.update((p*p,2*p,2*p-1,p*p-1))
    for n in sorted(indices):
        denom=(p*n)**4*Q(g(n),8**n)
        # v_p(D/denom+49 H/(4 p^2))>=1, including p=3.
        residual=prefix(p*n)-p*prefix(n)+denom*49*H/(4*p*p)
        assert residual.denominator%p!=0
        assert residual.numerator%(p**(1+valuation(denom.numerator,p)))==0,(p,n)
        weighted+=1
        nonunit+=int(n%p==0)
print('Unweighted primes',count,'weighted pairs',weighted,'multipliers divisible by p',nonunit)
