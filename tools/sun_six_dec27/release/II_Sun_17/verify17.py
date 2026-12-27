"""Exact rational checks of the deformation, moments, dilation and Bernoulli term."""
from fractions import Fraction as F
from math import comb, factorial, isqrt, prod

def val(n,p):
    assert n
    r=0
    while n%p==0:n//=p;r+=1
    return r
def equal(a,b,r,p):
    t=F(a-b)
    assert not t or val(t.numerator,p)-val(t.denominator,p)>=r,(a,b,r,p)
def B(l,j):
    if 2*j>l:return 0
    return F((-1)**j*factorial(2*l-j),factorial(l-2*j)*factorial(j)*factorial(l)*3**(l+j))
def g(l,j):return F(2*l+1-j,l+1+j)
def W(l):return F(3**l,comb(2*l,l))
def V(z,t,p):
    lam=F(4,3)
    return lam**(p-1)*prod(j+u+p*(z-F(t,4)) for u in (F(1,4),F(3,4)) for j in range(p) if (u+j).numerator%p)/prod((j+p*z)*(j+p*(z-t)) for j in range(1,p))
def Funit(x,p):
    return prod(F(j+p*z,j) for j in range(1,p) for z in range(x))
def checks():
    primes=[q for q in range(5,102,2) if all(q%d for d in range(2,isqrt(q)+1))]
    boundaries=0; blocks=0; vals=0; dilations=0
    for l in range(61):
        m=l//2
        U=prod(F(3*i+2,3*i+3) for i in range(l))
        Vv=prod(F(3*i+1,3*i+3) for i in range(l))
        assert sum(B(l,i) for i in range(m+1))==U
        assert sum(i*B(l,i) for i in range(m+1))==-(l+1)*U+(3*l+1)*Vv
        for j in range(m+1):
            left=sum(B(l,i)*g(l,i) for i in range(j,m+1))
            right=B(2*j,j)+sum(F(3*j,3*j+k)*B(2*j+k,j) for k in range(1,l-2*j+1))
            assert left==right
            boundaries+=1
        for p in primes:
            for a,moment in [(1,Vv),(2,U)]:
                k=p;w=0
                while k<3*l+2:
                    w+=int(l%k>(-a*pow(3,-1,k))%k)
                    k*=p
                assert val(moment.numerator,p)-val(moment.denominator,p)==w
                vals+=1
            if p>23 or l>12:continue
            lp=p*l+(p-1)//2;t=2*l+1
            H=prod(p*l+i for i in range(1,(p+1)//2))
            assert W(lp)/W(l)==F(3**(lp-l)*H**2,factorial(p-1))*Funit(l,p)**2/Funit(2*l+1,p)
            for i in range(m+1):
                assert B(lp,p*i)*W(lp)/(B(l,i)*W(l))==prod(V(z,t,p) for z in range(i))
                blocks+=1
            if l%2==0:
                x=l//2
                assert B(l,x)/B(2*p*x,p*x)==F(3**(3*(p-1)*x))*Funit(2*x,p)*Funit(x,p)/Funit(3*x,p)
    BB=[F(1)]
    for i in range(1,max(primes)-1):BB.append(-sum(comb(i+1,k)*BB[k] for k in range(i))/(i+1))
    for p in primes:
        h=(p-1)//2;chi=1 if p%3==1 else -1
        e=sum(comb(p-2,j)*BB[j]*F(1,3)**(p-2-j) for j in range(p-1))
        q=F(3**(p-1)-1,p)
        short=sum(F(comb(2*k,k),k*3**k) for k in range(1,h+1))
        tail=sum(F(comb(2*k,k),k*3**k) for k in range(h+1,p))
        equal(tail,F(5*chi*p,9)*e,2,p)
        equal(short+tail,q-p*q*q/2,2,p)
        N=sorted(set(range(1,7))|({p,2*p} if p<=23 else set())|({p*p} if p<=11 else set()))
        A=[F(1)];S=[F(0)]
        for k in range(p*max(N)):
            A.append(A[-1]*F((4*k+1)*(4*k+3),12*(k+1)**2))
            S.append(S[-1]+A[k]*F(2*k,2*k+1))
        equal(S[p],F(5*p*p,12)*e,3,p)
        equal(4*S[p],-3*chi*p*(short-q+p*q*q/2),3,p)
        equal(p**2*sum(1/(k*(2*k-1)*A[k]) for k in range(1,p)),4*(chi+p),2,p)
        Z=lambda n:(S[p*n]-chi*S[n])/((p*n)**2*A[n])
        slope=Z(2)-Z(1)
        equal(slope,0,1,p)
        for n in N:
            equal(Z(n),4*S[p]/p**2+(n-1)*slope,2,p)
            dilations+=1
    print("PASS. Moments",61,"tails",boundaries,"blocks",blocks,"valuations",vals)
    print("Prime evaluations",len(primes),"dilation pairs",dilations)
if __name__=="__main__":
    if not __debug__: raise RuntimeError("Run with assertions enabled.")
    checks()
