"""Exact independent checks for Sun 2019, No. 15 and the translation term.

Python 3.9 or later. No external packages. Run without -O.
"""

from fractions import Fraction
from math import comb, isqrt


def primes(bound):
    for p in range(3, bound+1, 2):
        if all(p % j for j in range(3, isqrt(p)+1, 2)):
            yield p


def check_difference(n):
    left = sum(Fraction((-1)**j * comb(n, j)**2+1, j) for j in range(1, n+1))
    right = sum(Fraction((-1)**j * comb(n, j), j) for j in range(1, n//2+1))
    assert left == right, ("difference", n)


def check(p):
    h = p//2
    p2, p3 = p*p, p**3
    H = sum(pow(k, -1, p) for k in range(1, h+1)) % p
    coeff = [0] + [(comb(h, k)**2 * pow(k, -1, p)) % p for k in range(1, h+1)]

    def L(x):
        return sum(c*pow(x, k, p) for k, c in enumerate(coeff)) % p

    assert (L(1)+2*H) % p == (2*L(2)-L(-1)+H) % p == 0, ("log", p)
    B = [comb(2*k, k) for k in range(p)]
    s1 = sum((2*k*k-4*k+1)*pow(8, k, p2)*pow(k*B[k], -2, p2)
             for k in range(1, h+1))
    q = (pow(2, p-1, p2)-1)//p
    sign = 1 if pow(2, h, p) == 1 else -1
    assert (s1-2+2*sign-5*sign*p*q) % p2 == 0, ("i", p)
    if p % 4 == 3:
        s2 = sum(b*b*(pow(-16, -k, p3)+pow(8, -k, p3)) for k, b in enumerate(B))
        assert s2 % p3 == 0, ("ii", p)
    if p % 3 == 1:
        s4 = sum(k*pow(B[k]//(k+1), 3, p3)*pow(16, -k, p3) for k in range(h+1))
        assert (s4-2*p+2) % p2 == 0, ("iv", p)
        y = next(j for j in range(1, isqrt(p//3)+1) if isqrt(p-3*j*j)**2 == p-3*j*j)
        assert (s4-2*p+2-2*p2*pow(y, -2, p3)) % p3 == 0, ("Liu", p)


def check_translation(p, n):
    # Compare central and translated coefficients separately. Evaluate
    # P_H(3) by the Delannoy expansion, without the translated formula.
    H = (p**(2*n)-1)//2
    mod = p**(n+2)
    q = (pow(2, p-1, p*p)-1)//p
    half = pow(2, -1, mod)
    A = comb(H, H//2)
    PH = sum(comb(H, j)*comb(H+j, j) for j in range(H+1))
    assert (A-(-p)**n*(1+p*q*half)) % mod == 0, ("central", p, n)
    assert (PH-A-(-p)**(n-1)*p*p*q*half) % mod == 0, ("shift", p, n)
    assert (PH-(-p)**n) % mod == 0, ("sum", p, n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in range(251):
        check_difference(n)
    for p, n in [(3, 1), (3, 2), (3, 3), (7, 1), (7, 2), (11, 1),
                 (19, 1), (23, 1), (31, 1), (43, 1)]:
        check_translation(p, n)
    print("Ten separate central coefficient and translation checks.")
    ps = list(primes(1000))
    for p in ps:
        check(p)
    print("Exact identity for 0 <= n <= 250.")
    print("Odd primes through 1000:", len(ps), "for (i) and log identities,",
          sum(p % 4 == 3 for p in ps), "for (ii),",
          sum(p % 3 == 1 for p in ps), "for (iv) and the additional digit.")
