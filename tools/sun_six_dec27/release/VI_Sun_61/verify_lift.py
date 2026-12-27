"""Exact rational descent for the Catalan correction. Requires Python and SymPy."""
from fractions import Fraction as Q
from itertools import combinations, product
from collections import defaultdict
import sympy as s
V,y=s.symbols('V y')
ind=(-1,0,1,2,3,4)
b={i: (1,i) if i<3 else (0,1) for i in ind}
z={i: -1 if i==4 else 1 for i in ind}
U={i:z[i]*V**b[i][0]*y**b[i][1] for i in ind}
D0=s.prod((1-U[i]) for i in ind)
c=dict(zip(ind,(1,-1,-1,1,0,0)))
tau=dict(zip(ind,((0,0),(0,5),(0,-5),(0,0),(-2,0),(2,0))))
def det(v,w):return v[0]*w[1]-v[1]*w[0]
def D(i,j):return det(b[i],b[j])
def a(i,j):
 if not D(i,j):return Q(0)
 return Q(c[i]*det(b[j],tau[j])-c[j]*det(b[j],tau[i]),D(i,j))
def K(i,j,k):return (a(i,k)*c[j]-a(i,j)*c[k])*D(j,k)
def interval(a0):
 breaks=sorted(set(Q(i,abs(g)) for g in a0 for i in range(abs(g)+1)))
 for left,right in zip(breaks,breaks[1:]):
  u=tuple((g*(left+right))//2 for g in a0)
  yield left,right,u
def moments(l,r,alt):
 hD=(0,5,1,0,-1,-5,0)
 hQ=(0,Q(-13,3),0,Q(7,3),Q(26,3),65,Q(2,3))
 hB=(0,-30,-4,-2,-4,-30,0)
 out=[]
 for t,T in enumerate((hD,hQ,hB)):
  def at(x):
   i=6*x
   assert i.denominator==1
   v=Q(T[int(i)])
   if alt:
    assert int(i)%2==0
    v=Q(2,2**(2+(t==2)))*T[int(i)//2]-v
   return v
  out.append(at(r)-at(l))
 return tuple(out)
def triple(i,j,k):
 idx=(i,j,k)
 d=(D(j,k),D(k,i),D(i,j))
 for l,r,f in interval(d):
  mon=s.prod(U[h]**(-g) for h,g in zip(idx,f))
  extra=any(h==4 and g%2 for h,g in zip(idx,d))
  tot=mon/s.prod((1-U[h]) for h in idx)
  yield d,f,tot,moments(l,r,extra)
def descend():
 F=0; rem=0
 for i in ind:
  for j,k in combinations(ind,2):
   if i in (j,k) and K(i,j,k):
    F-=K(i,j,k)*Q(1,3)*U[i]*U[j if i==k else k]/((1-U[i])*(1-U[j])*(1-U[k]))
 for i,j,k in combinations(ind,3):
  if not K(i,j,k):continue
  A=K(i,j,k)/D(j,k)**2
  assert A==K(j,k,i)/D(k,i)**2==K(k,i,j)/D(i,j)**2
  for d,f,tot,(x,h,g) in triple(i,j,k):
   rem-=A*tot*x
   F-=A*tot*(h+Q(2,3)*g*sum((e-U[t]/(1-U[t]))/s.Integer(w)
        for e,t,w in zip(f,(i,j,k),d)))
 assert s.cancel(rem)==0
 return s.cancel(sum(s.cancel(t*D0**2) for t in s.Add.make_args(F))/D0**2)
def second_form():
 # (lambda wedge C(P^2 beta + 2 P gamma'))/6 
 K0=[0,0]
 for i,j,k in product(ind,repeat=3):
  if not c[i]:continue
  if not D(i,j) or not D(j,k) or not D(k,i):
   # The rank-one terms are processed below.
   continue
  for d,f,tot,(_,_,g) in triple(i,j,k):
   e,h,t=d
   for r in range(2):
    K0[r]-=c[i]*tot*g*(Q(c[j]*tau[k][r],e*h*t)+2*a(j,k)*Q(b[k][r],e*h*h))
 for i in ind:
  # C(P_i^3) = +2 B * U_i/(1-U_i)^2 from sum over positive triples with sum p
  for r in range(2):
   K0[r]+=c[i]**2*tau[i][r]*2*U[i]/(1-U[i])**2
 L=[-sum(c[i]*U[i]*b[i][r]/(1-U[i]) for i in ind) for r in range(2)]
 K0=[s.cancel(sum(s.cancel(t*D0**2) for t in s.Add.make_args(G))/D0**2) for G in K0]
 return s.cancel(det(L,K0)/6)
def checkH(f):
 t=0
 for d in (y,1):
  h,l=s.cancel(f*(V-d)**2/V).as_numer_denom()
  t+=s.factor((s.diff(h,V).subs(V,d)*l.subs(V,d)-h.subs(V,d)*s.diff(l,V).subs(V,d))/l.subs(V,d)**2)
 return s.factor(t)
def second_reduced():
 om=-sum(det(b[i],tau[i])*U[i]/(1-U[i]) for i in ind)
 return s.cancel(second_form()-om*sum(2*c[i]**3*U[i]/(1-U[i])**2 for i in ind)/6)

from functools import lru_cache
sg=(1,1,-1,-1)
Bvec=((-1,0),(1,1),(-1,1),(1,2),(-1,0),(1,1),(0,1),(0,1))
@lru_cache(None)
def prj(v,h):
 for i,j in combinations(range(4),2):
  if h in (i,j):continue
  d=det(v[i],v[j])
  if d:break
 else:return Q(0)
 k=next(t for t in range(4) if t not in (i,j,h))
 L=[None]*4
 L[h]=(Q(1),Q(0))
 L[k]=(Q(0),Q(1))
 L[i]=tuple(-Q(det(v[t],v[j]),d) for t in (h,k))
 L[j]=tuple(-Q(det(v[i],v[t]),d) for t in (h,k))
 out=Q(0)
 if (0,0) in L[:3]:return out
 # rational sum over affine line excluding all roots
 roots=set(-a/b for a,b in L[:3] if b)
 for x in roots:
  # negate constant Laurent term from roots other than x
  val=[Q(1),Q(0),Q(0),Q(0)]
  e=0
  for a,b in L[:3]:
   c=a+b*x
   if c==0:
    val=[r/b for r in val]
    e+=1
   else:
    nxt=[]
    for m in range(4):
     nxt.append((val[m]-(nxt[-1]*b if m else 0))/c)
    val=nxt
  out-=val[e]
 return out
def res(v,G):
 # Laurent coefficient x^-1 at moving poles of charge -1
 out=Q(0)
 for h in set(b for a,b in v if a==-1):
  val=[G[0]*h+G[1],G[0],Q(0),Q(0)]
  e=0
  for a,b in v:
   c=a*h+b
   if c==0:
    val=[r/a for r in val]
    e+=1
   else:
    nxt=[]
    for m in range(4):
     nxt.append((val[m]-(nxt[-1]*a if m else 0))/c)
    val=nxt
  out+=val[e-1]
 return out
def slopes():
 out=defaultdict(Q)
 for i,j,k in product(range(4),repeat=3):
  for l in range(4,8):
   ids=(i,j,k,l)
   v=tuple(Bvec[h] for h in ids)
   cf=-Q(sg[i]*sg[j]*sg[k]*(5,5,-2,2)[l-4],6)
   for t in (0,2,3): # y at 1, zeta, -1
    for s in set(b*t%6 for a,b in v if a==-1):
     x=tuple((a*s+b*t+(3 if idx==7 else 0))%6 for (a,b),idx in zip(v,ids))
     w=tuple(g for g,r in zip(v,x) if not r)
     if len(w)<3 or not any(a==1 for a,b in w):continue
     if len(w)==4:
      G=tuple(-sum(v[h][r]*prj(v,h) for h in range(4))/3 for r in range(2))
     else:
      h=next(q for q in range(4) if x[q])
      u=(None,Q(1,9),Q(-4,27),Q(-1,4),Q(-4,27),Q(1,9))[x[h]]
      G=(Q(0),-u*prj(v,h))
     out[t,l]+=cf*res(w,G)

 expected=((Q(-155,36),Q(-155,36),Q(16,9),Q(4,3)),
           (Q(-5,9),Q(-5,9),Q(16,9),Q(4,3)),
           (Q(-65,12),Q(-65,12),Q(0),Q(0)))
 for t,row in zip((0,2,3),expected):
  assert tuple(out[t,l] for l in range(4,8))==row
 print('All twelve Laurent coefficients agree.')

def pair(A,B,h):
 if h==0: return (72,30) if A%2==0 else (75,85)
 return (((72,48),(-6,-4),(126,84),(-60,-40),(126,84),(-6,-4)),((75,-4),(-9,48),(129,32),(-63,12),(129,32),(-9,48)))[A%2][B%6]
def coeff(m):
 def val(i,a,b,l,r):
  X=0
  for s in range(1,7):
   def ct(t):
    return ((m-1)//t-s)//6+1 if t else 0
   if i==0:A,B= (m-a*s),(2*a-b)*s-m
   else:A,B=(a-b)*s,m-(2*a-b)*s
   x,y0=pair(A,B,i)
   w=(-a*x+(2*a-b)*y0) if i==0 else ((a-b)*x-(2*a-b)*y0)
   X+=w*(ct(r)-ct(l))
  return X
 return 2*(val(0,1,0,2,1)+val(1,1,0,0,2)-val(0,2,1,3,2)-val(1,2,1,0,3))
def chamber(S):
 X,Y=s.symbols('X Y')
 T=s.cancel(S.subs({V:1/X,y:X*Y}, simultaneous=True))
 den=(1-X)*(1-Y)*(1-X*Y)*(1+X*Y)*(1-X*Y**2)*(1-X**2*Y)
 T=s.Poly(s.cancel(T*den**2),X,Y)
 assert T.degree(X)<=12 and T.degree(Y)<=12
 d=defaultdict(Q,{(i,j):Q(u) for (i,j),u in T.terms()})
 for a,b,e in ((1,0,1),(0,1,1),(1,1,1),(1,1,-1),(1,2,1),(2,1,1)):
  for _ in range(2):
   for i,j in product(range(61),repeat=2):
    if i>=a and j>=b:d[i,j]+=e*d[i-a,j-b]
 def val(i,j):
  if i>j:return val(j,i)
  if i==0:return 15*j
  if 2*i<=j:l,r,h=i,j-2*i,0
  else:l,r,h=j-i,2*i-j,1
  A,B=pair(l,r,h)
  return A*l+B*r
 for i,j in product(range(61),repeat=2):
  assert 9*d[i,j]==val(i,j),(i,j,d[i,j])
 for m in range(1,37):
  if m%6 in (1,5):
   assert coeff(m)==-52*m+16+36*(1 if m%6==1 else -1)
 print('Rational chamber certificate and all unit classes agree.')
def edges(T):
 assert s.cancel(T.subs(y,0)-Q(5,3)*V/(1-V)**2)==0
 assert s.cancel(s.cancel(T.subs(V,V/y)).subs(y,0)-Q(5,3)*V/(1-V)**2)==0
 assert s.cancel(T.subs(V,V*y)).subs(y,0)==0
 assert s.cancel(T.subs(V,0))==0
 assert s.cancel(T*(1-V)**2*(V-y)**2).as_numer_denom()[1].subs(V,1)!=0
 assert s.cancel(T*(1-V)**2*(V-y)**2).as_numer_denom()[1].subs(V,y)!=0
if __name__=='__main__':
 if not __debug__: raise RuntimeError('Assertions required')
 F=descend()
 edges(F)
 chamber(F)
 T=second_reduced()
 edges(T)
 d=y*(1-35*y-124*y**2-134*y**3-124*y**4-35*y**5+y**6)
 assert s.cancel(checkH(T)+2*d/(9*(1-y**2)**2*(1+y+y**2)**2))==0
 print('All edge identities and the reduced diagonal agree.')
 slopes()
