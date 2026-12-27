"""Independent exact-arithmetic checks for Theorem B. Python 3.9+, standard library."""
from fractions import Fraction as F
from math import comb, prod, factorial
from itertools import permutations

def B(n): return comb(2*n,n)
def rf(x,k): return prod(x+j for j in range(k))
def t(n,z): return (-1)**n*B(n)*(F(rf(z,n),factorial(n)))**4
def A(n,z): return sum((10*k*k+12*k*z+4*z*z)*t(k,z) for k in range(n))
def D(p,n,z): return (A(p*n,p*z)-p*p*A(n,z))/p**5
def R(p,n,z): return prod(1+F(p*z,j) for j in range(1,p*n) if j%p)
def H(p,n,z):
    w=R(p,n,n)*R(p,n,z)**4
    return 2*(n+2*z)*F(w-1,p**3)+2*w*sum((p*(n+2*z)+2*i)*(
        (n+z)*rf(p*(n+z)+1,i-1)/rf(1+p*z,i))**4 for i in range(1,p))
def shifts(p,n,z):
    assert t(p*n,p*z)==t(n,z)*R(p,n,n)*R(p,n,z)**4
    E=prod(1+F(z,i) for i in range(1,n))
    assert D(p,n,z)-D(p,n,z+1)==n*(-1)**n*B(n)*E**4*H(p,n,z)
    q=F(D(p,n,z),n**5*t(n,z))
    assert q.denominator%p
def valuation(x,p):
    assert x
    v=0
    while x%p==0:x//=p; v+=1
    return v
def dilation(p,n):
    W=valuation(n*B(n),p)
    m=p**(5+5*W)
    r=pow(-256,-1,m)
    b=1
    s=0
    for k in range(p*n):
        if k==n:short=s
        s=(s+(10*k*k+6*k+1)*pow(b,5,m)*pow(r,k,m))%m
        b=b*(4*k+2)//(k+1)
    assert (s-p*p*short)%m==0
    return W
def mul(a,b):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(4)]
def add(a,b): return [x+y for x,y in zip(a,b)]
def scale(a,r): return [x*r for x in a]
one=[F(1),F(0),F(0),F(0)]
y=[F(1),F(-1),F(0),F(0)]
def power(a,n):
    v=one
    for i in range(n):v=mul(v,a)
    return v
def res(a,p):
    assert a.denominator%p
    return a.numerator*pow(a.denominator,-1,p)%p
def moments(p,N,a):
    # Direct Taylor expansion of the original binomials, without using Lucas.
    l=a*p**N
    c=one
    v=[[F(0)]*4 for i in range(5)]
    for k in range(l+1):
        t0=scale(power(c,4),(-1)**k*B(k))
        for j in range(5):v[j]=add(v[j],scale(t0,F(k,l)**j))
        c=scale(mul(c,[l-k,-l,0,0]),F(1,k+1))
    w=[[F(0)]*4 for i in range(5)]
    c=d=one
    for b in range(a+1):
        t0=scale(power(c,4),(-1)**b*B(b))
        for j in range(5):w[j]=add(w[j],scale(t0,F(b,a)**j))
        if p==5 and b<a:
            w[4]=add(w[4],scale(power(mul(y,d),4),-(-1)**b*B(b)))
        c=scale(mul(c,[a-b,-a,0,0]),F(1,b+1))
        d=scale(mul(d,[a-b-1,-a,0,0]),F(1,b+1))
    assert [res(t,p) for r in v for t in r]==[res(t,p) for r in w for t in r]
def det(A):
    n=len(A)
    return sum((-1)**sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
               *prod(A[i][perm[i]] for i in range(n)) for perm in permutations(range(n)))
def exceptional():
    for j in range(12):
        for x in range(15):
            assert x*rf(x+F(1,2),j)+2*(2*x+1)*rf(x+F(3,2),j)==(
                5*rf(x+F(1,2),j+1)-(j+F(1,2))*rf(x+F(1,2),j))
    for N in range(8):
        b=5**N
        t=0
        L=0
        for d in range(1,4*b+1):
            t+=1-valuation(8*b-2*d+1,5)
            while 5**(L+1)<=16*d:L+=1
            assert 4*t>=3*d-4*L
if __name__=='__main__':
    if not __debug__:raise RuntimeError
    A5=[[-1,-2,-2,-2,-2],[8,6,4,2,0],[-12,-6,-2,0,0],[8,2,0,0,0],[-25,-10,-2,2,4]]
    assert det(A5)==16 and det([r[:4] for r in A5[:4]])%5
    print("Taylor matrix determinant 16, leading four columns independent at five")
    for p in [5,7,11,13]:
        for n in range(1,5):
            for z in (F(1,2),F(-1,3),F(1,4),F(2)):
                shifts(p,n,z)
        for a in (1,2):moments(p,2,a)
        print("prime",p,"16 shift and quotient tests, 2 Taylor tests")
    exceptional()
    print("polynomial basis and 5-adic bounds through N=7 checked")
    for p,n in [(5,124),(5,624),(5,625),(7,342),(11,120),(13,168)]:
        print("dilation",p,n,"W =",dilation(p,n))
