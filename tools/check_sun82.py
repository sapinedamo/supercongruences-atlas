"""Independent exact integer and rational checks for the proposal in SUN82.md."""

from fractions import Fraction
from functools import lru_cache
from math import comb


def valuation(n, p):
    if n == 0:
        return float("inf")
    value = 0
    while n % p == 0:
        value += 1
        n //= p
    return value


@lru_cache(maxsize=None)
def sums(n):
    a = b = c = 1
    first, second = 0, Fraction(0)
    for k in range(1, n//2 + 1):
        outer = comb(n, 2*k)
        inner = comb(n-k, k)
        a += (-1)**k * outer * inner
        b += comb(n, k)**2 * inner
        c += outer**2 * inner
        d = Fraction(n*inner, n-k)
        first += (-1)**k * d
        second += Fraction(n, k) * d
    return a, b, c, first, second


def check(p, top):
    required = (2, 3, 3, 2, 3)
    for level in range(1, top+1):
        block = p**level
        for q in (1, 2, 3, p+1, 2*p+1) if level == 1 else (1, 2, 3):
            n = q * block
            for j, (higher, lower) in enumerate(zip(sums(n), sums(n//p))):
                if p == 5 and j in (1, 2, 4):
                    continue
                diff = higher - lower
                v = valuation(diff.numerator, p) - valuation(diff.denominator, p)
                if v < required[j] * level:
                    raise ArithmeticError(("dilation", p, n, j, v))
        for e in ((1,) if p == 5 else (1, 2)):
            for a in range(3):
                for start, end in ((1, block//2), (block//2 + 1, block-1)):
                    total = 0
                    for d in range(start, end+1):
                        k = a*block + d
                        diff = comb(2*k, k) - (comb(2*(k//p), k//p) if k % p == 0 else 0)
                        term = Fraction(diff * (-1)**((e-1)*k), k**e)
                        total += term.numerator * pow(term.denominator, -1, block)
                    if total % block:
                        raise ArithmeticError(("half-block", p, level, e, a, start))
        print(f"p={p}, level={level}, dilation and half-block checks passed")


if __name__ == "__main__":
    for prime, height in ((5, 3), (7, 3), (11, 2), (13, 2), (17, 1), (19, 1)):
        check(prime, height)
