"""Certificates and finite diagnostics for docs/MORE_TOWERS.md. Python 3.10+."""
from math import comb
from fractions import Fraction

def h(i):
    return (4*i-3)*(2*i-1)*(4*i-1)

def U(m,k):
    val=Fraction(1)
    for i in range(1,m+1):
        val*=Fraction(h(i+k),h(i))
    return val

def R(m,k):
    t=m+k
    a=(U(m,k)*Fraction((4*t+1)*(2*t+1),(4*m+1)*(2*m+1)))**2
    b=a*Fraction(4*t+3,4*k+1)**2
    c=4*b*Fraction(t+1,2*k+1)**2
    d=c*Fraction(4*t+5,4*k+3)**2
    row=[a,b,c,d]
    assert row == [Fraction(comb(4*t+2+s,4*k+s),comb(t,k))**2 for s in range(4)]
    return row

def mod(q,d):
    return q.numerator*pow(q.denominator,-1,d)%d

assert mod(U(3,3),8)==3
for i in range(32):
    assert (h(i+8)**2-h(i)**2)%32==0
    assert (h(i)-3*(2*i-1))%8==0
rows=[[mod(a,16) for a in R(2,k)] for k in range(2)]
J=[mod(2+sum(R(10,k)),64) for k in range(8)]
assert rows==[[1,9,4,4],[9,1,0,0]]
assert J==[4,28,52,12,36,60,20,44]
assert [sum(a*b for a,b in zip(row,J[4*i:])) for i,row in enumerate(rows)]==[512,384]
assert sum(comb(2+k,k)**2 for k in range(3))==46
assert sum(comb(10+k,k)**2 for k in range(11))%32==4
print("Two-step certificate and starting values verified.")

# Independent diagnostics, separate from the certificate.
m=0
for r in range(1,8):
    m=4*m+2
    M=2**(2*r+6)
    central=1
    total=0
    for k in range(m+1):
        total=(total+(21*k+8)*pow(central,3,M))%M
        central=central*2*(2*k+1)//(k+1)
    assert total==8*4**r
print("Binary heights 2 through 14 verified at the stated precisions.")

def normalized(m):
    q=3*m+1
    return Fraction(sum((21*k+8)*comb(2*k,k)**3 for k in range(2*m+1)),8*q)

for m in range(1,31):
    q=3*m+1
    C=comb(2*m,m)
    product=Fraction(1)
    series=Fraction(1)
    for k in range(1,m+1):
        product*=(1-Fraction(q*q,k*k))**2
        series-=Fraction(2*q*q,k*k-q*q)*Fraction(comb(2*m,m+k),C)**2
    assert normalized(m)==product*series
print("Hermite identity checked at m=1 through 30.")

for p in range(5,62,2):
    if any(p%i==0 for i in range(2,p)):
        continue
    l=p//3
    y=sum((1+Fraction(comb(2*l,l+k),comb(2*l,l))**2)/(k*k) for k in range(1,l+1))
    assert mod(y,p)==0
    if p%3==1:
        a,m,z=1,l,y
    else:
        a,m=2,(p*p-1)//3
        C=comb(2*m,m)
        z=sum((1+Fraction(comb(2*m,m+p*t),C)**2)/(t*t) for t in range(1,l+1))
        z+=sum(Fraction(p*comb(2*m,m+k),C*k)**2 for k in range(1,m+1) if k%p)
    assert mod(z,p)==0
    assert mod(normalized(m)-1+2*p*p*z,p**4)==0
    # The extra digit below is only an experimental check.
    assert mod(z,p**2)==0
print("Odd-prime first-height reductions and candidate final digits checked through 61.")
