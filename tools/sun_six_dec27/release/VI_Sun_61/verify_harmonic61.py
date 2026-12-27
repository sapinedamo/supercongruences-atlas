"""Checks of the Catalan harmonic identity. Python 3.10+ and SymPy."""
from math import comb
from sympy import primerange, bernoulli
G = [sum(comb(k,j)**2*(6*j+1)*(comb(2*j,j)//(j+1)) for j in range(k+1))
     for k in range(200)]
A = [sum((comb(k,j)*comb(k+j,j))**2 for j in range(k+1)) for k in range(200)]
count = 0
for p in primerange(5,200):
    W = sum((2*m+1)*A[m] for m in range(p))
    assert W % p == 0
    W //= p
    E = sum((-1)**k*comb(p-1,k)*comb(p+k,k)*G[k] for k in range(p))
    assert 12*E == 5*(A[p]-A[p-1])-8*W
    L = sum(G[1:p])
    H = T = 0
    for k in range(1,p):
        H += pow(k,-2,p*p)
        T += G[k]*H
    num,den = map(int,bernoulli(p-3).as_numer_denom())
    B = (num*pow(den,-1,p))%p
    assert (L-p*p*T+3*p**3*B)%p**4==0 and T%p==0
    assert (3*L+4*p**3*B)%p**4==0
    assert (3*T-5*p*B)%p**2==0
    if p >= 7:
        H = D = T = S = 0
        for k in range(1,p):
            t = pow(k,-2,p**3)
            D += H*t
            H += t
            T += G[k]*H
            S += G[k]*D
        assert (2*L-2*p*p*T+2*p**4*S+9*p*p*H)%p**5==0
    count += 1
print(count, 'primes checked from 5 through 199. Exact transform and all residue checks passed.')
