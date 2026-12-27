"""Formal weight-three certificate. Run with SymPy and python-flint."""
import sympy as s
from itertools import product
def X(a,b):return s.eye(37).row((a%6)*6+b%6)
B=s.eye(37).row(36)
def Z(a):
 t=[1,91,13,7,13,91]
 return B*s.Rational(t[a%6]-t[(1-a)%6],648)
def P(a,b):return X(a,b)-X(1-a,1-b)+(Z(a) if (a-b)%6==0 else B*0)
R=range(6)
def sumv(l):return sum(l,B*0)
def T(m,c):
 return (216//c)*sumv(X(a-i,-i)+Z(-i)/2*int(a==0)+sumv(P(a-j,-i) for j in range(i)) for i in range(m) for a in range(0,6,6//c))
def rels():
 yield 'B',sumv(X(a,b) for a,b in product(R,repeat=2))-B
 for a,b in product(R,repeat=2):
    yield ('sh',a,b),X(a,1-b)-X(a,a+b)-X(b,a+b)+X(1-a-b,1-b)
    yield ('P1',a,b),P(a,b)+P(1-a,b)
    yield ('P2',a,b),P(a,b)-P(a,1-b)
 for a in R:
    yield ('ps',a),sumv(P(a,b) for b in R)
    yield ('sp',a),sumv(P(b,a) for b in R)
 for k in [2,3,6]:
    for a,b in product(range(6//k),R):
        yield ("ps1",k,a,b),sumv(P(i,b) for i in R if i%(6//k)==a)-k*sumv(P(k*a-j,b) for j in range(k))
        yield ("ps2",k,a,b),sumv(P(b,i) for i in R if i%(6//k)==a)-k*k*sumv(P(b,k*a-j) for j in range(k))
    for a,b in product(range(6//k),repeat=2):
        yield ('dist',k,a,b),sumv(X(i,j) for i,j in product(R,repeat=2) if i%(6//k)==a and j%(6//k)==b)-k**3*sumv(X(a*k-i,b*k-i)+sumv(P(a*k-j,b*k-i) for j in range(i)) for i in range(k))

N=253
def sm(l):return sum(l,s.zeros(1,N))
def ext(x):return x.row_join(s.zeros(1,N-37))
def U(a,b,c):
 r=s.zeros(1,N)
 r[37+(a%6)*36+(b%6)*6+c%6]=1
 return r
def Y(a,b):return -X(1-b,1-a)
def prod(a,b,c):
 return U(a,b,c)+U(b,a,c)+U(b,c,a)+ext(Y(b,c)*int(a%6==b%6)+X(b,c)*int(a%6==c%6))
def allr():
 for a,v in rels(): yield a,ext(v)
 for a,b,c in product(R,repeat=3):
    yield ('rev',a,b,c),U(a,b,c)+U(1-c,1-b,1-a)
    yield ('fst',a,b,c),U(b,b+c,1-a)+U(a,a+b,a+b+c)+U(b,a+b,a+b+c)+U(b,b+c,a+b+c)
    yield ('pre',a,b,c),prod(a,b,c)+prod(1-a,b,c)
    yield ("psh",a,b,c),prod(c,a,1-b)+prod(c,a,a+b)+prod(c,b,a+b)
 for b,c in product(R,repeat=2):
    yield ('prz',b,c),sm(prod(a,b,c) for a in R)
    for k in [2,3]:
        for a in range(6//k):
            yield ('pdi',k,a,b,c),sm(prod(i,b,c) for i in R if i%(6//k)==a)-k*sm(prod(k*a-j,b,c) for j in range(k))
 vec=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
 for u in range(2):
    def c(i):return vec[i%6][u]
    yield ('h12',u),sm(ext(X(a,b)*(c(-b)-c(0))-Y(a,b)*c(b)) for a,b in product(R,repeat=2))
    yield ('h111',u),sm(U(a,b,d)*c(d) for a,b,d in product(R,repeat=3))+sm(ext(Z(a)*c(-a)) for a in R)

from functools import lru_cache
vec=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
# letters None=0, 0=1, +/-1 = zeta^+/-1.
def sub(r):return 0 if r is None else None if r==0 else -r
# transform word at 1-z to terms (integer, exponent scaled by p, coefficient word, coefficient endpoint, variable word)
@lru_cache(None)
def rev(w):
 if not w:return [(1,0,(),0,())]
 r,v=w[0],w[1:]
 T=[(1,0,w,0,())]
 for f,a,b,c,t in rev(v):
    if t or sub(r)!=None:T.append((f,a,b,c,(sub(r),)+t))
 if r!=None:
    if sub(r)!=None:T.append((-1,-r,v,r,(sub(r),)))
    T.append((1,-r,v,r,(0,)))
 return T
@lru_cache(None)
def ev(w,r):
 if not w:return [(1,0,())]
 if r is None:return []
 t=w[0]
 if t is None:return [(f,a,((i,k+1),)+u) for f,a,((i,k),*z) in ev(w[1:],r) for u in [tuple(z)]]
 return [(-f,(a+(r-t)*(i-(u[0][0] if u else 0)))%6,((i,1),)+u) for f,a,u in ev(w[1:],r) for i in R]
@lru_cache(None)
def basis(u,v):
 if len(u)<len(v) or (len(u)==len(v) and u and u[0][1]<v[0][1]):return basis(v,u)
 if len(u)==3:return U(*[i for i,j in reversed(u)])
 if len(u)==2:
    a,b=u[1][0],u[0][0]
    if v:return prod(v[0][0],a,b)
    return ext(X(a,b) if u[1][1]==1 else Y(a,b))
 if v:return ext(P(v[0][0],u[0][0]))
 return ext(Z(u[0][0]))
def ref(w,r):
 eq=[s.zeros(1,N),s.zeros(1,N)]
 for f,k,h,z,t in rev(w)+[(-1,0,w,sub(r),())]:
    for a,i,u in ev(h,z):
        for b,j,v in ev(t,r):
            for m,e in enumerate(vec[(k+i+j)%6]):
                if e:eq[m]+=a*b*f*e*basis(u,v)
 return eq

def targets():
 A=-13*B/6+T(2,2)+2*T(3,2)+(-2*T(1,2)+T(1,1)-T(2,1)-2*T(3,3)+3*T(2,3)-T(1,3))/2
 V=-7*B-T(1,2)+T(1,1)/2+T(1,6)-T(1,3)/2
 return -5*A+4*V-16*B/3
import flint as f
def keep(k):
 if k=='B':return True
 if k[0] in ('sh','P1','ps','pre','psh','rev','fst'):return True
 if k[0] in ('ps1','dist','pdi'):return k[1:3]==(2,0) and (k[0]!='dist' or k[3]==0)
 return k==('h12',0)
rows=[(k,v) for k,v in allr() if keep(k)]+[('reflection',ref((None,1,1),1)[0])]
q=ext(targets())
M=f.fmpq_mat([[f.fmpq(int(x.p),int(x.q)) for x in v] for a,v in rows+[('target',q)]]).transpose()
m,r=M.rref()
cert=[]
den=set()
for i in range(r):
 j=next(j for j in range(len(rows)+1) if m[i,j])
 assert j<len(rows)
 if m[i,len(rows)]:
    w=m[i,len(rows)]
    den.add(int(w.denominator))
    cert.append((j,w))
assert all(18%u==0 for u in den)
for i in range(N):assert sum(w*M[i,j] for j,w in cert)==M[i,len(rows)]
print('relations',len(rows),'coordinates',N,'rank',r,'nonzero multipliers',len(cert),'denominators',sorted(den))
for j,w in cert:print(j,rows[j][0],w)
