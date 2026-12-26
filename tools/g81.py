"""Finite checks for the G families in G_81.md. Uses only Python integers."""
from math import comb, isqrt

def primes(n):
    return [p for p in range(3,n+1,2)
            if all(p%j for j in range(2,isqrt(p)+1))]

def sequence(d,B,n):
    G=[1,B-B*(d-1)//(d*d)]
    for k in range(1,n):
        u=(2*B*k*(k+1)+G[1])*G[k]-B*B*k*k*G[k-1]
        t,r=divmod(u,(k+1)**2)
        assert not r
        G.append(t)
    return G

def midpoint():
    G=sequence(2,16,129)
    E=[1]
    for j in range(1,130):
        E.append(-sum(comb(2*j,2*k)*E[k] for k in range(j)))
    count=0
    for p in primes(257):
        if p==3:continue
        m=(p-1)//2
        t=comb(m,m//2)**2
        err=6*G[m]-2**(p-1)*t*(6-p*p*E[(p-3)//2]) if p%4==1 else 3*t*G[m]-p*p
        assert err%p**3==0,(p,G[m],err)
        count+=1
    print('AT-005',count)

def run(d,B,disc):
    G=sequence(d,B,2200)
    counts=[0,0,0]
    for p in primes(43):
        inert=pow(-disc,(p-1)//2,p)==p-1
        if not inert and p!=disc:
            x=next(x for x in range(1,isqrt(p)+1)
                    if (p-x*x)%disc==0 and isqrt((p-x*x)//disc)**2==(p-x*x)//disc)
            T=(4*x*x-2*p)*((-1)**((p-1)//2) if d==3 else 1)
        for m in (1,2,3,5,p):
            for r in range(1,9):
                n=m*p**r
                if n<len(G):
                    assert (G[n]-G[n//p])%p**(2*r)==0,(d,p,m,r,'dilation')
                    counts[0]+=1
                if n>=2*len(G) or m%2==0 or r<2 or p==disc:continue
                a,b,c=[G[(n//p**i-1)//2] for i in range(3)]
                if inert:
                    assert (a-p*p*c)%p**(2*r-1)==0,(d,p,m,r,'inert')
                    counts[1]+=1
                else:
                    assert (a-T*b+p*p*c)%p**r==0,(d,p,m,r,'split')
                    counts[2]+=1
    print(d,'AT-058, AT-059, AT-060',counts)

if __name__=='__main__':
    midpoint()
    for args in [(3,27,3),(4,64,2),(6,432,4)]:
        run(*args)
