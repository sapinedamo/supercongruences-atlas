"""Exact integer checks for Square sums of central binomial transforms."""
from math import comb

def rows():
 for p in (5,7):
  for d in (3,pow(3,-1,p*p)):
   b=(1+d)*pow(2,-1,p*p)%(p*p);c=(d-1)*pow(4,-1,p*p)%(p*p)
   A=[1];P=[]
   for j in range(2*p):
    P.append({i-j:x for i,x in enumerate(A)})
    A=[(c*u+b*v+c*w)%(p*p) for u,v,w in zip(A+[0,0],[0]+A+[0],[0,0]+A)]
   def at(n,i,j):return P[n].get(i,0)*P[n].get(j,0)
   def G(i,j):return sum(k*at(k-1,i,j) for k in range(1,p))
   def T(i,j):
    z=sum((k+p)*at(k+p-1,i,j)for k in range(p))-sum(G(i-a*p,j-l*p)*at(1,a,l)for a in (-1,0,1) for l in (-1,0,1))
    assert z%p==0
    return z//p
   def row(fn):
    return [fn(0,0)%p,4*fn(1,0)%p,4*fn(1,1)%p]
   A,B=row(G),row(T)
   det=(A[1]*B[2]-A[2]*B[1])%p
   assert det
   print(p,"3" if d==3 else "1/3",A,B,det)

def verify(p):
    q=p*p
    chi=(-1)**(p//2)
    eta=pow(3,p//2,p)
    A=[]
    for x,catalan,weighted in [(2,4*chi-6*eta+3,3*p*eta*pow(4,-1,q)-chi),
                                (-6,4*chi+2*eta-5,-p*eta*pow(4,-1,q))]:
        b=[comb(2*j,j)*pow(x,-j,q)%q for j in range(p)]
        c=[(comb(2*j,j)//(j+1))*pow(x,-j,q)%q for j in range(p)]
        u=[sum(comb(k,j)*b[j] for j in range(k+1))%q for k in range(p)]
        v=[sum(comb(k,j)*c[j] for j in range(k+1))%q for k in range(p)]
        assert (sum(z*z for z in u)-chi)%q==0
        assert (sum(k*z*z for k,z in enumerate(u))-weighted)%q==0
        assert (sum(z*z for z in v)-catalan)%p==0
        A.append(u)
    assert (sum(a*b for a,b in zip(*A))-eta)%p==0

def depth(p,r,m,base):
    N=p**r*m
    # Integer-scaled recurrence for base^k U_k.
    a,b=1,base+2
    q=p**(2*r)
    S=0
    for k in range(N):
        if k==N//p:
            prior=S
        S=(S+(a*pow(base,-k,q))**2)%q
        v=(2*k+3)*(base+2)*b-(k+1)*base*(base+4)*a
        assert v%(k+2)==0
        a,b=b,v//(k+2)
    assert (S-(-1)**(p//2)*prior)%q==0

if __name__=="__main__":
    rows()
    primes=[p for p in range(5,102) if all(p%k for k in range(2,p))]
    for p in primes:
        verify(p)
    tests=0
    for p in primes:
        for r in range(1,5):
            for m in range(1,10):
                if m%p and p**r*m<=3000:
                    for base in [2,-6]:
                        depth(p,r,m,base)
                        tests+=1
    print("PASS",len(primes),"primes for all seven displays,",tests,"prime-power tests")
