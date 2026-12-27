"""Direct integer checks of the two Catalan Hankel determinants. Python 3.11, no -O."""
from math import comb as C, factorial as f
def det(v,n):
    a=[v[i:i+n] for i in range(n)]
    d=1
    sign=1
    for k in range(n-1):
        if not a[k][k]:
            i=next((i for i in range(k+1,n) if a[i][k]),None)
            if i is None:return 0
            a[i],a[k]=a[k],a[i]
            sign=-sign
        for i in range(k+1,n):
            for j in range(k+1,n):
                a[i][j],r=divmod(a[i][j]*a[k][k]-a[i][k]*a[k][j],d)
                assert not r
        d=a[k][k]
    return sign*a[-1][-1]
from math import isqrt
def test(p,b,h,a):
    m=p*p
    z=(-1)**(p//2)
    assert det(a,p)%m==0
    H=det(h,p)
    assert all(k%p==0 for k in b[p:2*p])
    assert (z*H-b[p-1])%p==0
    if p%3==2:
        l=C((p+1)//2,(p+1)//6)
        assert b[p-1]%p==0 and b[p-2]%p!=0
        assert (b[2*p-1]*l-9*p)%m==0
        assert (2*b[2*p-2]*l+3*p)%m==0
        assert (H*l+z*3*p)%m==0
        return 0
    x,=set(x for x in range(-isqrt(p),isqrt(p)+1) if x%3==1
           and any(x*x+3*y*y==p for y in range(1,isqrt(p)+1)))
    assert b[2*p-1]%m==0
    assert (b[p-1]-2*x)%p==0
    v=[(b[i]-b[i+1]*pow(6,-1,m))%m for i in range(2*p-1)]
    d=[pow(v[p-1],-1,p)]
    for i in range(1,p):
        d.append(-d[0]*sum(d[i-j]*v[p-1-j] for j in range(1,i+1))%p)
    left=sum(i*d[i]*(v[p-1+i]//p) for i in range(1,p))
    assert (left-(pow(2*x,p-1,m)-1)//p-pow(4*x*x,-1,p))%p==0
    assert (H-z*(2*x-p*pow(2*x,-1,m)))%m==0
    return 1
if __name__=='__main__':
    N=103
    h=[];a=[];b=[]
    for i in range(2*N):
        row=[C(i,j)**2*C(2*j,j)//(j+1) for j in range(i+1)]
        h.append(sum(row));a.append(sum(j*t for j,t in enumerate(row)))
        b.append(sum(C(i,j)*(-3)**(i-j)*(a[j]+h[j]) for j in range(i+1)))
        if i: assert b[i]==6*sum(C(i-1,j)*(-3)**(i-1-j)*a[j] for j in range(i))
    for n in range(60):
        H=det(h,n+1)
        assert H>0 and H%8 in (1,3,5) and (H%8==3)==(n%4==1)
    ps=[p for p in range(5,N+1,2) if all(p%d!=0 for d in range(2,isqrt(p)+1))]
    k=sum(test(p,b,h,a) for p in ps)
    print(dict(orders=60,primes=len(ps),last=ps[-1],split=k,inert=len(ps)-k))

