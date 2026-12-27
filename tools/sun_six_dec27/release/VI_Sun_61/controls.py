"""Independent checks of the raw cubic coefficient, its edges and all formal relations."""
from collections import defaultdict
import contextlib,io,math
with contextlib.redirect_stdout(io.StringIO()):
    from grid_cubic import *
def compute(p):
    B0=sum(pow(k,p-3,p*p) for k in range(1,p))//p%p
    v=[0]*253
    v[36]=B0
    prefix=[0]*6
    double=[[0]*6 for j in range(6)]
    for k in range(1,p):
        c=(k*p)%6
        z=pow(k,-1,p)
        for a in range(6):
            v[6*a+c]+=prefix[a]*z*z
            for b in range(6):
                v[37+36*a+6*b+c]+=double[a][b]*z
        for a in range(6):double[a][c]+=prefix[a]*z
        prefix[c]+=z
    for key,w in rows:
        assert sum(int(t.p)*pow(int(t.q),-1,p)*x for x,t in zip(v,w) if t)%p==0,(p,key)
    terms=[(j*x,j*y,sign*pow(j,-1,p)) for j in range(1,p) for x,y,sign in [(1,0,1),(0,1,1),(2,1,-1),(1,2,-1)]]
    D={(0,0):1}
    for _ in range(3):
        E=defaultdict(int)
        for (a,b),x in D.items():
            for i,j,t in terms:
                if a+i<=p and b+j<=p:E[a+i,b+j]+=x*t
        D=E
    aa=sum(v for (i,j),v in D.items() if max(i,j)==p)
    dd=sum(v for (i,j),v in D.items() if i==j and i%2==0)
    assert (5*aa-4*dd+32*B0)%p==0
    H=[0]
    for j in range(1,p):H.append((H[-1]+pow(j,-1,p))%p)
    def t(a,c):return sum((H[(c*j)%p-1]+pow(2*c*j,-1,p))*pow(j,-2,p) for j in range(1,a*p//6+1))
    A=-13*B0+6*t(2,2)+12*t(3,2)+3*(-2*t(1,2)+t(1,1)-t(2,1)-2*t(3,3)+3*t(2,3)-t(1,3))
    J=-42*B0-6*t(1,2)+3*t(1,1)+6*t(1,6)-3*t(1,3)
    assert (aa-A)%p==(dd-J)%p==0
    print(p,aa%p,dd%p,B0,(5*aa-4*dd+32*B0)%p)
print('p 6A 6D B defect')
for p in range(5,104,2):
    if all(p%u for u in range(2,math.isqrt(p)+1)):compute(p)
