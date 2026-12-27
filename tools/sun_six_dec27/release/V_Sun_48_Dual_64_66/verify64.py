"""Original recurrence, cubic Jacobi sum and reduced harmonic identity, Python 3.9+."""
from math import comb,isqrt
import sys

def original(p):
    q=p**3
    x=-pow(3,-1,q)%q
    a,b,u=0,1,1
    total,weighted=1,1
    for j in range(1,p):
        iv=pow(j,-1,q)
        a,b=b,((1+2*x)*b+(j-1)*a)*iv%q
        u=u*(x-j+1)*iv%q
        total=(total+b*u)%q
        weighted=(weighted+(4*j+1)*b*u)%q
    assert (6*weighted-p*(3*(1 if p%3==1 else -1)-1))%(p*p)==0
    return total

def split(p,n):
    a=(p-1)//3
    q=p*p
    C=comb(2*a,a)%q
    J=sum(pow(t*(1-t),2*a*p,q) for t in range(1,p))%q
    assert (J+C)%q==0
    assert (n-C*pow(2,a*p,q))%q==0
    X=next(x for x in range(-isqrt(p),isqrt(p)+1) if x%3==1 and 3*isqrt((p-x*x)//3)**2+x*x==p)
    assert (n-2*X+p*pow(2*X,-1,q))%q==0

def inert(p,n):
    m=(p-2)//3
    q=p*p
    H=[0]
    for j in range(1,m+1):H.append((H[-1]+pow(j,-1,p))%p)
    B=Q=Jm=J2=A=0
    u=1;w=pow(2,m+1,p)
    for j in range(m+1):
        r=m+1+j
        v=pow(r,-1,q)
        B=(B+(-1)**j*u*v)%q
        Q=(Q+u*v)%q
        Jm=(Jm+u*v*v)%p
        J2=(J2+(-1)**j*u*v*v*w)%p
        A=(A+(-1)**j*u*v*w*(H[m]-H[j]))%p
        w=w*2%p
        u=u*(m-j)*pow(j+1,-1,q)%q
    assert (Q-p*J2+B*(pow(2,p-1,q)-1))%q==0
    assert (9*pow(2,m+1,p**3)*n-2*q*(A+Jm))%(p**3)==0
    alpha=beta=0
    u=1;h=(p-1)//2;r=p//6
    for k in range(r+1):
        if k:alpha+=u*pow(2*k,-1,p)
        beta+=u*(1-3*(-1)**(k+r))*pow(2*k+1,-1,p)
        u=u*(h-k)*pow(k+1,-1,p)%p
    assert (A+Jm-B*(alpha+beta-(pow(2,p-1,q)-1)//p))%p==0
    assert (A+Jm)%p==0 and n==0

if __name__=='__main__':
    if not __debug__:raise ValueError('Enable assertions')
    cutoff=int(sys.argv[1]) if len(sys.argv)>1 else 3000
    c=[0,0]
    for p in range(5,cutoff+1,2):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):continue
        (split if p%3==1 else inert)(p,original(p))
        c[p%3-1]+=1
    print("Primes through",cutoff,"split",c[0],"inert",c[1],"all checks passed")
