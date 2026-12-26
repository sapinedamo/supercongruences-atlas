"""Exact checks for the two partial results on Sun 17. Python 3.9+."""

from fractions import Fraction as F
from math import comb, isqrt, prod


def mul(f, g):
    out = [0]*(len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i+j] += a*b
    return out


def pell():
    # Coefficients are in ascending degree.
    a = [43, 0, -33, 44, 45, 12, 1]
    b = [-11, 22, 30, 10, 1]
    D = [1, 4, -6, 4, 1]
    assert [x-y for x, y in zip(mul(a, a), mul(D, mul(b, b)))] == [1728]+[0]*12
    assert [i*a[i] for i in range(1, 7)] == [0]+[6*x for x in b]


def coeff(k):
    return F(comb(4*k, 2*k)*comb(2*k, k), 48**k)


def residue(a, p):
    return a.numerator*pow(a.denominator, -1, p) % p


def reflect(p):
    chi = 1 if p % 3 == 1 else -1
    terms = [F(p*p, k*(2*k-1))/coeff(k) for k in range(1, p)]
    assert sum(residue(t, p) for t in terms) % p == 4*chi % p, ("reciprocal", p)
    if p <= 43:
        ap = coeff(p)
        for j in range(1, p):
            num = prod((1-F(4*p, 4*r+1))*(1-F(4*p, 4*r+3)) for r in range(j))
            den = (1-F(p, j))*(1-F(2*p, 2*j+1))*prod(
                (1-F(p, r))**2 for r in range(1, j))
            t = F(2*j, 2*j+1)*coeff(j)
            assert terms[p-j-1] == t*num/(2*ap*den), ("reflection", p, j)


def blocks(p, limit):
    chi = 1 if p % 3 == 1 else -1
    high = 1
    while high <= limit:
        high *= p
    u = pow(48, -1, high)
    # Direct integer coefficients, no G-polynomial or dlog needed.
    sums = [0]
    power = 1
    for k in range(limit):
        t = comb(4*k, 2*k+1)*comb(2*k, k)*power
        sums.append((sums[-1]+t) % high)
        power = power*u % high
    for N in range(p, limit+1, p):
        x, modulus = N, 1
        while x % p == 0:
            x //= p
            modulus *= p
        assert (sums[N]-chi*sums[N//p]) % modulus == 0, ("cutoff", p, N)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    pell()
    small = {5: 625, 7: 686, 11: 1331, 13: 845, 17: 578, 19: 722}
    primes = [p for p in range(5, 252) if all(p % j for j in range(2, isqrt(p)+1))]
    for p in primes:
        reflect(p)
        blocks(p, small.get(p, 3*p))
    print("Polynomial identities verified. Primes checked:", len(primes), "through 251.")
    print("Rational reflection through 43. Cutoffs through 3p or", small)
