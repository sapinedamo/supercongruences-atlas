"""Exact rational checks for the two paths, without dependencies."""
from functools import cache
from fractions import Fraction as R
from math import comb,factorial,prod

h=R(1,2)
def rf(a,n):
    return prod((a+i for i in range(n)),start=R(1))
@cache
def half(n):
    return R(rf(h,n)) if n>=0 else (-1)**(-n)/rf(h,-n)
def B(n):
    return comb(2*n,n)
def C(n):
    return comb(3*n,n)
@cache
def T(n,k):
    return (half(n)/factorial(n))**3*half(k)**3*factorial(2*n+k-1)/(half(k-n)*factorial(n+k)**3)
def f(n,k):
    return 48*(n+2*k+h)
def A(n,k):
    return k-n+h
def F(n,k):
    return n**3*T(n,k)*f(n,k)/A(n,k) if n else 0
def G(n,k):
    return T(n,k)*12*(12*k*n**2+6*k*n+k+20*n**3+12*n**2+2*n) if n+k else 12
@cache
def L(n,k):
    return 12*Sa(n)-sum(F(n,j) for j in range(k))
@cache
def Sa(n):
    return sum(R((10*i*i+6*i+1)*B(i)**5,(-256)**i) for i in range(n))
@cache
def Sb(n):
    return sum(R((74*i*i+27*i+3)*B(i)**4*C(i),4096**i) for i in range(n))
@cache
def unit(p,a,c):
    b=prod(1+R(p*c,j) for j in range(1,p*abs(a)) if j%p)
    # Index -u amounts to inverting the product over negative unit factors.
    return b if a>=0 else 1/unit(p,-a,-c)
def U(p,x,z):
    return (R(1,4**((p-1)*(4*x+2*z)))*unit(p,x,x)**3*unit(p,z,z)**3*
            unit(p,x,z-x)*unit(p,x,x+z)/(unit(p,z-x,z-x)*unit(p,x,z)**2))
def H(p,x,z):
    return U(p,x,z)*sum(A(x,z)*f(p*x,p*z+s)*rf(p*z+h,s)**3*rf(p*(2*x+z),s)
                        /(rf(p*(z-x)+h,s+1)*rf(p*(x+z)+1,s)**3) for s in range(p))-f(x,z)
def mod(a,p):
    return a.numerator*pow(a.denominator,-1,p)%p
@cache
def parameter_T(n,k,v):
    return (R((-1)**n*B(n),2*n)*(rf(v,n)/factorial(n))**4*
            rf(1-v,k)**3*rf(2*n,k)/(rf(1-v-n,k)*rf(1+n,k)**3))
def parameter_F(n,k,v):
    return 48*n**3*parameter_T(n,k,v)*(n+2*k+1-v)/(k-n+1-v)
def parameter_G(n,k,v):
    return 48*parameter_T(n,k,v)*(n*(5*n*n+6*v*n+2*v*v)+k*(3*n*n+3*n*v+v*v))
def parameter_V(n,k,v):
    return 48*n**3*(n+k)**3*parameter_T(n,k,v)*(n+2*v-k)/(v*(v-k)**3)
@cache
def parameter_L(n,k,v):
    return 12*sum((-1)**i*B(i)*(rf(v,i)/factorial(i))**4*(10*i*i+12*i*v+4*v*v)
                  for i in range(n))-sum(parameter_F(n,j,v) for j in range(k))
def parameter_U(p,x,z,v):
    return (unit(p,x,x)*unit(p,x,v)**4*unit(p,z,-v)**3*unit(p,z,2*x)/
            (unit(p,z,-v-x)*unit(p,z,x)**3))
def parameter_H(p,x,z,v):
    def a(x,z,v):return (x+v)**3*(x+v-z)
    def b(x,z,v):return v*(v-z)**3
    def w(x,z,v):return 48*(x+2*v-z)
    u=parameter_U(p,x,z,v)
    return w(x,z,v)*(u-1)+p**3*u*a(x,z,v)*sum(
        w(p*x,p*z,p*v+s)*prod(a(p*x,p*z,p*v+i) for i in range(1,s))/
        prod(b(p*x,p*z,p*v+i) for i in range(1,s+1)) for s in range(1,p))
