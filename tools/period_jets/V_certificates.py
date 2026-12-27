"""Exact CM and first-moment checks for Sun 2019 Nos. 85–97.
Run with Python 3 with python-flint and SymPy. No external data or network access.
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
    # Solve over the rationals in basis (1,D). D^2 is integral.
    from flint import fmpq_mat
    def split(v):
        return (list(reversed(v.to_list()))+[0,0])[:2]
    d=split(K.unit**2)[0]
    mat=[]
    for row in rows:
        splits=[split(v) for v in row]
        mat.append([w for a,y in splits for w in [a,d*y]])
        mat.append([w for a,y in splits for w in [y,a]])
    A=fmpq_mat([row[:-2] for row in mat])
    L=fmpq_mat([[row[-2]] for row in mat])
    Qsol=A.solve(L)
    assert A*Qsol==L and A.rank()==2*n-2
    b=[K.one]+[K(Qsol[2*i,0])+K.unit*K(Qsol[2*i+1,0]) for i in range(n-1)]
    B=sum((x**(n-1-i)*c for i,c in enumerate(b)),R.zero)
    N=sum((x**(n-i-j)*(c*h[j]) for i,c in enumerate(b)
           for j in range(n+1-i)),R.zero)
    # The full-rank linear system for the Padé approximant rules out a common
    # factor: cancellation would allow multiplication by any linear unit.
    assert N.degree()==n and B.degree()==n-1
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
    expected={86:(-1,8,-1,40),87:(-1,8,-1,30),88:(-1,8,-1,24),
        89:(-1,7,-1,56),90:(-1,8,-1,48),91:(-1,8,-17,528),
        92:(-1,8,-7,312),93:(-1,8,-37,1914),94:(-1,8,-101,12432),
        95:(-1,8,-1,112),96:(-1,8,-1,168),97:(-8,57,-2,399)}
    u,v,w,h=expected[i]
    assert ell==K(u)/K(v)+K.unit*w/K(h)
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
        assert u+v*rho/K(6*d)==(K(-2)/K(15) if d==5 else K(-1)/K(12))
        print('85',d,'ell', K.to_sympy(u+v*rho/K(6*d)),flush=True)

if __name__=="__main__":
    for row in CASES: run(row)
    signature3()
