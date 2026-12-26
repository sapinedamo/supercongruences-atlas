"""Selected clauses of Z.-W. Sun (2019), numbers 85–100.

Each record checks a specified branch only. This is a finite regression test.
For the distinct nonzero split-branch mismatch in 99(i) see verify_sun2019.py.
"""
from math import comb, isqrt
from functools import lru_cache
from collections import Counter


def symbol(a,p):
    s = pow(a,(p-1)//2,p)
    return -1 if s==p-1 else s


@lru_cache(None)
def kernel(code,k):
    if code == 'D':
        return sum(comb(k,j)*comb(k+j,j) for j in range(k+1))**3
    if code == 'A':
        return sum(comb(k,j)**2*comb(k+j,j)**2 for j in range(k+1))
    if code == 'H':
        return comb(2*k,k)**2*comb(3*k,k)
    if code == 'B':
        return comb(2*k,k)*comb(3*k,k)
    return comb(2*k,k)**3


def sums(p,a,b,stride,base,code='cube',exp=2):
    q = p**exp
    u,uu,v,vv = 0,1,2,a
    x = y = 0
    for k in range(p):
        g = kernel(code,k)*pow(base,-k,q)
        x,y = (x+g*u)%q,(y+g*v)%q
        for _ in range(stride):
            u,uu,v,vv = uu,(a*uu-b*u)%q,vv,(a*vv-b*v)%q
    return x,y


def check(limit=97):
    counts=Counter()
    for p in range(3,limit+1,2):
        if any(p%j==0 for j in range(2,isqrt(p)+1)):
            continue
        if p>5 and p%15 in (1,4):
            x=next(x for x in range(-isqrt(p),isqrt(p)+1) if x%3==1
                   and (p-x*x)%15==0 and isqrt((p-x*x)//15)**2==(p-x*x)//15)
            actual=sums(p,1,-1,1,27,'B')[1]
            assert actual==(4*x-p*pow(x,-1,p*p))%(p*p), (85,p,actual)
            counts[85]+=1
        # Both zero sums in the inert cases. The tuple is (number,
        # discriminant used for splitting, Lucas parameters, stride, base).
        for n,d,a,b,j,m in [(86,-5,1,-1,6,64),(87,-10,1,-1,12,-64),
                            (89,-2,2,-1,3,-8),(90,-6,2,-1,4,-64),
                            (91,-22,2,-1,12,-64),(92,-13,3,-1,6,64),
                            (93,-58,5,-1,12,-64),(94,-37,12,-1,6,64),
                            (95,-2,10,1,4,-64),(97,-7,16,1,3,-1)]:
            if symbol(d,p)==-1 and (n!=97 or p>3):
                result=sums(p,a,b,j,m)
                assert result==(0,0),(n,p,result)
                counts[n]+=2
        if p%20 in (1,9,3,7,11,19):
            assert sums(p,1,-1,24,64,exp=3 if p%20 in (1,9) else 2)[0]==0, (88,p)
            counts[88]+=1
        assert sums(p,5,8,4,-4096,exp=3 if symbol(p,7)==1 else 2)[0]==0, (96,p)
        counts[96]+=1
        if p>7 and p%4==3:
            assert sums(p,24,-3,1,-72,'H')==(0,0), (98,p)
            counts[98]+=2
        if p>3 and symbol(-15,p)==-1:
            assert sums(p,7,1,1,1,'A')==(0,0), (99,p)
            counts[99]+=2
        if p>3 and symbol(-6,p)==-1:
            assert sums(p,6,1,1,1,'D')==(0,0), (100,p)
            counts[100]+=2
    return counts


if __name__ == '__main__':
    results=check()
    assert len(results)==16
    for n in sorted(results):
        print(f'SUN19-{n:03d}: {results[n]} selected residues')
    print('Total residues:',sum(results.values()))
