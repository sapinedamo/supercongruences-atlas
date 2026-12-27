"""Direct finite proof for 5<p<=47 and tests through 251 with rational sums."""
from fractions import Fraction as F
from math import comb, isqrt
def leg(a,p):return (pow(a,p//2,p)+1)%p-1
def res(t,M):return t.numerator*pow(t.denominator,-1,M)%M
def check(t,M): assert res(t,M)==0,(p,t,M)
for p in range(7,252,2):
    if any(p%j==0 for j in range(2,isqrt(p)+1)):continue
    e=leg(p,3)
    H=leg(-15,p)
    M=p**(3 if H==1 else 2)
    vals=[]
    for b in (-27,3375):
        g=[F(comb(2*k,k)**2*comb(3*k,k),b**k) for k in range(p)]
        vals.append((sum(g),sum(k*v for k,v in enumerate(g)),sum(k*k*v for k,v in enumerate(g)),
                     sum(v/(k+1) for k,v in enumerate(g)),sum(v/(k+1)**2 for k,v in enumerate(g)),
                     sum(v/(2*k-1) for k,v in enumerate(g))))
    (s,k,t,c,d,v),(S,K,T,C,D,V)=vals
    check(15*k+4*s-4*e*p,M)
    check(33*K+4*S-4*e*p,M)
    if H==1:
        m=1 if e==1 else 3
        Y=next(F(y*y,m)for y in range(1,isqrt(p*m//15)+1) if (p-15//m*y*y)%m==0 and isqrt((p-15//m*y*y)//m)**2*m+15//m*y*y==p)
        corr=[c-e*(-84*Y+2*p)+p*p,d+96*e*Y+(1-e)*p,v-e*(148*Y/3-F(26*p,9)+p*p/(36*Y)),C-e*(60*Y+2*p)+p*p,D-e*(-1320*Y+37*p)+p,V-e*(3508*Y/75-F(1954*p,1125)-287*p*p/(22500*Y))]
    else:
        n=p//3
        check(c-F({7:16,11:4,13:256,29:64}[p%30]*comb(n,p//15)**2,40*5**n),p)
        if p!=11:check(T-100*t/121-F(536*e*p,3993),M)
        corr=[s,d-13*c/2-(3*e-1)*p,v+16*c/9+F(8*e*p,3),C+20*c+12*e*p,D+130*c+(1+111*e)*p,V+64*c/225+F(152*e*p,375)]
    for i,r in enumerate(corr):check(r,p*p if i%3==1 else M)
    if p<=47: print(p,'&','&'.join(str(res(x,p*p if i%3==1 else M)) for i,x in enumerate([c,d,v,C,D,V])),r'\\')
print('Cubic pair checked for primes 7 through 251')
