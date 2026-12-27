"""Certificates in Q(sqrt(-q)) for the four sextic rows of the moments paper.
Use Python 3.10+, SymPy and optionally python-flint. Run without -O.
All identities are checked over the indicated exact number fields.
"""
from fractions import Fraction
from math import isqrt, factorial
from sympy import QQ, sqrt
from sympy.polys.rings import ring

def row(q, b, A, B, h, branches):
    m = (1+q)//4
    L = QQ.algebraic_field(sqrt(-q))
    R,x = ring('x',L)
    a = (L.one+L.from_sympy(sqrt(-q)))/2
    v = L(1)-L(1728)/b
    P, Q = -(L(1)/48)/v, (L(1)/864)/v
    assert a*a-a+m == L.zero
    H = R.one
    for j in range(2, 2*m):
        residual = (1+P*x**2+Q*x**3)*(H-x*H.diff(x))**2-H**3-a**4*P*x**2*H-a**6*Q*x**3
        H += x**j*(residual.get((j,),L.zero)/(2*j+1))
    rows = [[H.get((j-i,),L.zero) for i in range(1,m)]+[-H.get((j,),L.zero)]
            for j in range(m+1,2*m)]
    for i in range(m-1):
        u = next(k for k in range(i,m-1) if rows[k][i])
        rows[i], rows[u] = rows[u], rows[i]
        rows[i] = [e/rows[i][i] for e in rows[i]]
        for k in range(m-1):
            if k != i:
                rows[k] = [e-rows[k][i]*w for e,w in zip(rows[k],rows[i])]
    denom = 1+sum(rr[-1]*x**(i+1) for i,rr in enumerate(rows))
    product = denom*H
    U = sum(product.get((j,),L.zero)*x**(m-j) for j in range(m+1))
    V = sum(denom.get((j,),L.zero)*x**(m-1-j) for j in range(m))
    assert U.degree() == m and V.degree() == m-1
    assert U.gcd(V).degree() == 0
    assert (x**3+P*x+Q)*(U.diff(x)*V-U*V.diff(x))**2 == V*(U**3+a**4*P*U*V**2+a**6*Q*V**3)
    rho = -rows[0][-1]
    assert -L(1)/12-rho/(a*a-m) == -L(B)/(2*A)
    square = Fraction(-q,h)*(1-Fraction(1728,b))
    root = Fraction(isqrt(square.numerator),isqrt(square.denominator))
    assert root**2 == square
    print('q',q,'degree',m,'square root',root,'ell', Fraction(-B,2*A),flush=True)
    for p in branches:
        assert pow(p,q//2,q)==q-1 and (b-1728)%p==0
        M = p**3
        terms = [(factorial(6*k)//(factorial(3*k)*factorial(k)**3))*pow(b,-k,M)%M for k in range(p)]
        S = sum(terms)%M
        V0 = sum(
            Fraction(factorial(6*k)//(factorial(3*k)*factorial(k)**3),b**k*(2*k-1))
            for k in range(p))
        V = V0.numerator*pow(V0.denominator,-1,M)%M
        K = sum(k*c for k,c in enumerate(terms))%M
        psi = (pow(h,p//2,p)+1)%p-1
        assert S%(p*p)==0 and (A*K+B*S-B*psi*p)%M==0
        z = Fraction(1728,b)
        delta = Fraction(5,18)*z-2*(1-z)*Fraction(B,A)**2
        assert ((S*V)*delta.denominator-p*p*delta.numerator)%M == 0
        print(' p',p,'unsigned S, K, V, product',S,K,V,S*V%M,flush=True)
for data in [(19,-96**3,342,25,-6,()),(43,-960**3,5418,263,-15,(7,)),
             (67,-5280**3,261702,10177,-330,(7,31)),
             (163,-640320**3,545140134,13591409,-10005,(7,11,19,127))]:
    row(*data)
