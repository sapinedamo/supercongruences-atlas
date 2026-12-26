"""Independent direct finite checks. Python 3.9+. Run without -O."""
from math import comb as C, factorial as fac, isqrt
from fractions import Fraction as F
from collections import Counter

counts=Counter()
def eq(name,x,y,m):
    t=F(x-y)
    assert not t.numerator%m and t.denominator%m, (name,p,x,y,m)
    counts[name]+=1

def chi(a):
    return 1 if pow(a,(p-1)//2,p)==1 else -1

def form(d):
    for a in ((1,2) if d==6 else (1,3)):
        for x in range(1,isqrt(p//a)+1):
            y=isqrt((p-a*x*x)//(d//a))
            if p==a*x*x+(d//a)*y*y:
                return a,x,y
    raise ValueError(p)

def dual():
    for d in (2,3,4,6):
        if (d==6 and p<7) or (d in [3,4] and p<5): continue
        m=p**4
        def coef(k):
            if d==2:return C(2*k,k)**2
            if d==3:return C(2*k,k)*C(3*k,k)
            if d==4:return C(2*k,k)*C(4*k,2*k)
            return C(3*k,k)*C(6*k,3*k)
        b={2:-16,3:-27,4:-64,6:-432}[d]
        A=[coef(k)//(k+1)*pow(b,-k,m)%m for k in range(p)]
        assert all(coef(k)%(k+1)==0 for k in range(p))
        Q=[sum(C(n,k)*A[k] for k in range(n+1))**2%m for n in range(p)]
        e={2:chi(-1),3:chi(-3),4:chi(-2),6:chi(-1)}[d]
        z={2:e,3:p,4:p*chi(2),6:p*chi(3)}[d]
        c=F(d-1,d*d)
        u=1-c
        eq('6.13 first',sum(Q),z/c+p*p*u*(u-e)/c**2,p**3)
        eq('6.13 second',sum((n+1)*v for n,v in enumerate(Q)),p*p*e*u/(2*c)+p**3*u*(u-e)/c**2,m)
    if p==3:return
    for a,b in [(2,3),(1,6),(1,4),(1,3)]:
        m=p*p
        B=[1]
        for k in range(1,p):B.append(B[-1]*(-a-b*(k-1))*pow(b*k,-1,m)%m)
        D=[sum(C(n,j)*B[j]*2**j for j in range(n+1))%m for n in range(p)]
        L=sum(u*v for u,v in zip(B,D))
        if a==2:
            if p%3==1:eq('6.5 split',L,p,m)
            else:eq('6.5 inert',L,-F(C((p+1)//2,(p+1)//6),3),p)
        elif b==4:
            if p%4==3:
                eq('6.6 first',L,0,p)
                eq('6.6 second',sum(C(2*n,n)*pow(4,-n,p)*v*v for n,v in enumerate(D)),0,p)
        else:
            rhs=0
            if p%3==1:
                x=next(x for x in range(1,isqrt(p)+1) if x*x+3*isqrt((p-x*x)//3)**2==p)
                rhs=2*(x if x%3==1 else -x)
            eq('6.5 second' if b==6 else '6.4 mod p',L,rhs*(chi(-2) if b==6 else 1),p)
    U,V=[],[]
    for b in (2,-6):
        u=[C(2*k,k)*pow(b,-k,p)%p for k in range(p)]
        v=[(C(2*k,k)//(k+1))*pow(b,-k,p)%p for k in range(p)]
        for S,W in [(U,u),(V,v)]:
            S.append([sum(C(n,k)*W[k] for k in range(n+1))%p for n in range(p)])
    eq('6.7 mixed',sum(a*b for a,b in zip(*U)),chi(3),p)
    for v,r in zip(V,(-6*chi(3)+3,2*chi(3)-5)):
        eq('6.7 Catalan',sum(z*z for z in v),4*chi(-1)+r,p)

def moments():
    if p<5:return
    E=chi(-3)
    for b in [216] + ([-27,3375,(-960)**3] if p>5 else []):
        sextic=b==(-960)**3
        def coeff(k):
            if sextic:return fac(6*k)//fac(3*k)//fac(k)**3
            return C(2*k,k)**2*C(3*k,k)
        w=[F(coeff(k),b**k) for k in range(p)]
        S,K,T,U=[sum(k**r*v for k,v in enumerate(w)) for r in range(4)]
        A=sum(v/(k+1) for k,v in enumerate(w))
        B=sum(v/(k+1)**2 for k,v in enumerate(w))
        V=sum(v/(2*k-1) for k,v in enumerate(w))
        if sextic:
            if p==43:continue
            if chi(-43)==1:
                y=next(y for y in range(1,isqrt(4*p//43)+1) if isqrt(4*p-43*y*y)**2==4*p-43*y*y)
                eq('2.35 split',chi(-15)*V,F(140501,3600)*y*y-F(4384321,2304000)*p,p*p)
            else:eq('2.35 inert',S*V,-F(933889,198144000)*p*p,p**3)
        elif b==216:
            eq('216 CM',6*K+S,E*p,p**3)
            if chi(-6)==1:
                a,x,y=form(6)
                L=4*a*x*x
                eq('2.30 T',T,F(L,24)-F(p,12)+F(E*p,18)-F(5*p*p,36*L),p**3)
                eq('2.30 U',U,F(23*L,432)-F(23*p,216)+F(11*E*p,54)-F(43*p*p,216*L),p**3)
            else:
                eq('2.30 T inert',T,-A/9+F(E*p,12),p*p)
                eq('2.30 U inert',U,-A/6+F(53*E*p,216),p*p)
        else:
            idx=0 if b==-27 else 1
            eq('CM pair',(15 if not idx else 33)*K+4*S,4*E*p,p**3)
            if chi(-15)==1:
                a,x,y=form(15)
                Y=F(y*y,a)
                target=(E*(-84*Y+2*p)-p*p,E*(-96*Y)-(1-E)*p,
                        E*(148*Y/3-F(26*p,9)+p*p/(36*Y)),
                        E*(60*Y+2*p)-p*p,E*(-1320*Y+37*p)-p,
                        E*(3508*Y/75-F(1954*p,1125)-F(287*p*p,22500)/Y))
                for j,u in enumerate((A,B,V)):
                    eq('5.31 split',u,target[3*idx+j],p**(2 if j==1 else 3))
            elif not idx:
                A0,T0=A,T
                c={7:16,11:4,13:256,29:64}[p%30]
                eq('5.31 table',A,F(c*C(p//3,p//15)**2,40*5**(p//3)),p)
                eq('5.31 inert',B,13*A/2+(3*E-1)*p,p*p)
                eq('5.31 inert',V,-16*A/9-F(8*E*p,3),p*p)
            else:
                eq('5.31 inert',A,-20*A0-12*E*p,p*p)
                eq('5.31 inert',B,-130*A0-(1+111*E)*p,p*p)
                eq('5.31 inert',V,-64*A0/225-F(152*E*p,375),p*p)
                if p>23:eq('second derivative',T,F(100,121)*T0+F(536,3993)*E*p,p*p)

if __name__=='__main__':
    for p in range(3,132,2):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):continue
        dual()
        moments()
    print(dict(counts))

