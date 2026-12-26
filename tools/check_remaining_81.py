"""Exact small cases for the residual entries. No extrapolation from these tests."""
from math import comb as C, isqrt
from fractions import Fraction as F
from collections import Counter
from sympy import bernoulli, euler

def b(n):return C(2*n,n)
def chi(x):return 2*(pow(x,(p-1)//2,p)==1)-1
def H(n):return sum((F(1,j) for j in range(1,n+1)),F(0))
def poly(n,x):return sum(b(k)**2*b(n-k)*x**(n-k) for k in range(n+1))
def binoms(n,x):
    t=[F(1)]
    for k in range(1,n):t.append(t[-1]*(x-k+1)/k)
    return t

def conv(n,d,r):
    u=binoms(n,F(-1,d))
    v=binoms(n,F(1-d,d))
    return [sum((u[j]*v[k-j])**r for j in range(k+1)) for k in range(n)]
counts=Counter()
def test(name,x,y,e):
    r=F(x-y)
    if r.numerator%p**e or r.denominator%p==0:
        raise ArithmeticError((name,p,e,r))
    counts[name]+=1

def form(d):
    if chi(-d)<0:return 0
    for a in ([1] if d==3 else [1,2]):
        for x in range(1,isqrt(p//a)+1):
            y=isqrt((p-a*x*x)//(d//a))
            if p==a*x*x+(d//a)*y*y:return 4*a*x*x-2*p
    raise ArithmeticError((p,d))

def dual():
    m=p**2
    def d(x,k):return sum(C(k,j)*2**j*x[j] for j in range(k+1))%m
    d3,d6=[list(map(lambda v:v.numerator*pow(v.denominator,-1,m)%m, binoms(p,F(-1,z)))) for z in (3,6)]
    X=[d(d3,k) for k in range(p)]
    Y=[d(d6,k) for k in range(p)]
    U=[sum(C(k,j)*b(j)*pow(2,-j,m) for j in range(k+1))%m for k in range(p)]
    def w(term,a=0,c=1):return sum((a*j+c)*term(j) for j in range(p))%m
    f=lambda j:b(j)*pow(4,-j,m)
    test('D2a',w(lambda k:f(k)*Y[k]**2),F(p*chi(-3)*(4*chi(-2)-1),3),2)
    test('D2b',w(lambda k:f(k)*X[k]**2),form(6),2)
    if p>5 and chi(-6)==1:test('D2c',w(lambda k:f(k)*X[k]**2,8,3),0,2)
    test('D3',w(lambda k:f(k)*(-1)**k*X[k]*Y[k]),chi(-1)*chi(-3)*form(6),2)
    if chi(-6)==1:test('D3w',w(lambda k:f(k)*(-1)**k*X[k]*Y[k],64,23),4*p*chi(-1),2)
    test('D8',w(lambda k:f(k)*U[k]**2),chi(-3)*form(6),2)
    if chi(-6)==1:test('D8w',w(lambda k:f(k)*U[k]**2,48,25),8*p*chi(-3),2)
    test('D9',w(lambda k:b(k)**2*pow(-2,-k,m)*U[k]),form(3),2)
    test('D9w',w(lambda k:b(k)**2*pow(-2,-k,m)*U[k],5,2),F(2*p*(1+2*chi(-1)),3),2)
    if p%4==3 or p%12==5:test('D9i',w(lambda k:b(k)**2*pow(64,-k,m)*U[k]),0,2 if p%4==3 else 1)
    if p%8 in (5,7):test('D9ii',w(lambda k:b(2*k)*b(k)*pow(256,-k,m)*U[k]),0,2)

def tests():
    h=(p-1)//2
    B3=F(bernoulli(p-3))
    test('6a',sum(F(b(k),k*2**k) for k in range(1,p)),-H(h)/2+7*p*p*B3/16,3)
    for d,i,j in [(4,64,23),(3,3,1),(6,48,19)]:
        if p==3 and d!=4:continue
        t=conv(p,d,3)
        corr={4:174*chi(-1)*F(euler(p-3)),3:F(2,3),6:F(335,3)}[d]
        if d!=4:corr*=chi(-3)*F(bernoulli(p-2,F(1,3)))
        test('37-'+str(d),sum((i*k*(k+1)+j)*t[k] for k in range(p)),j*p*p+p**4*corr,5)
    a=conv(p,4,2)
    x=det_fraction(a,h+1,p**2)
    test('34',chi(2)*x,form(4) if p%4==1 else -p,1 if p%4==1 else 2)
    f=lambda k:F((28*k*k+18*k+3)*b(k)**4*C(3*k,k),(-64)**k)
    test('30 full',sum(f(k) for k in range(p)),3*p*p-F(7,2)*p**5*B3,6)
    test('30 half',sum(f(k) for k in range(h+1)),3*p*p+6*chi(-1)*p**4*F(euler(p-3)),5)
    if p!=5:
        for a,b0,c,d,m,r,sgn in [(21,22,8,1,256,p,1),(168,76,14,1,2**20,h+1,chi(-1))]:
            test('32',sum(F((a*k**3+b0*k*k+c*k+d)*b(k)**7,m**k) for k in range(r)),sgn*p**3,8)
    if p<=3:return
    dual()
    test('6b',sum(F(b(k),k*3**k) for k in range(1,p)),-2*sum(F(1,k) for k in range(1,p) if (k-p)%3),3)
    if p>5:test('6c',sum(F(b(k),k*k*4**k) for k in range(1,p)),-H(h)**2/2-F(7,4)*H(p-1)/p,3)
    def q(n):
        s=lambda z:sum(F((4*k+1)*b(k)*C(3*k,k),(2*k+1)*27**k) for k in range(z))
        return F(27**n,(p*n)**4*b(n)*C(3*n,n))*(s(p*n)-chi(-3)*s(n))
    Q=[q(j) for j in range(1,5)]
    if p>5:test("13 slope",Q[1],Q[0],1)
    for k,x in enumerate(Q):
        test('13',x,0,0)
        if p>5:test('13a',x,Q[0]+k*(Q[1]-Q[0]),2)
    test('17a',sum(F(C(4*k,2*k+1)*b(k),48**k) for k in range(1,p)),F(5,12)*p*p*F(bernoulli(p-2,F(1,3))),3)
    test('17b',p*p*sum(F(48**k,k*(2*k-1)*b(2*k)*b(k)) for k in range(1,p)),4*chi(-3)+4*p,2)
    for m in (2,-6):
        t=[sum(C(n,k)*b(k)*pow(m,-k,p*p) for k in range(n+1))**2 for n in range(3*p)]
        for n in (1,2,3):test('18',sum(t[:p*n]),chi(-1)*sum(t[:n]),2)
    if p>5:
        u=[sum(C(n,k)*C(n+2*k,2*k)*b(k)*(-324)**(n-k) for k in range(n+1)) for n in range(p)]
        test('39',sum(F((357*n+103)*b(n)*u[n],2160**n) for n in range(p)),p*chi(-1)*(54+49*chi(-15)),2)
    test('48a',sum(F(poly(n,1),16**n) for n in range(p)),chi(-3)*(1-F(3**(p-1)-1,4)),2)
    if p%12==7 or p%6==5:test('48b',sum(F(poly(n,-2)*b(n),96**n) for n in range(p)),0,2 if p%6==5 else 1)
    if p%7 in (3,5,6):test('48c',sum(F(b(n),14**n)*poly(n,F(1,2)) for n in range(p)),0,2)
    r1=sum((3*H(k-1)**2+4*H(k-1)/k)/(k*k*b(k)) for k in range(1,p))
    r2=sum((3*H(k)**2-4*H(k)/k)*b(k)/k for k in range(1,p))
    test('52a',p*r1,-3*H(p-1)/(p*p)-F(p*p,5)*F(bernoulli(p-5)),3)
    test('52b',r2,6*H(p-1)/(p*p)+F(8*p*p,5)*F(bernoulli(p-5)),3)

def det_fraction(v,n,m):
    from sympy import Matrix
    return int(Matrix(n,n,lambda i,j:v[i+j].numerator*pow(v[i+j].denominator,-1,m)%m).det())%m

if __name__=='__main__':
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43):
        tests()
    print(dict(counts))
