"""Check the principal Cartier identities in the proof of (4.11).
Use python3 check61.py. Only the standard library is required.
"""
from math import comb, isqrt


def power(base, n, mod):
    out={(0,0):1}
    for _ in range(n):
        tmp={}
        for (i,j),v in out.items():
            for (u,w),t in base.items():
                key=(i+u,j+w)
                tmp[key]=(tmp.get(key,0)+v*t)%mod
        out=tmp
    return out


def check(p):
    chi=1 if p%3==1 else -1
    m=p*p
    q=(pow(2,p-1,m)-1)//p
    f={(0,0):-6,(1,0):-2,(0,1):-2,(-1,-1):-2,
       (1,1):4,(0,-1):4,(-1,0):4}
    R={k:int(k==(0,0))-v for k,v in f.items()}
    f1=power(f,p-1,m)
    E=power(R,p,m)
    for (i,j),v in R.items():
        E[p*i,p*j]-=v
    assert all(v%p==0 for v in E.values())
    E={k:v//p for k,v in E.items()}
    assert (f1[0,0]-chi)%p==0
    for i in (0,1):
        L=sum(pow(2,j,p)*pow(j,-1,p)*f1.get((i*p-j,0),0) for j in range(1,p))
        assert (L+2*i*chi*q)%p==0
    for i in (-1,0,1):
        for j in (-1,0,1):
            assert sum(v*f1.get((i*p-u,j*p-w),0) for (u,w),v in E.items())%p==0
    # d(u) = -u/(2*(1-u)*sqrt(1-8u+4u^2)). Expand coefficients exactly
    # via (1-8u+4u^2) y'=(4-4u)y for y=(1-8u+4u^2)^(-1/2).
    prev,curr,total=0,1,0
    for n in range(1,m+1):
        total=(total+curr)%m
        if n==p:
            d=total
            assert (d-chi)%p==0
        val=(8*n-4)*curr-4*(n-1)*prev
        assert val%n==0
        prev,curr=curr,val//n
    assert (total-chi*d)%m==0


def franel(n,m):
    return (-1)**n * sum(comb(n,j)**3*pow(-8,j,m) for j in range(n+1))%m


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Do not use -O")
    total=0
    for p in range(3,102,2):
        if any(p%k==0 for k in range(2,isqrt(p)+1)):
            continue
        if p>3:
            check(p)
        chi=(0,1,-1)[p%3]
        S=[0]
        for i in range(3*p):
            S.append((S[-1]+franel(i,p*p))%(p*p))
        for n in range(1,4):
            assert (S[n*p]-chi*S[n])%(p*p)==0
        total+=1
    print(f"3 <= p <= 101, {total} odd primes, {3*total} direct checks, {total-1} Cartier and slice checks")