for p in [5,7,11,13,17,19]:
    digits=set()
    for n in range(1,6):
        for k in range(6):
            for v in [h,R(-1,3)]:
                t=parameter_T(n,k,v)
                assert parameter_L(n+1,k,v)-parameter_L(n,k,v)==parameter_G(n,k,v)
                assert parameter_L(n,k,v)-parameter_L(n,k,v+1)==parameter_V(n,k,v)
                assert parameter_L(n,k,v)-parameter_L(n,k+1,v)==parameter_F(n,k,v)
                assert parameter_U(p,n,k,v)==p*parameter_T(p*n,p*k,p*v)/t
                assert (sum(parameter_V(p*n,p*k,p*v+s) for s in range(p))/p**2-
                        parameter_V(n,k,v)==n**3*(n+k)**3*t/(v*(v-k)**3)*parameter_H(p,n,k,v))
                q=-(parameter_L(p*n,p*k,p*v)-p**2*parameter_L(n,k,v))/(p**5*n**3*(n+k)**3*t)
                digits.add(mod(q,p))
    assert len(digits)==1
    print(p, 'three shifts and deformed quotient OK, Q mod p =',digits.pop())
for p in [5,7,11,13,17,19]:
    beta=-sum(pow(i,-3,p) for i in range(1,p//2+1))*pow(2,-1,p)%p
    for n in range(1,6):
        assert L(p*n,p*n)==Sb(p*n)
        for k in range(6):
            assert F(n+1,k)-F(n,k)==G(n,k)-G(n,k+1)
            assert L(n,k)==sum(G(j,k) for j in range(n))
            assert U(p,n,k)==p*T(p*n,p*k)/T(n,k)
            assert sum(F(p*n,p*k+s) for s in range(p))/p**2-F(n,k)==n**3*T(n,k)/A(n,k)*H(p,n,k)
            q=-(L(p*n,p*k)-p**2*L(n,k))/(p**5*n**3*(n+k)**3*T(n,k))
            assert mod(q,p)==-224*beta%p
    print(p, 'rectangle OK, negative returned quotient mod p =',-224*beta%p)
for p,tests in [(5,[12,24,25,124,125]),(7,[24,48,49,342,343]),(11,[60,120,121]),(13,[84,168,169])]:
    beta=-sum(pow(i,-3,p) for i in range(1,p//2+1))*pow(2,-1,p)%p
    for n in tests:
        q=(Sb(p*n)-p**2*Sb(n))/((p*n)**5*B(n)**4*C(n))
        assert mod(q,p)==1792*beta*pow(3*pow(4096,n,p),-1,p)%p
    print(p, tests, 'normalized digits OK')
for p in range(7,200,2):
    if any(p%i==0 for i in range(2,int(p**0.5)+1)):
        continue
    n=p//2+1
    beta=-sum(pow(i,-3,p) for i in range(1,n))*pow(2,-1,p)%p
    assert mod((F(n,n-1)-9*p*p)/p**5+R(75,4)*beta,p)==0
    assert mod(sum(F(n,i) for i in range(n-1))/p**5-46*beta,p)==0
    assert mod((Sb(n)-3*p*p)/p**5-R(3,4)*beta,p)==0
print('Half shift endpoint and interior OK, all 7 <= p <= 199')
def test_reduction(p):
    h=p//2
    H=[R(0)]
    for i in range(1,p):H.append(H[-1]+R(1,i))
    W=sum(R(16**k,k**3*B(k)**2) for k in range(1,h+1))
    J=sum(H[k]/k**3 for k in range(1,h+1))
    K=sum(R(1,k**3) for k in range(1,h+1))
    a=p**2-41*p**3*H[-1]/2+R(p**5,4)*(W+2*K+8*p*J)
    assert mod(a-Sa(h+1),p**7)==0
    interior=sum(F(h+1,j) for j in range(h))/(3*p**5)
    assert mod(W-42*H[-1]/p**2-4*p*J,p**2)==0
    assert mod(interior+46*H[-1]/p**2-12*p*J,p**2)==0
for p in range(7,200,2):
    if any(p%i==0 for i in range(2,int(p**0.5)+1)):continue
    test_reduction(p)
print('Reduction to W and half harmonic sums OK, all 7 <= p <= 199')
