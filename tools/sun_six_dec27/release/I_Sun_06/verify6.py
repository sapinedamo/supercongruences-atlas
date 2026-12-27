"""Exact direct tests of Sun's three congruences in Conjecture 6."""
from fractions import Fraction as Q
from math import comb, isqrt
B=[Q(1)]
for n in range(1,101):
    B.append(-sum(comb(n+1,k)*B[k] for k in range(n))/(n+1))

def check(s,p):
    assert s.numerator%p**3==0 and s.denominator%p!=0, (p,s)

for p in range(3,101,2):
    if any(p%k==0 for k in range(2,isqrt(p)+1)):
        continue
    h=(p-1)//2
    K=sum(Q(1,i) for i in range(1,h+1))
    H=sum(Q(1,i) for i in range(1,p))
    def S(m,r):
        return sum(Q(comb(2*k,k),k**r*m**k) for k in range(1,p))
    check(S(2,1)+K/2-Q(7,16)*p*p*B[p-3],p)
    if p>3:
        check(S(3,1)+2*sum(Q(1,i) for i in range(1,p) if (p-i)%3),p)
    if p>5:
        check(S(4,2)+K*K/2+7*H/(4*p),p)
print("Sun 6 passed for all applicable primes below 101.")
