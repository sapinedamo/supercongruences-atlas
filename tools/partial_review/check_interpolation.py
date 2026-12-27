#!/usr/bin/env python3
"""Exact tests for Appendix A of Two cyclic binomial congruences and Sun's two-thirds truncation.

Python 3.10+ and SymPy. Run without optimization.
"""
from fractions import Fraction as F
from math import comb, prod
import sympy as sp


def certificate():
    i, t = sp.symbols("i t")
    P = (5*i+1)*(2*i+1) + t*(16*i+6*t+7)
    Q = (36*i**3 + (252*t+108)*i**2 + (540*t**2+432*t+79)*i
         + 324*t**3+324*t**2+75*t-1)
    f = P/(2*i+1)
    R = -2*i*Q / (9*(-2*i+2*t+1)*(i+3*t+1)*(i+3*t+2))
    U = ((2*i+6*t+1)*(2*i+6*t+3)*(2*i+6*t+5)*(3*i+3*t+1)*(3*i+3*t+2)
         / (144*(-2*i+2*t+1)*(i+t+1)*(i+3*t+1)*(i+3*t+2)*(i+3*t+3)))
    D = ((-2*i+2*t-1)*(2*i+6*t+1)*(3*i+3*t+1)*(3*i+3*t+2)
         / (32*(i+1)*(2*i+1)*(i+t+1)*(i+3*t+1)))
    assert sp.cancel(U*f.subs(t,t+1)-f-D*R.subs(i,i+1)+R) == 0
    assert sp.cancel(U.subs(i,i+1)*D-U*D.subs(t,t+1)) == 0
    assert sp.cancel(U.subs(i,0)-(t+sp.Rational(1,6))*(t+sp.Rational(5,6))/(4*(1+t)**2)) == 0
    assert sp.cancel(U.subs(i,-sp.S.Half)-t*(3*t+1)*(3*t+2)*(6*t-1)
                     /(9*(t+1)*(2*t+1)**2*(6*t+5))) == 0
    print("Symbolic certificate, compatibility and both initial factors passed.")


def rf(x, n):
    return prod(x + k for k in range(n))


def W(t, p):
    term, value = F(1), F(0)
    for i in range(p):
        value += term*((5*i+1)*(2*i+1)+t*(16*i+6*t+7))/(2*i+1)
        if i == p-1:
            break
        term *= (F(1,32)*(-2*i+2*t-1)*(2*i+6*t+1)*(3*i+3*t+1)*(3*i+3*t+2)
                 / ((i+1)*(2*i+1)*(i+t+1)*(i+3*t+1)))
    return value


def shifted(t,h):
    term, value = F(1), F(0)
    for j in range(1,h+1):
        y = j-F(1,2)
        factor = (F(-9,16)*(t+j-F(7,6))*(t+j-F(5,6))
                  / (y*(t+y)*(3*t+y)))
        if j > 1:
            factor *= (j-1-t)*(j-1+3*t)/(j-1)
        term *= factor
        value += term*((5*y+1) + t*(16*y+6*t+7)/(2*y+1))
    return value


def residue(v, m):
    return v.numerator * pow(v.denominator,-1,m) % m


def checks(p):
    h,l=p//2,p//3
    eta=1 if p%3 == 1 else -1
    A=sum((5*k+1)*F(comb(2*k,k)**2*comb(3*k,k),(-192)**k) for k in range(p))
    assert A == W(F(0),p)
    assert W(F(-p,6),p)==0
    assert W(F(p,2),p)==(6*4**h*rf(F(3,2),h)**2/(rf(F(2,3),h)*rf(F(4,3),h)))
    for r in (p,2*p):
        assert W(F(-r,3),p)==(-4*rf(F(1,2),r)
             /(3**r*rf(F(r%3,3),r//3)*rf(F(2*r%3,3),2*r//3)))
    assert 1-F(p,p+1)*shifted(F(-p,6),h)==(
        F((-1)**(h-l),12**h)*prod((1-F(p,i))/(1-F(p,3*i)) for i in range(1,h+1)))
    S=shifted(F(0),h)
    a,b=(2**(p-1)-1)//p,(3**(p-1)-1)//p
    d=2*a-3*b
    L=sum(F(1,i*i) for i in range(1,l+1))
    assert residue(6*S+d,p)==0
    assert residue(A-eta*p-F(eta*p**3,3)*(2*a*a-3*b*b-2*(6*S+d)/p), p**4)==0
    # Separate numerical evidence, not a proof of the last evaluation.
    assert residue(6*S+d-p*(a*a-F(3,2)*b*b-F(5,6)*L), p*p)==0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O or -OO")
    print("SymPy", sp.__version__)
    certificate()
    for p, expected in [(5,620), (7,1379)]:
        eta = 1 if p == 7 else -1
        L = sum(F(1,i*i) for i in range(1,p//3+1))
        assert residue(W(F(0),p),p**4) == expected
        assert residue(eta*(p+F(5,9)*p**3*L),p**4) == expected
    print("Prime-case residues at 5 and 7: 620 and 1379.")
    tested=list(sp.primerange(11,252))
    for p in tested:
        checks(p)
    print("All four nodes, shifted product, first digit and reduction passed",
          "at",len(tested),"primes from 11 to 251.")
    print("Open congruence passed the same finite sample.")

