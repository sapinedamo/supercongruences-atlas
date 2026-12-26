"""Exact cover identities and independent finite checks for docs/R24_81.md.

Run with Python 3.10+ and SymPy, with assertions enabled.
"""
from math import comb
from fractions import Fraction as Fr
from sympy import primerange
from sympy import QQ, sqrt
from sympy.polys.rings import ring
K = QQ.algebraic_field(sqrt(2) + sqrt(3))
r = K.from_sympy(sqrt(2))
s = K.from_sympy(sqrt(3))
a = (r + r * s) / 2
b = (r * s - r) / 2
R, x = ring('x', K)
U = (x + 2) * (x + a)
B = (x ** 2 - b * b) * (x - r)
F = (x + 2) * (x ** 6 - 6 * x ** 4 + 9 * x ** 2 - 2)
c = U.evaluate(x, -r) / B.evaluate(x, -r)
d = U.evaluate(x, a) / B.evaluate(x, a)
t = (2 - r) / 4
P = t / 54 - K(1) / 48
Q = t * t / 2916 - t / 648 + K(1) / 864
P0 = c * d - (c + d) ** 2 / 3
Q0 = (c + d) * c * d / 3 - 2 * (c + d) ** 3 / 27
delta = Q * P0 / (P * Q0)
assert P == delta ** 2 * P0 and Q == delta ** 3 * Q0
print('c,d,delta', *[K.to_sympy(v) for v in [c, d, delta]])
A = U.diff(x) * B - U * B.diff(x)
num = A ** 2 * F
den = delta * B * U * (U - c * B) * (U - d * B)
L2 = num.exquo(den)
k = L2.get((4,))
l = L2.get((3,)) / (2 * k)
z = (L2.get((2,)) / k - l * l) / 2
L = x ** 2 + l * x + z
assert L2 == k * L ** 2
print('k,l,z,u,ku', *[K.to_sympy(v) for v in [k, l, z, z + 1, k * (z + 1)]])

def tr(P):
    return sum((P.evaluate(x, h) / L.evaluate(x, h) for h in [b, -b, r]), K.zero)
l1 = tr(x ** 2 + x - 1)
l3 = tr(R.one)
l2 = tr(x + 1)
print('tr1,tr3,tr2', *[K.to_sympy(v) for v in [l1, l3, l2]])
print('ratio', K.to_sympy(l1 * l3 / (k * k * (z + 1))))
assert k == 18 * (r + r * s) and l == K.one
assert z + 1 == (r * s - 3 * r) / 2
assert k * (z + 1) == -36 * s
assert l1 == (3 + s) / 2 and l3 == -r / 2 and (not l2)
assert l1 * l3 * 2592 == k * k * (z + 1)
assert delta == (-3 * r - 2 + r * s + 2 * s) / 12
assert B.gcd(U).degree() == 0
assert tr(x + 1) == K.zero


def reduced(q, modulus):
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def verify(p):
    h = (p-1)//2
    m = p**3
    e = 1 if p%3 == 1 else -1
    R24 = comb(h,p//24)*comb(h,5*p//24)
    row = p%24
    coeff = {1:7, 5:-7, 7:-7, 11:7, 13:-5, 17:5, 19:77, 23:-77}[row]
    vals = [Fr(comb(2*i,i)**2 * comb(3*i,i),216**i) for i in range(p)]
    S = reduced(sum(vals),m)
    K1 = reduced(sum(i*v for i,v in enumerate(vals)),m)
    T = reduced(sum(i*i*v for i,v in enumerate(vals)),p)
    C = reduced(sum(v/(i+1) for i,v in enumerate(vals)),m)
    C2 = reduced(sum(v/(i+1)**2 for i,v in enumerate(vals)),p*p)
    V = reduced(sum(v/(2*i-1) for i,v in enumerate(vals)),m)
    assert (8*C-coeff*R24)%p == 0
    assert (S+6*K1-e*p)%m == 0
    if row >= 13:
        A = {13:5,17:-5,19:-77,23:77}[row]
        r2 = 1 if p%8 in (1,7) else -1
        H4 = sum(comb(2*i,i)**2 * comb(4*i,2*i) * pow(2304,-i,m) for i in range(p))%m
        assert (72*T-A*R24)%p == 0
        assert (A*R24*S+7*p*p)%m == 0
        assert (A*R24*H4+r2*p*p)%m == 0
        assert (2*C2-13*C+(2+3*e)*p)%(p*p) == 0
        assert (18*V-4*C+3*e*p)%(p*p) == 0
        if p < 24:
            print("p, R24, T, cubic, quartic:",p,R24%p,T,S,H4)
    else:
        assert (S-(coeff//7)*R24)%p == 0
        L = next(4*a*x*x for a in [1,2] for x in range(1,p)
                 for y in range(1,p) if a*x*x+6//a*y*y == p)
        assert (8*C-7*L-2*(e-7)*p+8*p*p)%m == 0
        assert (16*C2-43*L-(2*e-102)*p)%(p*p) == 0
        assert (36*L*V+23*L*L-(46-4*e)*p*L-30*p*p)%m == 0


if __name__ == '__main__':
    primes = list(primerange(5, 252))
    for p in primes:
        verify(p)
    print("All checks passed for",len(primes),"primes through 251.")
