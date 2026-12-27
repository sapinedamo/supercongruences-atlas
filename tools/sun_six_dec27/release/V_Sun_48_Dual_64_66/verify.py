"""Recheck the displayed statements by integer and rational arithmetic."""
from fractions import Fraction as Q
from math import comb, isqrt
from itertools import accumulate
from functools import cache

@cache
def choose(x, n):
    return choose(x, n-1) * (x-n+1) / n if n else Q(1)

@cache
def d(k, x):
    return sum(comb(k,j)*choose(x,j)*2**j for j in range(k+1))

def residue(x, m):
    return x.numerator*pow(x.denominator,-1,m)%m

def B(k):
    return comb(2*k,k)

X = Q(-1,3)
for x in [X, Q(5,7),Q(-7,5),Q(3)]:
    s = 0
    for n in range(1,121 if x==X else 61):
        k = n-1
        s += (4*k-3*x)*choose(x,k)*d(k,x)
        if n <= 60:
            assert s/n == (-1)**k*choose(x,n)*(d(n,-x)+(2*n-x)/x*(d(n,-x)-d(k,-x)))
        if x == X and n>=2:
            assert (s*3**(3*n-4)/n).denominator == 1
print("Endpoint identity: 240 checks. Integrality: 119 checks.")

def prime_tests(p):
    h=(p-1)//2
    m=p*p
    chi=1 if p%3==1 else -1
    a=[choose(X,k)*d(k,X) for k in range(p)]
    assert residue(sum((4*k+1)*v for k,v in enumerate(a))-Q(p*(3*chi-1),6),m)==0
    if chi==-1:
        assert residue(sum(a),m)==0
    c=[Q(B(j),4**j) for j in range(p)]
    full=list(accumulate(t*t for t in c))
    U=[v*full[p-1-j] for j,v in enumerate(c)]
    poly=[(-1)**(h+i)*comb(h,i) for i in range(h+1)]
    for j in range(p):
        rhs=sum(z*(1 if j==i else Q(p,2*(j-i))) for i,z in enumerate(poly) if 0<=j-i<=h)
        assert residue(U[j]-rhs,m)==0
    assert residue(sum(t/4**j for j,t in enumerate(U))-chi*(1-Q(3**(p-1)-1,4)),m)==0
    b=p//4
    T=Q(-1,4)
    for z in [Q(1),Q(-1,2),Q(1,8)]:
        lhs=sum(c[i]*z**i*d(i,T)**2 for i in range(p))
        rhs=sum(comb(h,i)*(-z)**i*sum((-1)**(b-j)*comb(2*h-i,b-j)*comb(i,j)
                                     for j in range(b+1))**2 for i in range(h+1))
        assert residue(lhs-rhs,p)==0
        if (z!=Q(1,8) and p%4==3) or (z==Q(1,8) and p%8 in (5,7)):
            assert residue(lhs,p)==0
    if p%4==3:
        assert residue(sum(choose(T,k)*d(k,T) for k in range(p)),p)==0
primes=[p for p in range(5,102) if all(p%k for k in range(2,isqrt(p)+1))]
for p in primes:
    prime_tests(p)
print(len(primes), 'prime checks for the transforms and the polynomial. All checks passed.')
