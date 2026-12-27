"""Supplementary verification of the Sun 31(iii) harmonic reductions.
Run python3 checkW.py. Exact rational shifts and products for p <= 47,
modular identities and shuffle/stuffle reduction for p <= 5000.
This script uses only the Python standard library and is not part of the proof.
"""
from fractions import Fraction as Q
from math import isqrt, prod, comb


def shifts(p):
    h = p // 2
    ks = range(1, h + 1)

    def W(a):
        r = 1 / (-a * (1 + a))
        w = r
        for j in range(2, h + 1):
            r *= (j - 1)**2 / ((a + j) * (j - 1 - a))
            w += r / j
        return w

    def C(a):
        return prod(1 / (1 - (a / i)**2) for i in ks)

    a = Q(-p, 2)
    w = W(a)
    c = C(a) / a
    for k in ks:
        a += 1
        c *= 1 - Q(2 * p, 2 * k - 1)
        assert c == C(a) / a
        nw = W(a)
        assert nw - w == 2 * (1 - C(a)) / a**3
        w = nw
    assert w == sum(Q(16**k, k**3 * comb(2 * k, k)**2) for k in ks)

    # Independent check of reversal at j=h-k in the interior product.
    d = 4**h
    b = Q(comb(2 * h, h), d)
    m = (-1)**h * d * b**5
    endpoint = b**4 / d**2 * prod(1 + Q(p, i) for i in ks)
    r = endpoint
    for k in ks:
        j = h - k
        t = 2 * j + 1
        direct = 16 * m * (t + Q(p, 2)) / t**3
        direct *= prod((1 + Q(p, i)) / (1 - Q(p, 2 * i)) for i in range(1, j + 1))
        direct *= prod((1 + Q(p, 2 * i + 1))**(-3) for i in range(j + 1))
        r *= ((1 - Q(p, k)) / (1 - Q(p, 2 * k)))**3 / (1 - Q(3 * p, 2 * k - 1))
        reversed_term = 4 * r * (1 - Q(3 * p, 4 * k)) / (k**2 * (1 - Q(p, k))**3)
        assert direct == reversed_term


def harmonic(p):
    h, a, m = p // 2, p**2, p**3
    inv = [0] + [pow(i, -1, p**4) for i in range(1, p)]
    H = sum(inv) % p**4
    assert H % a == 0
    Z = H // a
    inv = [v % m for v in inv]
    K1 = K2 = K3 = K4 = U = V = J = 0
    M1 = M2 = M3 = M4 = M5 = 0
    HH = UH = H211 = H11 = 0
    S = W = 0
    w = r = 1
    for k in range(1, h + 1):
        x, y = inv[k], inv[2 * k - 1]
        xx = x * x % m
        xxx = x * xx % a
        H211 += H11 * xx
        H11 = (H11 + K1 * x) % p
        K1 = (K1 + x) % a
        K2 += xx
        K3 += xxx
        K4 += xx * xx
        U = (U + y) % a
        V = (V + y * y) % p
        J += K1 * xxx
        M1 += U * xx
        M2 += K1 * xx
        M3 += U * U * xx
        M4 += U * xxx
        M5 += V * xx
        HH += K1 * K1 * xx
        UH += U * K1 * xx
        r = r * (1 - 2 * p * y) % m
        S += 4 * r * inv[p - 2 * k]**2
        w = w * (2 * k * y)**2 % a
        W += w * xxx
    assert (K2 + 7 * p * Z) % m == (K3 - 6 * Z) % a == K4 % p == 0
    assert (4 * M1 + 21 * Z - 2 * p * J) % a == 0
    assert (2 * M2 - 3 * Z + 2 * p * J) % a == 0
    assert (2 * M3 - J) % p == (2 * M4 - J) % p == (M5 + J) % p == 0
    assert (2 * UH - H211) % p == (HH - 2 * H211 - 2 * J) % p == 0
    assert (2 * S - 19 * p * Z - 2 * a * J) % m == 0
    assert (W - 42 * Z - 4 * p * J) % a == 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    primes = [p for p in range(7, 5001, 2) if all(p % d for d in range(2, isqrt(p) + 1))]
    for p in primes:
        if p <= 47:
            shifts(p)
        harmonic(p)
    print("Exact W shifts and I products verified for all 12 primes from 7 through 47.")
    print(f"Harmonic reductions verified for all {len(primes)} primes from 7 through {primes[-1]}.")

