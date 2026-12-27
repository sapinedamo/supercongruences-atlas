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
K=[]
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
 K.append((t,res(t*A),s.cancel(r[i]/r[j]),s.cancel(t*B)))
def acoeff(q,p):
 n,d=s.fraction(s.cancel(q))
 ns,ds=[list(map(int,reversed(s.Poly(t,h).all_coeffs()))) for t in (n,d)]
 def mul(f):
  w=[]
  for i in range(p):
   u=sum(f[i-j]*ns[j] for j in range(min(i+1,len(ns))))-sum(w[i-j]*ds[j] for j in range(1,min(i+1,len(ds))))
   w.append(u*pow(ds[0],-1,p)%p)
  return w
 f=[1]+[0]*(p-1)
 a=0
 for t in range(1,p):
  f=mul(f);a+=sum(f[p-1-j]*[1,-1,0][j%3] for j in range(p))*pow(t,-2,p)
 return a%p
z=(1+s.sqrt(-3))/2
root=lambda j:s.expand(z**(j%6))
qred=lambda e:s.simplify(s.expand_complex(e))
W=(k-z)/(k-(1-z))
a=[None]*6
for x in [0,1,2,-1,s.Rational(1,2),s.oo]:
 j=next(j for j in range(6) if qred((W.subs(h,x-1) if x!=s.oo else 1)*root(j)-1)==0)
 a[j]=x
assert a==[s.oo,2,1,s.Rational(1,2),0,-1]
g=[]
for j in range(6):
 y=root(j)
 den=qred(z-y*(1-z))
 if j==2: g.append({-1:qred(y*(1-z)/(1-y)),0:qred(y/(1-y)),1:0})
 else:g.append({-1:0,0:qred(y*(1-z)/den),1:qred(y*(2*z-1)/den**2)})
E=[qred(sum(a*root(j*i) for i,a in enumerate([5,5,-4,-1,-1,-4]))/36) for j in range(6)]
print(E)
g[2]={-1:qred(root(2)*(1-z)/(1-root(2))),0:qred(root(2)/(1-root(2))),1:0}
ls=[]
for t,y,q,b in K:
 n=[valuation(q.subs(h,h+x-1) if x!=s.oo else q.subs(h,1/h)) for x in a]

 b=s.cancel(b/L).series(h,0,2).removeO().expand()
 acc=0
 for i,j in combinations(range(6),2):
  if not n[i]*n[j]:continue
  acc+=n[i]*n[j]*E[(i-j)%6]*sum(b.coeff(h,l)*g[j][m]*(g[i][-1-l-m]+int(l+m==-1)) for l in (-1,0,1) for m in (-1,0,1) if -1<=-1-l-m<=1)
 ls.append(qred(acc))
print(ls,sum(ls).simplify())
assert sum(ls).simplify()==-3

assert [t[1] for t in K]==[-2,-2,-2,4,2,0,4,-2,0,4,-2,0,-12,-4,2]
for p in list(s.primerange(5,102)):
 a=sum(y*acoeff(q,p) for _,y,q,b in K if y)%p
 H=sum(pow(i,-2,p) for i in range(1,p//3+1))%p
 chi=[0,1,-1][p%3]
 assert (3*a+8*chi*H)%p==0
 from math import comb
 sp=sum((-1)**k*sum(comb(k,j)**3*(-8)**j for j in range(k+1)) for k in range(p))
 assert (2*(sp-chi)+p*p*(a+3*chi*H))%(p**3)==0
 print(p,'OK')
