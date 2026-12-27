"""Residues of the affine law at Sun's exceptional split prime."""
from math import isqrt
p=205129
assert all(p%d for d in range(2,isqrt(p)+1)) and p%3==1
assert sum(pow(i,-2,p) for i in range(1,p//3+1))%p==0
def strip(a):
    e=0
    while a%p==0:
        e+=1
        a//=p
    return e,a
def run():
    q=p**4
    A=1; e=0; S=0; vals={}
    for k in range(2*p):
        h,v=strip(2*k+1)
        assert h<=e
        S=(S+(2*k)*A*pow(v,-1,q)*p**(e-h))%q
        if k+1 in (p,2*p):
            n=(k+1)//p
            diff=(S-(pow(6,-1,q) if n==2 else 0))%q
            an=pow(4,-1,q) if n==1 else 420*pow(48**2,-1,q)%q
            R=diff*pow(n*n*an,-1,q)%q
            assert R%p**3==0
            vals[n]=R//p**3
            print("n, S(pn), D(n), Q(n)/p^3 mod p:",n,S,diff,vals[n])
        d,w=strip((4*k+1)*(4*k+3)); f,u=strip(12*(k+1)**2)
        e+=d-f
        assert e>=0
        A=A*w*pow(u,-1,q)%q
    slope=(vals[2]-vals[1])%p
    print("value at 1, slope:",vals[1],slope)
    if slope:print("root",(1-vals[1]*pow(slope,-1,p))%p)
if __name__=='__main__':run()
def factorial_check():
    # Independent direct factorial products, unit part modulo the fourth power.
    q=p**4
    F=[1]
    for j in range(1,8*p):
        F.append(F[-1]*(j//p if j%p==0 else j)%q)
    num,den=0,1
    scale=1
    for k in range(1,2*p):
        scale=scale*48%q
        v=4*k//p-2*k//p-2*(k//p)-int((2*k+1)%p==0)
        assert v>=0
        a=2*k*F[4*k]*p**v%q
        b=F[2*k]*F[k]**2*scale*((2*k+1)//p if (2*k+1)%p==0 else 2*k+1)%q
        num,den=(num*b+den*a)%q,den*b%q
        if k in (p-1,2*p-1):
            assert num*pow(den,-1,q)%q==[126588096434030530874,1336423949076379165989][k//p]
    assert (58664+159539*(73271-1))%p==0
    print("Factorial check passed")
if __name__=='__main__':factorial_check()
