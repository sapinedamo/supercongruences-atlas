"""The weighted tests use the original convolution. Run with Python 3.10+."""
from math import comb,isqrt
def leg(n,w,p):
    # P_n(X)=X^(n%2) P*(X^2), returned as (coefficient,w power parity)
    if n==0:return 1
    a,b=1,1
    for d in range(1,n):
        a,b=b,((2*d+1)*(w if d%2 else 1)*b-d*a)*pow(d+1,-1,p)%p
    return b
def direct(p,x,m):
    q=p*p
    B=[comb(2*i,i)%q for i in range(p)]
    A=[b*b%q for b in B]
    D=[b*pow(x,i,q)%q for i,b in enumerate(B)]
    S=sum(b*pow(m,-i,q)*sum(v*w for v,w in zip(A,D[i::-1])) for i,b in enumerate(B))%q
    if p<=107:
        h=p//2
        U=64*pow(m,-1,q)%q
        V=16*x*pow(m,-1,q)%q
        def plusminus(j):
            return sum((-1)**i*comb(h,i)*comb(h+i,i)*pow(U,i,q)*sum(
                pow(V,k,q)*(-1)**(k+(0 if j else i))*comb(h,k+(0 if j else i))*comb(h+k+(i if j else 0),h)
                for k in range(h+1)) for i in range(h+1))
        assert (plusminus(True)+plusminus(False)-2*S)%q==0
    return S
N=[0]*6
for p in range(5,998,2):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    h=p//2
    s=direct(p,-2,96)
    z=pow(4*pow(3,-1,p),h,p)*leg(h,0,p)*leg(h,3*pow(4,-1,p),p)*(0 if h%2 else 1)
    assert (s-z)%p==0
    N[0]+=1
    if p%12==7: assert s%p==0;N[1]+=1
    if p%6==5: assert s==0;N[2]+=1
    if p==7:continue
    t=direct(p,pow(2,-1,p*p),14)
    z=pow(3*pow(7,-1,p),h,p)*leg(h,-63,p)*leg(h,-7*pow(9,-1,p),p)*(-7 if h%2 else 1)
    assert (t-z)%p==0,(p,t,z%p)
    N[3]+=1
    if p%7 in (3,5,6):assert t==0;N[4]+=1
    if p%4==3 or p%3==2:assert s%p==0;N[5]+=1
print("first, mod 12, inert mod 3, second, inert mod 7, first zero classes",N)
