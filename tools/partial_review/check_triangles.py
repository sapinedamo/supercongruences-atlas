#!/usr/bin/env python3
"""Independent exact tests for Two cyclic binomial congruences and Sun's two-thirds truncation."""
from fractions import Fraction as Q
from functools import cache
from math import comb, isqrt, prod


def primes(n):
    for p in range(2, n + 1):
        if all(p % j for j in range(2, isqrt(p) + 1)):
            yield p


def zero(x, modulus):
    assert x.denominator % smallest[modulus] != 0, (x, modulus)
    assert x.numerator % modulus == 0, (x, modulus)


@cache
def B(n):
    return comb(2 * n, n)


def F(n):
    b, value = 1, 0
    for k in range(n):
        value += (21 * k + 8) * b**3
        b = b * 2 * (2 * k + 1) // (k + 1)
    return value


@cache
def H2(n):
    return sum((Q(1, k * k) for k in range(1, n + 1)), Q(0))


@cache
def w(n, k):
    return Q(comb(2 * n, n + k), B(n))


@cache
def D(s, t):
    return H2(s) + H2(t) + 2 * sum(
        w(s, k) * w(t, k) / k**2 for k in range(1, min(s, t) + 1)
    )


def check_cycles():
    lower = upper = corrections = 0
    for p in primes(43):
        if p <= 3:
            continue
        h, l = p // 2, p // 3
        for N, domain in ((p-1, range(h+1)), (2*p-1, range(h+1, p))):
            for s in domain:
                for t in domain:
                    u = N - s - t
                    if u not in domain:
                        continue
                    C = D(s, t) + D(t, u) + D(u, s)
                    if N == p-1:
                        zero(C, p*p)
                        lower += 1
                    else:
                        zero(p*p*C + 2, p)
                        upper += 1
        if p % 3 == 1:
            zero(D(l, l), p*p)
        else:
            c = 2*l + 1
            T = sum(Q(comb(l, i)**2, (i-c)**2) for i in range(l + 1))
            M = l*p + c
            R = sum(Q(comb(2*M, M+t)**2, t*t)
                    for t in range(1, M+1) if t % p)
            zero(c * B(l)**2 * T - 1, p)
            zero(D(l, l) + B(c)*T, p*p)
            zero(R - B(c)*T/2, p*p)
            zero(Q(B(M)**2, p*p) - 1, p)
            corrections += 1
    print(f"5..43: lower triples {lower}, upper triples {upper}, rectangles {corrections}")


def check_identity():
    for m in range(1, 41):
        q = 3*m + 1
        P = prod((1-Q(q*q,i*i))**2 for i in range(1, m+1))
        S = sum(w(m,k)**2/(k*k-q*q) for k in range(1, m+1))
        assert Q(F(2*m+1), 8*q) == P*(1-2*q*q*S), m
    print("Rational product identity: m = 1..40")


def check_truncations():
    counts = {0: 0, 1: 0, 2: 0}
    for p in primes(2000):
        q = p
        while q <= 2000:
            if q % 3 == 1:
                N = (2*q + 1)//3
                modulus = q * p**(6 if p == 2 else 4)
                assert (F(N) - 8*q) % modulus == 0, (p, q)
                counts[0 if p == 2 else p % 3] += 1
            q *= p
    print(f"p^a <= 2000: binary {counts[0]}, split {counts[1]}, odd inert {counts[2]}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O or -OO")
    smallest = {p**e: p for p in primes(43) for e in (1,2)}
    check_identity()
    check_cycles()
    check_truncations()
    print("All assertions passed.")

