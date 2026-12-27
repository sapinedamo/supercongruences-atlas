"""Exact checks of all four class-number-one rows of the reciprocal-weight paper.
Run with Python 3.10+ and assertions on. No data files are needed."""
from fractions import Fraction as F
from math import factorial, isqrt
def symbol(a,p):
    return (pow(a,p//2,p)+1)%p-1
def red(t,m):
    return t.numerator*pow(t.denominator,-1,m)%m
for q,b,A,B,h in [(43,-960**3,5418,263,-15),(67,-5280**3,261702,10177,-330),(163,-640320**3,545140134,13591409,-10005),(19,-96**3,342,25,-6)]:
    z=F(1728,b)
    a=F(B,A)
    c=F(5,36)
    D=-2*(1-z)*a*a+2*z*c
    U=D+2*(1-z)*a-1
    L=-q*(1-(1-z)/(c*z)*a*a)
    M=-q*U
    N=2*U+4*(1-z)*a*a-2*(1-z)*a
    R=(U-D)/q
    print(q, 'C',L,'V',M,N,R,'Product',D)
    count=[0,0]
    for p in range(7,252,2):
        if b%p==0 or q==p or any(p%k==0 for k in range(2,isqrt(p)+1)):continue
        m=p**3
        g=[F(factorial(6*k),factorial(3*k)*factorial(k)**3*b**k) for k in range(p)]
        S=sum(g)
        K=sum(k*t for k,t in enumerate(g))
        C=sum(v/(k+1) for k,v in enumerate(g))
        V=sum(v/(2*k-1) for k,v in enumerate(g))
        D2=sum(v/(k+1)**2 for k,v in enumerate(g))
        d=symbol(h,p)
        H=(1-z)*a
        assert red(d*V-2*c*z*d*(C+p*p)+2*H*(p-d*S)+d*S,m)==0
        assert red(d*D2+2*H*(p-d*S)/(c*z)+d*S/c-(2+1/c)*d*C+d*p,p*p)==0
        assert red(A*K+B*S-B*d*p,m)==0
        if symbol(p,q)==1:
            y=next(y for y in range(1,isqrt(4*p//q)+1) if isqrt(4*p-q*y*y)**2==4*p-q*y*y)
            Y=y*y
            assert red(d*C-L*Y-2*p+d*p*p,m)==0
            assert red(d*V-M*Y-N*p-R*p*p/Y,m)==0
            if q==19: assert red(d*D2-6772*Y+(536+d)*p,p*p)==0
            count[0]+=1
        else:
            assert red(S*V-D*p*p,m)==0
            if q==19:
                assert red(d*C+9216*d*V/5+270*p,p*p)==0
                assert red(d*D2-46*d*C/5-(540-d)*p,p*p)==0
            count[1]+=1
        if A%p==0:print('branch',q,p,red(S,m),red(V,m),red(V*S,m))
    print('split and inert tests',count)

p=5
g=[F(factorial(6*k),factorial(3*k)*factorial(k)**3*(-96)**(3*k)) for k in range(p)]
assert (red(sum(g),125),red(sum(v/(k+1) for k,v in enumerate(g)),125),red(sum(v/(k+1)**2 for k,v in enumerate(g)),25),red(sum(v/(2*k-1) for k,v in enumerate(g)),125))==(91,91,12,4)
print("Sextic affine relations verified, q=19 at p=5 checked separately.")
