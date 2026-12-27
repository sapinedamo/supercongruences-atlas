"""Exact q series for the degree-five correspondence on X_0(6), SymPy."""
from sympy import Matrix, symbols, Rational as Q, factor, expand, sqrt, together, simplify, diff
from math import comb
def prod(f,g):return [sum(f[j]*g[i-j] for j in range(i+1))for i in range(73)]
unit=[1]+[0]*72
# x=q prod_n (1-q^n)^4 (1-q^{6n})^8 / ((1-q^{2n})^8 (1-q^{3n})^4)
a=[0,1]+[0]*71
for n in range(1,73):
    e=4-8*(n%2==0)-4*(n%3==0)+8*(n%6==0)
    if e:
        v=unit[:]
        for k in range(1,72//n+1):v[n*k]=(-1)**k*comb(e,k) if e>0 else comb(-e+k-1,k)
        a=prod(a,v)
b=[a[i//5] if i%5==0 else 0 for i in range(73)]
aa=[unit];bb=[unit]
for n in range(6):
    aa.append(prod(a,aa[-1]))
    bb.append(prod(b,bb[-1]))
cols=[prod(aa[i],bb[j])for i in range(7)for j in range(7)]
kernel=Matrix(cols).T.nullspace()
assert len(kernel)==1
r=kernel[0];r=r/r[6]
print('x coefficients',a[:15]);print('Matrix',r.reshape(7,7))
x,y=symbols('x y')
poly=expand(sum(r[i*7+j]*x**i*(9*y)**(6-j)for i in range(7)for j in range(7)))
print('diagonal',factor(poly.subs(y,x)))
X=-3+4*sqrt(5)/3
def atX(t):return simplify(t.subs({y:X,x:X}).expand())
px=atX(diff(poly,x));py=atX(diff(poly,y))
print(px,py)
assert px==py and py!=0
uxx=simplify(atX(diff(poly,x,2)-2*diff(poly,x,y)+diff(poly,y,2))/(2*py))
print('u_xx',uxx)
P=x*(1-x)*(1-9*x);M=(1+3*x)**2
t=27*x*(1-x)**2/(1+3*x)**3;m=(Q(1,9)-x)/(1-x)
v=4*t*(1-t);w=v.subs(x,m);J=P/M
B=diff(m,x)*P*M.subs(x,m)/M/P.subs(x,m)
def ld(t):return atX(factor(diff(t,x)/t))
print('w1',simplify((uxx+ld(J))/ld(v)))
print('w2',simplify((uxx+ld(J)-ld(B))/ld(w)))
assert simplify(uxx-45*Q(1,2)-399*sqrt(5)/40)==0
assert simplify((uxx+ld(J))/ld(v))==Q(4,15)
assert simplify((uxx+ld(J)-ld(B))/ld(w))==Q(4,33)
print('Discriminant -7')
from sympy import cancel
u,t=symbols('u t')
w=-7*(1+u)/(1-u)
j=(w**2+13*w+49)*(w**2+5*w+1)**3/w
j0=cancel(j.subs(u,0));jp=cancel(diff(j,u).subs(u,0));jpp=cancel(diff(j,u,2).subs(u,0))
print('j0,jp,jpp',j0,jp,jpp)
def vals(i):
    if i==2:t0=(1+3*sqrt(-7))/2;ji=256*(1-t+t**2)**3/(t*(1-t))**2
    if i==4:t0=Q(-1,63);ji=64*(1+3*t)**3/(t*(1-t)**2)
    if i==6:t0=Q(-64,125);ji=1728/t
    z=4*t*(1-t) if i!=6 else t
    def at(t1):return simplify(t1.subs(t,t0).expand())
    assert at(ji)==j0
    tp=cancel(jp/at(diff(ji,t)));tpp=simplify((jpp-at(diff(ji,t,2))*tp**2)/at(diff(ji,t)))
    z0=at(z)
    a=simplify(at(diff(z,t))*tp/z0)
    ap=simplify((at(diff(z,t,2))*tp**2+at(diff(z,t))*tpp)/z0-a*a)
    qi=-z0/(2*(1-z0));wi=simplify(qi-ap/a**2)
    d=1-2*t0 if i!=6 else sqrt(1-z0)
    J=simplify(d/a)
    print(i,'z,a,d,J,q,w',z0,a,d,J,qi,wi)
    return a,d,J,qi,wi
a2,d2,J2,q2,w2=vals(2)
p,R=symbols('p R')
K2=p*w2;T2=8*R/63-32*K2/63
for i in [4,6]:
    ai,di,Ji,qi,wi=vals(i)
    B=simplify(J2/Ji)
    print('B=J2/Ji',B,'a2/ai',simplify(a2/ai))
    c=-1 if i==4 else 1
    Ti=simplify(c*(a2/ai)**2*(T2+(q2+w2)*K2)-(qi+wi)*c*p*wi)
    print('Ti',Ti)
    target=(-504*R/4225-32256*p/274625) if i==4 else (50*R/567+752*p/11907)
    assert simplify(Ti-target)==0
print("All local coefficients verified.")
