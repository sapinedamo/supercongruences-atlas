"""Exact local comparison at discriminant -24. See docs/QUARTIC_82.md."""
from verify_towers_81 import check
check(4,2304,6,8,1)
import sympy as s
x,u=s.symbols('x u')
P=x*(1-x)*(1-9*x)
M=(1+3*x)**2
M4=1+18*x-27*x*x
t=27*x*(1-x)**2/(1+3*x)**3
v=64*x/M4**2
z=4*t*(1-t)
w=4*v*(1-v)
D=M4/M
X=1-2*s.sqrt(2)/3
Y=2-X
def val(y):return s.radsimp(s.factor(y).subs(x,X)).expand().simplify()
a=s.factor(z.diff(x)/z);b=s.factor(w.diff(x)/w);l=s.factor(D.diff(x)/D)
J=s.diff((x-X)/(x-Y),x)*P/M
k=s.Rational(1,6);h=s.Rational(1,8)
jet=-2/(X-Y)
a2=a.diff(x)-jet*a
b2=b.diff(x)-jet*b
items=(z,w,D,a,b,l,a/b,l-k*a+h*b,(a2+2*k*a*a)/b**2,(-2*h*b*b-b2)/b**2,J.diff(x)/J-k*a)
q=s.Rational
assert tuple(map(val,items))==(q(1,2),q(1,9),s.sqrt(2),-27*s.sqrt(2)/2-18,
    -36-24*s.sqrt(2),3*s.sqrt(2)/4+q(3,2),3*s.sqrt(2)/8,0,-q(3,32),-q(1,16),0)
# Symbolic reduction of the three reciprocal and two moment formulas.
p,L,C=s.symbols('p L C')
def outputs(S,K,T,e):
    U=(3*T/2+11*K/16+3*S/32)/8
    c=2*S+16*K/3-256*T/3-p**2
    d=-256*K/3-16*S/3+22*c/3-p
    v=-32*T/9-14*K/9-11*S/12
    return [e*t for t in (T,U,c,d,v)]
def compare(lhs,rhs,prec):
    for a,b,n in zip(lhs,rhs,prec):
        assert s.series(a-b,p,0,n).removeO().simplify()==0
for e in [-1,1]:
    S=e*(L-2*p-p**2/L)
    K=(e*p-S)/8
    T=(8*K**2+S*K+q(3,16)*(S**2-p**2))/(16*S)
    compare(outputs(S,K,T,e),[(3*L-8*p-4*p**2/L)/256,(13*L+12*p-16*p**2/L)/4096,
            (L+2*p)/3-e*p**2,(70*L-(148+9*e)*p)/9,(-55*L+98*p+56*p**2/L)/72],[3,3,3,2,3])
    r=-e
    T0=e*p/12-C/9
    T=9*r*T0/32-(2*r+1)*e*p/128
    compare(outputs(0,e*p/8,T,e),[(4*C-(1+e)*p)/128,(6*C+(8 if e==1 else 11)*p)/1024,
            (-8*C+(2*e+4)*p)/3,(-176*C+(35*e-8)*p)/9,(-4*C+(e-6)*p)/36],[2]*5)
print('Both signatures, both characters and all five outputs checked.')
