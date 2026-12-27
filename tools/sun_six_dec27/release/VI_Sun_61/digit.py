"""Check the coefficient formulas for (4.12) by an independent square.
Run python3 digit.py with assertions enabled."""
from math import comb,isqrt
from six import rel,ext,goal,N,R
from itertools import product
relations=[[(i,int(x.p),int(x.q)) for i,x in enumerate(v) if x] for a,v in rel()]
relations.append([(i,int(x.p),int(x.q)) for i,x in enumerate(ext(goal())) if x])
n=terms=count=0
for p in range(5,998,2):
    if any(p%i==0 for i in range(2,isqrt(p)+1)):continue
    n+=1
    H=[0]
    for i in range(1,p):H.append((H[-1]+pow(i,-1,p))%p)
    def h(j):return H[j%p-1]+pow(2*j,-1,p)
    def J(j):return (2*h(j)-h(j*((p+1)//2)))%p
    B=sum(pow(i,p-3,p*p) for i in range(1,p))//p%p
    C2=C3=0
    for m in range(1,p):
        s=1 if m>p//2 else 2 if m>p//3 else 3
        x=(15*(s==1)-5*(s==2)-4*((1-m%2)-2*(s>=2)+(1-m%2)*(s==3)))*pow(m,-2,p*p)
        u=p-m if s==1 else 3*m-p
        a=-20*h(m)+20*h(2*m) if s==1 else -10*h(m)+20*h(2*m)-10*h(3*m)
        b=-4*((-1)**m*J(m)+J(2*m)-J(u)) if s!=3 else 0
        y=(a+b)*pow(m,-2,p) if s!=3 else 0
        C2+=x;C3+=y
        if p<=101:
            F=[(-1)**j*comb(p,j)*comb(p+m-j-1,m-j) for j in range(m+1)]
            C=[sum(F[j]*F[k-j] for j in range(max(0,k-m),min(k,m)+1)) for k in range(2*m+1)]
            weight=15*m*(C[p-m] if p-m<=2*m else 0)//p-4*sum(C[k] for k in range(p-m-1,-1,-2) if k<=2*m)
            assert (weight-p*p*x-p**3*y)%p**4==0
            terms+=1
    assert (C2+16*p*B)%(p*p)==0 and (C3-28*B)%p==0
    if p<=101:
        G=sum(comb(k,j)**2*(6*j+1)*comb(2*j,j)//(j+1) for k in range(1,p) for j in range(k+1))
        assert (6*G+8*p**3*B)%p**4==0
        L=[0]*6; z=[[0]*6 for _ in R];w=[0]*N;w[36]=B
        for i in range(1,p):
            a=(p*i)%6
            for j,k in product(R,repeat=2):w[37+j*36+k*6+a]=(w[37+j*36+k*6+a]+z[j][k]*pow(i,-1,p))%p
            for j in R:
                w[j*6+a]=(w[j*6+a]+L[j]*pow(i,-2,p))%p
                z[j][a]=(z[j][a]+L[j]*pow(i,-1,p))%p
            L[a]=(L[a]+pow(i,-1,p))%p
        for v in relations:assert sum(a*pow(b,-1,p)*w[i] for i,a,b in v)%p==0
        count+=1
print(n,'prime pairs of coefficient totals;',terms,'single interior terms;',count,'direct Catalan sums and sets of 990 colour relations plus target.')

