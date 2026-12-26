"""Exact checks for the proposed proof of Sun 27(ii). Python 3.10+, SymPy."""
from math import comb, factorial
from fractions import Fraction as Q
from sympy import symbols, cancel, primerange, bernoulli, Rational

n,k=symbols('n k')
P=lambda n,k:(15*k+4)*(3*k+1)+18*n*(3*k+n+1)
f=lambda n,k: P(n,k)/(3*k+1)
g=lambda n,k: -81*k**3*(3*k-1)*(2*n+k+1)/((3*n+1)*(3*n+2))**2
Rk=-(2*k+2)*(2*k+1)*(3*n+3*k+1)**2*(3*n+3*k+2)**2*9/(27*(3*k+3)*(3*k+2)*(3*k+1)*(k+1)**3)
Rn=((3*n+3*k+1)*(3*n+3*k+2)/((3*n+1)*(3*n+2)))**2
assert cancel(Rn*f(n+1,k)-f(n,k)-Rk*g(n,k+1)+g(n,k))==0
print('WZ rational certificate verified.')

def mod(a,m):
    return a.numerator*pow(a.denominator,-1,m)%m

def G(t,p):
    g=Q(3*p**3*(3*p-1)*3**(3*p-1)*factorial(2*p),factorial(3*p)*factorial(p)**3)*(2*t+p+1)
    for j in range(1,p):
        g*=((t+j+Q(1,3))*(t+j+Q(2,3)))**2
    return g

def S(p):
    return sum(Q((15*j+4)*comb(2*j,j)**2*comb(3*j,j),(-27)**j) for j in range(p))

for p in primerange(5,300):
    p=int(p)
    m=p//3
    eta=1 if p%3==1 else -1
    L=sum(pow(i,-2,p) for i in range(1,m+1))
    target=4*eta*p+Q(8,3)*eta*p**3*L
    assert mod(S(p)-target,p**4)==0
    assert mod(Q(bernoulli(p-2,Rational(1,3)))-2*eta*L,p)==0
    if p>43:
        continue
    d=(1-eta)//2
    for z in [0,1,2,3,4,Q(-1,3)]:
        t=z+1
        A=t-Q(2,3)
        B=t-Q(1,3)
        low=-27*eta*p**3*A*A*B*B*(3*L+9*d)
        edge=-27*eta*p*B*B*(1+p**2*((2*t-Q(1,3))*L-9*(t+Q(1,3))**2+d*(18*t-3)))
        full=eta*(36*p*t+p**3*L*(216*t**3+48*t))
        vals=[G(i+p*z,p) for i in range(p)]
        assert mod(sum(vals[:m])-low,p**4)==0
        assert mod(vals[m]-edge,p**4)==0
        assert mod(sum(vals)-full,p**4)==0
print('Endpoint and cycle diagnostics through 43, prime sums and Bernoulli values through 299 verified.')
assert mod(S(5),625)==480
assert sum(comb(2*j,j)**2*comb(3*j,j)*pow(-27,-j,169) for j in range(13))%169==0
