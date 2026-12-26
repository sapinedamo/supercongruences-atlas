"""Exact checks of the parameter extension of Z.-W. Sun 6.13 (Python >=3.10)."""
from math import comb,isqrt
from fractions import Fraction as F

def eq(x,y,p,n):
    diff=F(x)-y
    assert diff.denominator%p and diff.numerator%p**n==0,(p,n,x,y)

def check(x,p):
    x=F(x)
    c=-x*(1+x)
    s=x.numerator*pow(x.denominator,-1,p)%p
    assert 0<s<p-1
    delta=(x-s)/p
    e=(-1)**s
    u=1+delta*(1+delta)
    Q=u*(u-e)/c**2
    a=b=F(1)
    values=[]
    for j in range(p+1):
        if j:
            a*= (x+1-j)/j
            b*= (-x-j)/j
        values.append((-1)**j*a*b)
    G=[sum(comb(n,j)*values[j] for j in range(n+1)) for n in range(p+1)]
    V=[sum(comb(n,j)*values[j]/(j+1) for j in range(n+1)) for n in range(p)]
    Z=A=B=F(0)
    for N in range(1,p+1):
        R,P=G[N-1:N+1]
        Z+=R*R
        A+=V[N-1]**2
        B+=N*V[N-1]**2
        H=N*N*(R-P)
        assert c*sum(G[:N])==H==c*N*V[N-1]
        assert c*c*A==c*Z-P*H
        assert c*c*B==c*N*N*P*R/2-N*P*H+(c+1)*H**2/(2*c)
    L=sum(F(1,j) for j in range(1,s+1))
    eq(R,e*(1-2*p*L),p,2)
    eq(P,u*(1+2*p*L),p,2)
    if p>3:
        eq(Z,e if s==p//2 else e*p*(1+2*delta)/(1+2*x),p,3)
    else:
        assert Z==1+(1-c)**2+(1-3*c/2+c*c/4)**2
        if x==-F(1,2):
            eq(A,23,3,3)
            eq(B,27,3,4)
    eq(A,Z/c+p*p*Q,p,3)
    eq(B,p*p*e*u/(2*c)+p**3*Q,p,4)
    return p

if __name__=='__main__':
    primes=[p for p in range(3,102,2) if all(p%d for d in range(3,isqrt(p)+1,2))]
    lengths=[check(-F(1,d),p) for p in primes for d in [2,3,4,6]
             if p>{2:2,3:3,4:3,6:5}[d]]
    print('Specializations:',len(lengths))
    grid=[check(s+p*t,p) for p in primes if p<=19 for s in range(1,p-1) for t in range(p)]
    print('Unit residue lifts:',len(grid),'exact length checks:',sum(grid+lengths))
