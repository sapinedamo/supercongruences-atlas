"""Exact certificate for the third digit. All operations before specialization
are performed in Q(sqrt(-3)). The entries stand for Frobenius images.
No solving or fitting is needed. This script checks the displayed relation."""
from sympy import *
K=QQ.algebraic_field(sqrt(-3))
z,o=K.zero,K.one
d=K.unit
def sh(a):return str(K.to_sympy(a)).replace('sqrt(3)*I','delta')
def primes(x):
 if x==z:return set()
 a=K.to_sympy(x*K.convert(K.to_sympy(x).conjugate()))
 return set(factorint(int(a.p)))|set(factorint(int(a.q)))
def safe(x):
 assert primes(x)<=set([2,3,7]),sh(x)
W=(d-o)/(2*o)
terms={};qlog={}
def cv(a):return K.convert(a)
def addD(x,t):
 if x in (z,o):return
 terms[x]=terms.get(x,z)+t
def hom(x,y,t):
 if y!=z:addD(x/y,t*y)
import sympy as s
from itertools import combinations
k,h=s.symbols('k h')
L=1+h+h*h
k=1+h
U=[(k-2)*(k-1)**2,k*k*(1-2*k),1+k,(1-k)*(2*k-1),k*(1-k*k),k*(2-k)]
e=[1,1,1,-1,-1,-1]
r=[s.cancel(C/U[3]) for C in U]
G=[s.cancel(c/(1-c)) if i!=3 else 0 for i,c in enumerate(r)]
dG=[s.cancel(-c/(1-c)**2) if i!=3 else 0 for i,c in enumerate(r)]
R=2*L/h
R1=s.cancel(sum(e[i]/(1-r[i]) for i in (0,1,2,4,5)))
def res(F):
 return s.residue(s.cancel(F),h,0)
def valuation(F):
 a,b=s.fraction(s.cancel(F))
 return min(i[0] for i in a.as_poly(h).monoms())-min(i[0] for i in b.as_poly(h).monoms())
Ks=[]
for i,j in combinations(range(6),2):
 if valuation(r[i])<valuation(r[j]):i,j=j,i
 t=e[i]*e[j]
 if j==3:
  B=R*(dG[i]+(R1-1)*G[i])
  A=B+R*(R1-1)
 elif i==3:
  B=R*(dG[j]+(R1-1)*G[j])
  A=B+R*G[j]
 else:
  B=R*G[i]*G[j]
  A=B+R*G[j]
 assert min(valuation(A),valuation(B))>=-1 and valuation(r[i]/r[j])>=0
 print(i,j,res(t*A),s.cancel(r[i]/r[j]))
 Ks.append((t,res(t*A),s.cancel(r[i]/r[j]),s.cancel(t*B)))
def fac(g):
 out={}
 for part,sg in zip(fraction(cancel(g)),[1,-1]):
    for u,a in factor_list(part,h)[1]:
        if u.as_poly(h).degree()==1:roots=[-cv(u.subs(h,0))/cv(diff(u,h))]
        else:
            assert expand(u)==expand(h**2+h+1)
            roots=[W,W*W]
        for x in roots:safe(x);out[x]=out.get(x,0)+sg*a
 return out
for t,y,g,b0 in Ks:
 if not y: continue
 n=fac(g);m=fac(1-g)
 z0=cv(g.subs(h,0))
 assert z0 in [z,o/(2*o)]
 for l,sg in [(W,-1),(W*W,1)]:
    f=sg*int(y)*o/l
    addD(z0,f)
    for b,a in n.items():
        if z0!=z:
            assert b!=z
            qlog[l/b]=qlog.get(l/b,z)-f*a
        for c in set(n)|set(m):
            if c==z:continue
            u=f*a*(z0*n.get(c,0)+(o-z0)*m.get(c,0))
            addD(l/c,u)
            if b!=z:
                u=u*l/b
                X=o-b/c;Y=o-b/l
                hom(X,Y,u);addD(X,-u);addD(Y,-u)
