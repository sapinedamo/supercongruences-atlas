"""Test the character transform by a direct recurrence independent of the proof."""
from math import isqrt,comb
def test(p):
    h,b=p//2,p//4
    x=-pow(4,-1,p)%p
    c,d,e=1,1,0
    zs=[-pow(2,-1,p)%p,pow(8,-1,p)]
    sums=[0,0]
    r=[0]*(h+1)
    a=1
    t=[1,1]
    for n in range(h+1):
        for i,z in enumerate(zs):
            sums[i]=(sums[i]+c*t[i]*d*d)%p
            t[i]=t[i]*z%p
        r[n]=a*a%p
        inv=pow(n+1,-1,p)
        a=a*(h-n)*inv%p
        c=c*(2*n+1)*pow(2,-1,p)*inv%p
        d,e=(((2*x+1)*d+n*e)*inv)%p,d
    def R(y):
        if y==p-1:return pow(-2,h,p)
        v=0
        z=2*y*pow(y+1,-1,p)%p
        for u in r[::-1]:v=(v*z+u)%p
        return v*pow(1+y,h,p)%p
    rs=[R(y) for y in range(p)]
    for i,z in enumerate(zs):
        def moment(j):
            return 0 if j%2 else (-1)**(j//2)*comb(h,j//2)%p
        # Average by even degrees in the affine binomial.
        A=1+2*z
        if i==0: assert not A%p
        if A%p:
            def P(x):
                return sum((-1)**j*comb(b,j)*comb(b+j,j)*pow((1-x)*pow(2,-1,p),j,p) for j in range(b+1))%p
            assert sums[i]==(-1)**b*pow(A,h,p)*P(0)*P(24*pow(25,-1,p)%p)%p
        if not A%p or p<=107:
            affine=0
            for k in range(b+1):
                if not A%p and 2*k!=h: continue
                inner=sum(comb(2*k,2*j)*moment(2*j)*moment(2*k-2*j)*pow(1-z,2*j,p)*pow(z,2*k-2*j,p) for j in range(k+1))
                affine+=comb(h,2*k)*pow(A,h-2*k,p)*inner
            assert sums[i]==(-1)**b*affine%p
        if z==1:
            assert p==7 and not sums[i]
            continue
        a=(1+z)*pow(1-z,-1,p)%p
        w=[pow((y-1)*(y-a),h,p)*rs[y]%p for y in range(p)]
        assert (sums[i]-(-1)**(b+1)*pow(1-z,h,p)*sum(w))%p==0
        if not i:
            for y in range(p):
                if (3*y-1)%p:
                    m=(1+y)*pow(3*y-1,-1,p)%p
                    assert (w[m]-(-1)**h*w[y])%p==0
            if p%4==3:assert not sums[i]
        elif p%8 in (5,7):assert not sums[i]
assert (-pow(2,-1,3))%3==1
assert sum(comb(2,k)*sum(comb(k,j)*comb(2,j)*2**j for j in range(k+1)) for k in range(3))%3==0
assert sum(comb(2*k,k)*sum(comb(k,j)*comb(2,j)*2**j for j in range(k+1))**2 for k in range(3))%3==0
ps=[p for p in range(5,998,2) if all(p%i for i in range(2,isqrt(p)+1))]
for p in ps:test(p)
print(len(ps),sum(p%4==3 for p in ps),sum(p%8 in (5,7) for p in ps),"all checks passed")
