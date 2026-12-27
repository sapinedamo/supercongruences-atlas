import sys
import height_certificate as hc
from fractions import Fraction as F
from sympy import primerange,bernoulli
from math import comb
def B(p):
 return int(bernoulli(p-3).p)*pow(int(bernoulli(p-3).q),-1,p)%p
def red(f,p):
 return int(f.numerator)*pow(int(f.denominator),-1,p)%p
z=0
for p,t,N in [(5,1,17),(7,1,15),(11,1,16),(13,1,13),(17,1,18),(19,1,13),(23,1,12),(5,5,11),(7,7,10),(11,11,5),(5,25,5)]:
 l=t*p;m=p*l; b=B(p)
 size=l*N+1
 P=[]
 for i in range(1,size):
  if i%p:
   k=pow(i,-1,m)
   P.extend([(i,0,k),(0,i,k)])
   if 2*i<size:P.extend([(i,2*i,-k),(2*i,i,-k)])
 R=[[0]*size for _ in range(size)]
 for a,c,v in P:
  for d,e,w in P:
   if a+d<size and c+e<size:R[a+d][c+e]+=v*w
 for i in range(N+1):
  for j in range(i,N+1):
   a=i*l;c=j*l
   r=5*(sum(R[a][:c+1])+sum(R[y][c] for y in range(a)))-4*sum(R[a-y][c-y] for y in range(1,a+1,2))
   r=r*pow(2,-1,m)%m
   assert r%l==0
   if i and j!=2*i:
    assert r//l==red(hc.beta(i,j),p)*b%p,(p,t,i,j,r,hc.beta(i,j))
   z+=1
print('beta',z)
w=0
for p in primerange(5,130):
 b=B(p)
 H=[0]
 for i in range(1,p): H.append(H[-1]+pow(i,-1,p))
 def h(u):return (H[u%p-1]+pow(2*u,-1,p))%p
 def J(u):return (2*h(u)-h(u*pow(2,-1,p)))%p
 e=(p-1)//2;d=p//3
 q=0
 for a in range(1,p):
  f=[(-1)**i*comb(p,i)*comb(p+a-i-1,a-i)%p**5 for i in range(a+1)]
  def s(t):return sum(f[i]*f[t-i] for i in range(max(t-a,0),min(a,t)+1))
  result=15*a*s(p-a)//p-4*sum(s(t) for t in range(p-a-1,-1,-2))
  C=15*(a>e)-5*(d<a<=e)-4*((a%2==0)-2*(a<=e)+((a<=d)and(a%2==0)))
  D=-20*h(a)+20*h(2*a) if a>e else -10*h(a)+20*h(2*a)-10*h(3*a) if a>d else 0
  E=-4*((-1)**a*J(a)+J(2*a)-J(p-a if a>e else 3*a-p)) if a>d else 0
  assert (result*a*a-p*p*C-p**3*(D+E))%p**4==0,(p,a)
  q+=(D+E)*pow(a,-2,p)
  w+=1
 assert (q-28*b)%p==0
print('squares',w)
