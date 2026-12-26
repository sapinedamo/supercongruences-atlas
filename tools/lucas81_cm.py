"""Exact CM and first-moment checks for Sun 2019 Nos. 85–98.
Run with Python 3 and SymPy. No external data or network access.
"""
from sympy import QQ, Poly, Symbol
from sympy.polys.rings import ring

# (A,B,index,base,degree of CM endomorphism)
CASES = {
    86:(1,-1,6,64,5), 87:(1,-1,12,-64,10),
    88:(1,-1,24,64,25), 89:(2,-1,3,-8,2),
    90:(2,-1,4,-64,6), 91:(2,-1,12,-64,22),
    92:(3,-1,6,64,13), 93:(5,-1,12,-64,58),
    94:(12,-1,6,64,37), 95:(10,1,4,-64,18),
    96:(5,8,4,-4096,7), 97:(16,1,3,-1,7),
}

def certificate(K,P,Q,n,target=None):
    U,V=target if target is not None else (n**2*P,-n**3*Q)
    # Reconstruct the degree-n quotient with scale squared -n.
    R,x = ring('x',K)
    m = 2*n
    h = [K.one,K.zero]
    dsq = [K.one,K.zero]
    sq = [K.one,K.zero]
    for j in range(2,m):
        # Coefficients with h[j] temporarily zero
        d = sum(((1-i)*(1-j+i)*h[i]*h[j-i] for i in range(1,j)),K.zero)
        s = sum((h[i]*h[j-i] for i in range(1,j)),K.zero)
        c = s+sum((sq[i]*h[j-i] for i in range(1,j)),K.zero)
        v = d+P*dsq[j-2]-c-U*h[j-2]
        if j>=3:
            v += Q*dsq[j-3]
        if j==3:
            v -= V
        v /= K(2*j+1)
        h.append(v)
        sq.append(s+2*v)
        dsq.append(d+2*(1-j)*v)
    rows = [[h[j-i] for i in range(1,n)]+[-h[j]] for j in range(n+1,m)]
    for i in range(n-1):
        j = next(j for j in range(i,n-1) if rows[j][i])
        rows[i],rows[j]=rows[j],rows[i]
        k=K.one/rows[i][i]
        rows[i] = [a*k for a in rows[i]]
        for j,r in enumerate(rows):
            if j!=i and r[i]:
                rows[j] = [a-r[i]*b for a,b in zip(r,rows[i])]
    b=[K.one]+[r[-1] for r in rows]
    B=sum((x**(n-1-i)*c for i,c in enumerate(b)),R.zero)
    N=sum((x**(n-i-j)*(c*h[j]) for i,c in enumerate(b)
           for j in range(n+1-i)),R.zero)
    assert N.gcd(B)==R.one
    assert (x**3+x*P+Q)*(N.diff(x)*B-N*B.diff(x))**2 == B*(
        N**3+N*B**2*U+B**3*V)
    if target is not None: return N,B
    return -b[1]

def run(i):
    a,b,r,base,n=CASES[i]
    X=Symbol('X')
    disc=a*a-4*b
    K=QQ.alg_field_from_poly(Poly(X**2-disc),'D')
    z=((K.unit+a)/K(2))**r*64/K(base)
    c=-z/(4*(1-z))
    P,Q=c-K.one/K(3), K(2)/K(27)-c/K(3)
    rho=certificate(K,P,Q,n)
    ell=-K.one/K(6)+rho/K(4*n)
    print(i,'D^2 =',disc, 'ell =', K.to_sympy(ell), flush=True)



def signature3():
    # Verify the partner maps, image of a marked point, and the CM line.
    X=Symbol('X')
    for d in (5,2):
        K=QQ.alg_field_from_poly(Poly(X**2-d),'D')
        t=(K.one+K.unit/K(1 if d==5 else 2))/K(2)
        def coeff(s):
            return s/K(54)-K.one/K(48), s**2/K(2916)-s/K(648)+K.one/K(864)
        P,Q=coeff(t)
        A,B=coeff(1-t)
        N,M=certificate(K,P,Q,d,(d**2*A,d**3*B))
        x=N.ring.gens[0]
        x0=K.one/K(12)
        value=N.evaluate(x,x0)/M.evaluate(x,x0)
        deriv=(N.diff(x)*M-M.diff(x)*N).evaluate(x,x0)/M.evaluate(x,x0)**2
        assert value==d*x0
        assert deriv*t/(1-t)/K.unit**3==K(-1 if d==5 else 1)
        N,M=certificate(K,P,Q,3,(9*A,-27*B))
        assert M==(x-x0)**2
        rho=certificate(K,P,Q,3*d)
        u=(3-4*t)/(12*(2*t-1))
        v=-K(3)/(2*t-1)
        print('85',d,'ell', K.to_sympy(u+v*rho/K(6*d)),flush=True)

def signature6():
    X=Symbol('X')
    K=QQ.alg_field_from_poly(Poly(X**4+60*X**2+1600),'D')
    u=K.unit
    a=(u+K(40)/u)/K(2)
    b=u-a
    assert a**2==K(5) and b**2==K(-35)
    alpha=(1+b)/K(2)
    z=(360+161*a)*1728/K(819200)
    P=-K.one/(48*(1-z))
    Q=-K.one/(864*(1-z))
    certificate(K,P,Q,9,(alpha**4*P,alpha**6*Q))
    print('98(ii) degree-nine CM verified',flush=True)

def check93():
    # The two primitive reduced forms of discriminant -232 are
    # (1,0,58) and (2,0,29). Compare the integer trace and norm.
    from math import isqrt,gcd
    from fractions import Fraction as F
    from decimal import Decimal,localcontext
    forms=[]
    for a in range(1,isqrt(232//3)+1):
        for b in range(-a,a+1):
            c,r=divmod(b*b+232,4*a)
            if not r and a<=c and gcd(gcd(a,b),c)==1 and (b>=0 or -a<b and a<c):
                forms.append((a,b,c))
    assert forms==[(1,0,58),(2,0,29)]
    def atan(q):
        return sum((F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(85)),F(0))
    scale=10**100
    pi=16*atan(5)-4*atan(239)
    root=F(isqrt(58*scale**2),scale)
    x=int(pi*root*scale)
    with localcontext() as ctx:
        ctx.prec=110
        qlo=F((-Decimal(x+10)/scale).exp())-F(1,scale)
        qhi=F((-Decimal(x-10)/scale).exp())+F(1,scale)
    assert 0<qlo<qhi<F(1,10**10)
    def bounds(l,u):
        # Positive coefficients through q^6 in q*j(q).
        coeff=[1,744,196884,21493760,864299970,20245856256,333202640600]
        lo=sum((v*l**i for i,v in enumerate(coeff)),F(0))/u
        hi=(sum((v*u**i for i,v in enumerate(coeff)),F(0))+10*(1000*u)**7)/l
        return lo,hi
    l,u=bounds(qlo,qhi)
    v,w=bounds(qlo**2,qhi**2)
    T=-384238402
    trace=64*(64*(T*T-2)-49*T+24)
    norm=4096*(17-4*T)**3
    assert trace-F(1,2)<l+v<=u+w<trace+F(1,2)
    assert norm-F(1,2)<l*v<=u*w<norm+F(1,2)
    print('93 class polynomial',trace,norm,flush=True)

if __name__=='__main__':
    check93()
    for i in (86,88,89,96,97,87,90,91,92,94,95):
        run(i)
    signature3()
    signature6()