q=set([z,o]);W=(d-o)/(2*o)
u=[W,-W,d,-d,-2*o,2*o,-3*o]
def orbit(x):return [x,o/x,o-x,o/(o-x),o-o/x,o/(o-o/x)]
def add(x,v,w):return [i+x*j for i,j in zip(v,w)]
def mul(x,v):return [x*i for i in v]
def log2(x):
 def get(x):
  assert primes(x)<=set([2,3])
  norm=K.to_sympy(x*K.convert(K.to_sympy(x).conjugate()))
  return [-x*t/(2*o) for t in (factorint(int(norm.p)).get(j,0)-factorint(int(norm.q)).get(j,0) for j in [2,3])]
 a,b=add(o,get(x),get(o-x))
 return [z]*len(u)+[a*a,2*a*b,b*b]
q={z:[z]*(len(u)+3),o:[z]*(len(u)+3)}
for n,x in enumerate(u):
 if x in q: print('skip',sh(x));continue
 w=[z]*(len(u)+3);w[n]=o
 for j in range(3):
  if x not in q:q[x]=w
  y=o/x;r=mul(y,w)
  if y not in q:q[y]=r
  w=mul(o/(o-y),add(-y,mul(-o/(2*o),log2(y)),r));x=o-y
def show(w):print(' '.join('['+sh(k)+']'+s for k,s in zip(w,list(map(sh,u))+['q2²','q2q3','q3²']) if k!=z))
Z=q[o]
def log(x):
 def get(x):
  norm=K.to_sympy(x*K.convert(K.to_sympy(x).conjugate()))
  assert set(factorint(int(norm.p)))|set(factorint(int(norm.q)))<=set([2,3])
  return [-x*t/(2*o) for t in (factorint(int(norm.p)).get(j,0)-factorint(int(norm.q)).get(j,0) for j in [2,3])]
 if x==z or x==o:return [z,z]
 return add(o,get(x),get(o-x))
def product(x,y):
 a,b=log(x);c,g=log(y);return [z]*len(u)+[a*c,a*g+b*c,b*g]
good=set(q)
others=set(x for x,t in terms.items() if t!=z and x not in q)
du=lambda x:add(-2*(o-x),add(-2*(o+x),q[x*x],q[x]),q[-x])
dup=du(W)
two=add(o,q[2*o],[z]*len(u)+[o,z,z])
unknown=[-o+d,-o-d,(-3*o+d)/(6*o),(-3*o-d)/(6*o),
 -2*d/(3*o),(3*o+d)/(12*o),(3*o-d)/(12*o),2*o+2*d/(3*o),2*o-2*d/(3*o),2*d/(3*o)]
n0=len(Z)
N=n0+2*len(unknown)
def unit(i):return [o if a==i else z for a in range(N)]
def pad(a):return a+[z]*(N-len(a))
Z=pad(Z)
for x in q:q[x]=pad(q[x])
for i,x in enumerate(unknown):
 if x in q:continue
 print('var',i,sh(x))
 w=unit(n0+2*i); l=unit(n0+2*i+1)
 for j in range(3):
    safe(x);safe(o-x)
    if x not in q:q[x]=w
    y=o/x;r=mul(y,w)
    if y not in q:q[y]=r
    l=mul(y*y,l)
    w=mul(o/(o-y),add(-y,mul(-o/(2*o),l),r));x=o-y
v=mul(-8*d*W,q[W])
for x,t in terms.items():
 if t!=z:v=add(t,v,q[x])
for x,t in qlog.items():
 if t!=z:v=add(t,v,pad(product(x,o/(2*o))))
def relation(x,y):
 a=o-x;b=o-x*y
 s=add(o-y,mul(-o,q[x]),q[a]);s=add(o,s,q[y*x]);s=add(-a,s,q[o-b/a]);s=add(b,s,q[y*a/b]);s=add(-b,s,q[o-y*a/b]);s=add(-o,s,q[y]);s=add(a,s,q[o-y]);s=add(o,s,pad(product(x,y)))
 return s
certificate=[
(-o,W,8*o-8*d),
(-o,o+d,o-d),(-o,o-d,-o-d),
(-o,(3*o+d)/(6*o),(-3*o-d)/(2*o)),
(-o,(3*o-d)/(6*o),(3*o-d)/(2*o)),
(-d,(o-d)/(2*o),(5*o-d)/(2*o)),
(-d/(3*o),(o-d)/(2*o),(9*o-d)/(2*o))]
v=add(4*o-4*d/(3*o),v,pad(dup))
v=add(16*o-34*d,v,pad(two))
for x,y,c in certificate:
    assert x!=o and x*y!=o
    v=add(-c,v,relation(x,y))
assert v==Z
print("Exact coefficient certificate verified, dimension",N)
