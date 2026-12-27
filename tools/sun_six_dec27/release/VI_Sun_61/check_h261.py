"""Exact dilogarithm coefficient certificate in Q(sqrt(-3)). Python with SymPy."""
from sympy import *
from math import comb
K=QQ.algebraic_field(sqrt(-3))
z,o=K.zero,K.one
d=K.unit; A=(d-3*o)/(2*o);B=(-d-3*o)/(2*o)
def cv(a):
 if isinstance(a,int):return a*o
 return a
def sh(a):return str(K.to_sympy(a)).replace('sqrt(3)*I','δ')
def C(a):return cv(a).exquo(o)
lam={-2:-1,-1:2,d:-1,-d:-1}
mu={-1:-1,-3*o/(2*o):1,d:1,-d:1}
# P derivative coefficient chi= dlog[(lambda-r)/(lambda-q)]-dlog(r/q); similarly mu
dl={-3:1,-3*o/(2*o):1,0:-2,-1:-1,-2:-1}
dm={0:1,-1:2,-3*o/(2*o):1,-2:-1,-3:-2}
terms={}
for Y,sy in [(A,1),(B,-1)]:
 for D,L in [(dl,lam),(dm,mu)]:
  for b,e in D.items():
   b=cv(b)
   for c,f in L.items():
    c=cv(c)
    for v,u in [(b-c,1),(b,-1)]:
     x=v/(b-Y)
     if x==z or x==o:continue
     terms[x]=terms.get(x,z)+sy*e*f*u*(b-Y)
def orbit(x):return [x,o/x,o-x,o/(o-x),o-o/x,o/(o-o/x)]
q=set([z,o]);W=(d-o)/(2*o)
u=[W,-W,d,-d,-2*o,2*o,-3*o]
def orbit(x):return [x,o/x,o-x,o/(o-x),o-o/x,o/(o-o/x)]
def add(x,v,w):return [i+x*j for i,j in zip(v,w)]
def mul(x,v):return [x*i for i in v]
def log2(x):
 def get(x):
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
v=Z
for x,t in terms.items():
 if t!=z:v=add(t,v,q[x])
du=lambda x:add(-2*(o-x),add(-2*(o+x),q[x*x],q[x]),q[-x])
def fun(w):
 x=-o;a=2*o;b=o+w
 s=add(o-w,mul(-o,q[x]),q[a]);s=add(o,s,q[w*x]);s=add(-a,s,q[o-b/a]);s=add(b,s,q[w*a/b]);s=add(-b,s,q[o-w*a/b]);s=add(-o,s,q[w]);s=add(a,s,q[o-w]);s[-2]+=(o-w)
 return s
show(v)
for j,w in [(4,du(o/(2*o))),(6,du(d)),(5,add(o/(2*o),add(o-2*o,mul(2*o,q[2*o]),q[-o]),log2(2*o))),(1,du(W))]:
 print('remove',j,sh(v[j]/w[j]));v=add(-v[j]/w[j],v,w);show(v)
w=fun(W);w=add(-w[1]/du(W)[1],w,du(W));w=add(-w[5],w,add(o,mul(o,q[2*o]),[z]*len(u)+[o,z,z]))
show(w)
v=add(-v[3]/w[3],v,w)
show(v)

assert v==mul(6*d*W,q[W])
print('Exact reduction of V verified.')
for p in primerange(5,200):
    t=0
    v=0
    for k in range(1,p):
        t+=pow(k,-2,p)
        v+=t*pow(-1,k)*sum(comb(k,j)**3*(-8)**j for j in range(k+1))
    b=bernoulli(p-2,Rational(1,3))
    assert (v-int(b.p)*pow(int(b.q),-1,p))%p==0
print('Direct congruence verified at all 44 primes from 5 to 199.')
