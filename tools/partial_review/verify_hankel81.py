"""Finite-field criterion for Sun 81(ii), Python 3, no dependencies."""
from math import comb

def determinant_mod(A,p):
    M=p*p
    D=1
    for i in range(len(A)):
        j=next(j for j in range(i,len(A)) if A[j][i]%p)
        if i!=j:
            D=-D
            A[i],A[j]=A[j],A[i]
        D=D*A[i][i]%M
        v=pow(A[i][i],-1,M)
        for j in range(i+1,len(A)):
            c=v*A[j][i]%M
            A[j]=[(a-c*b)%M for a,b in zip(A[j],A[i])]
    return D%M

def verify(p):
    h=p//3
    M=p*p
    a=[comb(3*j,j)*comb(2*j,j)%M for j in range(2*h+1)]
    B=a[h]
    inv=pow(B,-1,p)
    g=[1]
    for i in range(1,h+1):
        g.append(-inv*sum(g[j]*a[h-i+j] for j in range(i))%p)
    lhs=-3*sum(i*g[i]*(a[h+i]//p)*inv for i in range(1,h+1))%p
    rhs=sum(pow(j,-1,p) for j in range(1,h+1))-(pow(B,p-1,M)-1)//p
    assert lhs==rhs%p
    C=comb(2*h,h)
    assert (pow(B,p,M)*(1+p*lhs)-C)%M==0
    if p<=73:
        w=[sum((-1)**j*pow(3,n-3*j,M)*comb(n,3*j)*a[j] for j in range(n//3+1))%M for n in range(2*p-1)]
        assert (determinant_mod([[w[i+j] for i in range(p)] for j in range(p)],p)-(-1)**(p//2)*C)%M==0

primes=[p for p in range(7,1001,6) if all(p%k for k in range(2,p))]
for p in primes:
    verify(p)
print("PASS",len(primes),"prime checks to 1000,",sum(p<=73 for p in primes),"direct determinants")
b=[comb(2*k,k)*sum(comb(k,j)**2*2**j for j in range(k+1)) if n%2==0 else 0 for n in range(25) for k in [n//2]]
assert b[4]==78 and b[9]==0
assert determinant_mod([[b[i+j] for i in range(5)] for j in range(5)],5)==23
assert b[24]*pow(b[4],-1,25)%25==13
print("PASS example at p=5")
