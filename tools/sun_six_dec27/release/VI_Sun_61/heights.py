"""Direct exact-integer check of the Bernoulli correction at prime powers."""
from math import isqrt,comb
import sys
limit=int(sys.argv[1]) if len(sys.argv)>1 else 150000
markers=set()
pairs=[]
for p in range(5,isqrt(limit)+1):
    if any(p%j==0 for j in range(2,isqrt(p)+1)):continue
    b=sum(pow(j,p-3,p*p) for j in range(1,p))//p%p
    r=2
    while p**r<=limit:
        pairs.append((p,r,p**r,b))
        markers.update([p**r,p**(r-1)])
        r+=1
x,y=0,1
total=0;prefix={}
for n in range(1,max(markers)+1):
    z,u=divmod((10*n*n-10*n+3)*y-9*(n-1)**2*x,n*n)
    assert u==0
    x,y=y,z
    G,u=divmod(5*y-9*x,6)
    assert u==0
    if n<=101:
        k=n-1
        assert G==sum(comb(k,j)**2*(6*j+1)*comb(2*j,j)//(j+1) for j in range(n))
    total+=G
    if n in markers:prefix[n]=total
print('p,height,length,normalized_residue')
for p,r,h,b in pairs:
    L=prefix[h]-prefix[h//p]
    v,u=divmod(L,h**3)
    assert not u and (3*v+4*b)%p==0
    print(p,r,h,v%p,sep=',')
