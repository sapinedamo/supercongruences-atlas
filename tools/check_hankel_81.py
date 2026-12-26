"""Sun 80 and 81. Direct fraction-free determinant checks, Python 3."""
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
def g(j):return f(3*j)//f(j)**3
def inv(x,m):return pow(x,-1,m)
if __name__=='__main__':
    h,a,w=[],[],[]
    for n in range(86):
        t=[C(n,k)**2*C(2*k,k)//(k+1) for k in range(n+1)]
        h.append(sum(t))
        a.append(sum(k*v for k,v in enumerate(t)))
        w.append(sum(C(n,3*j)*(-1)**j*3**(n-3*j)*g(j) for j in range(n//3+1)))
    for n in range(43):
        H,W=det(h,n+1),det(w,n+1)
        assert H>0 and H%8 in (1,3,5)
        if n%3==1:assert not W
        else:
            k,r=divmod((-1)**((n+1)//3)*W,6**n)
            assert not r and k>0 and k%2
    for p in [5,7,11,13,17,19,23,29,31,37,41,43]:
        m=p*p
        assert not det(a,p)%m
        s=(-1)**(p//2)
        if p%3==1:
            def rep(N,d):
                return next(x for x in range(-N,N) if x%3==1 and any(
                    x*x+d*y*y==N for y in range(1,N)))
            x=rep(p,3)
            rhs=s*(2*x-p*inv(2*x,m))
            u=rep(4*p,27)
            assert (det(w,p)-s*(p*inv(u,m)-u))%m==0
        else:rhs=-s*3*p*inv(C((p+1)//2,(p+1)//6),m)
        assert (det(h,p)-rhs)%m==0
    print("Hankel checks passed through order 43")
