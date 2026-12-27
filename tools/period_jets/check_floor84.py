"""Exact p^3 diagnostic checks of the quadratic gamma/floor products.
No third-party modules required. Use Python 3.10+ with assertions on.
The inert V checks are finite tests of the remaining assertion only.
"""
from math import comb,isqrt
from fractions import Fraction as F

def mod(t,M):
    return t.numerator*pow(t.denominator,-1,M)%M

coeff = {1:-F(1183,1368),4:-F(1183,342),5:-F(1183,2432),6:-F(1183,342),
         7:-F(1183,1368),9:-F(1183,18392),11:-F(1183,1368),
         16:-F(1183,27702),17:-F(57967,12312),
         2:F(49,228),3:F(1,228),8:F(27,14896),10:F(3,19),12:F(121,57),
         13:F(4,57),14:F(121,228),15:F(27,76),18:F(49,57)}
def carry_coefficient(r):
    kappa=F(1)
    for a,b,s in [(8,1,-1),(10,4,-1),(5,2,1)]:
        e=a*r//19-b*r//19-(a-b)*r//19
        kappa*=(1-F((a-b)*r%19,19))**(e*s)
    s = -F(1183,1368) if pow(r,9,19)==1 else F(19,12)
    assert s/kappa**2==coeff[r]
for r in range(1,19):
    carry_coefficient(r)
print("All eighteen rational carry coefficients verified.")

for q in [7,11,19,43,67,163]:
    squares=sorted({i*i%q for i in range(1,q)})
    m=(q-3)//4
    assert sum(squares)==q*m
    ns=ni=0
    for p in range(5,500,2):
        if p==q or any(p%j==0 for j in range(2,isqrt(p)+1)):
            continue
        M=p**3
        W=-1
        for j in range(1,p): W=W*j%M
        n=lambda i:i*p//q
        def bulk(a):
            d=1
            x=(a*p*pow(q,-1,M))%M
            for j in range(1,n(a)+1): d=d*(j-x)%M
            return d
        U=pow(W,2*m,M)
        for a in squares: U=U*pow(bulk(a),-2,M)%M
        if p%q in squares:
            x=next(isqrt(4*p-q*y*y) for y in range(1,isqrt(4*p//q)+1)
                   if isqrt(4*p-q*y*y)**2==4*p-q*y*y)
            assert (U-x*x+2*p+p*p*pow(x*x,-1,M))%M==0
            ns+=1
        else:
            ni+=1
        if q!=19: continue
        short=1
        for a in (8,10,2,3,1,7,4,6,5):
            short=short*pow(bulk(a),2 if a in (8,10,2,3) else -2,M)%M
        assert U==short
        R=F(comb(n(8),n(1))*comb(n(10),n(4)),comb(n(5),n(2)))**2
        u=1
        b=pow(-96**3,-1,p)
        v=-1
        for i in range(1,p):
            u=u*b%p
            g=comb(2*i,i)*comb(3*i,i)*comb(6*i,3*i)
            v=(v+u*mod(F(g,2*i-1),p))%p
        psi=(pow(-6,p//2,p)+1)%p-1
        assert (psi*v-mod(R*coeff[p%q],p))%p==0
        if p%q not in squares:
            assert (psi*v*12-19*U)%p==0
    print("q",q,"split checks mod p^3",ns,"inert normalizations tested for q=19" if q==19 else "inert primes counted",ni)
