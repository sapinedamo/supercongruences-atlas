import sympy as s
x=s.symbols('x')
P=x*(1-x)*(1-9*x)
M=(1+3*x)**2
t=27*x*(1-x)**2/(1+3*x)**3
z=4*t*(1-t)
m=(1/s.Integer(9)-x)/(1-x)
v=z.subs(x,m)
D=s.factor(m.diff(x)*P*M.subs(x,m)/P.subs(x,m)/M)
X=-3+4*s.sqrt(5)/3
def val(y):return s.radsimp(s.factor(y).subs(x,X)).expand().simplify()
a=s.factor(z.diff(x)/z);b=s.factor(v.diff(x)/v);l=s.factor(D.diff(x)/D);J=P/M
k=s.Rational(4,15);h=s.Rational(4,33)
jet=k*a-J.diff(x)/J
a2=a.diff(x)-jet*a
b2=b.diff(x)-jet*b
items=(z,v,D,a/b,l-k*a+h*b,(a2+2*k*a*a)/b**2,(-2*h*b*b-b2)/b**2)
expected=(-4,s.Rational(4,125),s.Rational(-5,2),s.Rational(10,11),0,s.Rational(200,363),s.Rational(-38,363))
assert tuple(map(val,items))==expected
assert (200*k-38*h)/363==s.Rational(536,3993)
t0=val(t)
j=27*(1+8*t0)**3/(t0*(1-t0)**3)
for v0 in [j,j-1728]:
    norm=s.simplify(v0*v0.xreplace({s.sqrt(5):-s.sqrt(5)}))
    print('norm factors',s.factorint(norm))
    assert max(s.factorint(norm))<=23
print("Moment comparison identities passed")
