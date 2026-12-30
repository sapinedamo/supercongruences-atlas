"""Exact checks for EARLY_81.md, using Python 3.9+ and no external packages."""

from math import comb
from fractions import Fraction as F


def central(k):
    return comb(2 * k, k)


def harmonic(k, order=1):
    return sum((F(1, j**order) for j in range(1, k + 1)), F(0))


def valuation(x, p):
    if not x:
        return float("inf")
    count = 0
    while x % p == 0:
        x //= p
        count += 1
    return count


def require(condition, context):
    if not condition:
        raise ArithmeticError(context)


def failures():
    # 38(ii), first powers in the printed statement, then squares as a control.
    for e, expected in ((1, 2175828), (2, 2928480)):
        total = sum((28*k + 5) * 576**(2-k) * central(k) *
                    sum(F(5**j * (central(j)*central(k-j))**e, comb(k, j))
                        for j in range(k+1)) for k in range(3))
        require(total == expected, ("38(ii)", e, total))
        print("38(ii), exponent", e, "sum", total, "mod 30 =", total % 30)
    # 40, only nonnegative binomial arguments.
    n, p, ell, r = 20, 3, 1, -3
    total = sum((-1)**k * comb(n, k) * comb((k-r)//p, ell)
                for k in range(n+1) if (k-r) % p == 0)
    bound = (n-ell*p-1)//(p-1) + valuation(comb((n-ell-1)//(p-1), ell), p)
    require(total == -19683 and bound == 10, ("40", total, bound))
    print("40, sum", total, "valuation", valuation(total, p), "bound", bound)
    # 53(ii), B_0 = 1.
    left = sum((3*harmonic(k) - F(1,k)) / (k**2 * central(k)) for k in range(1, 5))
    right = -2 * harmonic(4)/25 - F(2, 5)*25
    require(left-right == F(34375, 3024), ("53(ii)", left, right))
    print("53(ii), difference", left-right)
    total = sum(central(k)**3 * (harmonic(2*k)-harmonic(k)) for k in range(3))
    require(total == 130, ("54(iii)", total))
    print("54(iii), sum", total, "mod 25 =", total % 25)


def blocks():
    # Recurrence for the exact integer central binomial. Only the powers of m
    # and the accumulating sums are reduced. Test all endpoints and powers.
    for p, nmax in ((3, 4), (7, 2), (11, 1), (19, 1), (23, 1), (31, 1)):
        limit = p**(2*nmax)
        modulus = p**(nmax+2)
        bases = (8, -16, 32)
        inv = {m: pow(m, -1, modulus) for m in bases}
        partial = dict.fromkeys(bases, 0)
        power = dict.fromkeys(bases, 1)
        coeff = 1
        heights = {p**(2*j): j for j in range(1, nmax+1)}
        for k in range(limit):
            for m in bases:
                partial[m] = (partial[m] + (coeff % modulus)**2 * power[m]) % modulus
                power[m] = power[m] * inv[m] % modulus
                bound = (valuation(k+1, p) + 1)//2
                require(partial[m] % p**bound == 0, ("15(iii), valuation", p, m, k+1))
                if k+1 in heights:
                    j = heights[k+1]
                    require((partial[m]-(-p)**j) % p**(j+2) == 0, ("15(iii)", p, m, j))
            coeff = coeff * 2 * (2*k+1) // (k+1)
        print("15(iii), p =", p, "all endpoints through", limit, "all three bases")


def legendre(a, p):
    t = pow(a, (p-1)//2, p)
    return t if t < 2 else -1


def franel():
    for t, a, b in ((12, 4, 3), (-20, 6, 5), (36, 8, 7), (196, 120, 109),
                    (-324, 34, 31), (1296, 130, 121), (5776, 816, 769)):
        total = 0
        for n in range(1, 101):
            k = n-1
            total += (a*k+b)*sum(comb(k, j)**4 * t**j for j in range(k+1))
            require(total % n == 0, ("50/51 divisibility", n, t))
            if n not in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
                continue
            if n == 3 and t in (-324, 1296):
                continue
            p, L = n, legendre
            factor = {
                12: 1+2*L(3, p),
                -20: L(-1, p)*(2+3*L(-5, p)),
                36: L(p, 3)*L(p, 5)*(3+4*L(-6, p)),
                196: L(p, 7)*(49+60*L(-14, p)),
                -324: L(p, 5)*(17+14*L(-1, p)),
                1296: L(-2, p)*(56+65*L(-26, p)),
                5776: L(p, 5)*L(p, 19)*(361+408*L(p, 19)),
            }[t]
            require((total-p*factor) % p**2 == 0, ("50/51 weighted", p, t))
        print("50/51, t =", t, "all n through 100, eligible odd primes through 37")


if __name__ == "__main__":
    failures()
    blocks()
    franel()
