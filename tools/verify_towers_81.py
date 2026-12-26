"""Exact certificates and separate finite diagnostics for docs/TOWERS_81.md.

Run with Python 3.10+ and SymPy. No floating point, random sampling, or external input.
"""
from fractions import Fraction as F
from math import comb
from sympy import QQ, sqrt
from sympy.polys.rings import ring

def check(d, b, m, A, C, sign=1):
    """Verify the rational map and the differential eigenline in an exact field."""
    N = {3: 108, 4: 256}[d]
    t0 = sign * sqrt(1 - QQ(N, b))
    K = QQ.algebraic_field(t0) if not t0.is_rational else QQ
    R, x = ring('x', K)
    t = K.from_sympy(t0)
    tau = (1 - t) / 2
    tau1 = tau * (1 - tau) / t
    if d == 3:
        P = tau / 54 - K(1) / 48
        Z = tau * tau / 2916 - tau / 648 + K(1) / 864
        P1 = tau1 / 54
        Z1 = tau1 * (tau / 1458 - K(1) / 648)
    else:
        P = tau / 4 - K(1) / 3
        Z = K(2) / 27 - tau / 12
        P1 = tau1 / 4
        Z1 = -tau1 / 12
    delta = 4 * P ** 3 + 27 * Z ** 2
    u = -(2 * P ** 2 * P1 + 9 * Z * Z1) / (2 * delta)
    v = (9 * Z * P1 - 6 * P * Z1) / (2 * delta)
    h = R.one
    for j in range(2, 2 * m):
        y = (1 + P * x ** 2 + Z * x ** 3) * (h - x * h.diff(x)) ** 2 - h ** 3 - m * m * P * x ** 2 * h + m ** 3 * Z * x ** 3
        h += x ** j * (y.get((j,), K.zero) / (2 * j + 1))
    mat = [[h.get((j - i,), K.zero) for i in range(1, m)] + [-h.get((j,), K.zero)] for j in range(m + 1, 2 * m)]
    for i in range(m - 1):
        k = next((k for k in range(i, m - 1) if mat[k][i]))
        mat[i], mat[k] = (mat[k], mat[i])
        mat[i] = [a / mat[i][i] for a in mat[i]]
        for k in range(m - 1):
            if k != i:
                mat[k] = [a - mat[k][i] * b for a, b in zip(mat[k], mat[i])]
    B = 1 + sum((row[-1] * x ** (i + 1) for i, row in enumerate(mat)))
    T = B * h
    U = sum((T.get((j,), K.zero) * x ** (m - j) for j in range(m + 1)))
    B = sum((B.get((j,), K.zero) * x ** (m - 1 - j) for j in range(m)))
    rho = -mat[0][-1]
    ell = u + v * rho / (2 * m)
    assert U.degree() == m and B.degree() == m - 1 and (U.gcd(B).degree() == 0)
    assert (x ** 3 + P * x + Z) * (U.diff(x) * B - U * B.diff(x)) ** 2 == B * (U ** 3 + m * m * P * U * B ** 2 - m ** 3 * Z * B ** 3)
    assert ell == K(-C) / (2 * A)
    print('CM:', b, m, K.to_sympy(rho), K.to_sympy(ell))

def g(d, k):
    return comb(2 * k, k) ** 2 * (comb(3 * k, k) if d == 3 else comb(4 * k, 2 * k))

def vp(x, p):
    if not x:
        return 999
    j = 0
    y = x.numerator
    while y % p == 0:
        y //= p
        j += 1
    y = x.denominator
    while y % p == 0:
        y //= p
        j -= 1
    return j

def branch(p, d, b, A, C, s):
    """Interpolate in Newton form, then divide by the branch operator."""
    N = {3: 108, 4: 256}[d]
    u = F(1, N)
    w = F(1, b)
    D = 28
    ys = [sum((w ** (p * n + r) * (A * (p * n + r) + C) * g(d, p * n + r) for r in range(p))) / (g(d, n) * u ** n) - s * p * (w / u) ** n * (A * n + C) for n in range(D + 1)]
    co = []
    for j in range(D + 1):
        co.append(ys[0])
        ys = [(b - a) / (j + 1) for a, b in zip(ys, ys[1:])]
    poly = [co[D]]
    for j in range(D - 1, -1, -1):
        poly = [a - j * b for a, b in zip([0] + poly, poly + [0])]
        poly[0] += co[j]
    sigma = F(d - 1, d * d)
    H = [sigma / 2, sigma + F(1, 2), F(3, 2), 1]
    quotient = []
    for k in range(D, 1, -1):
        a = -2 * poly[k] / (2 * k - 1)
        quotient.insert(0, a)
        if a:
            poly[k + 1:k + 1] = [0]
            poly[k + 1] -= a
            for i in range(k - 1):
                for j in range(4):
                    poly[i + j] += a * comb(k - 2, i) * H[j]
            assert poly[k + 1] == poly[k] == 0
            del poly[k + 1]
    assert min((vp(a, p) for a in poly[:2])) >= 4
    assert vp(quotient[0], p) >= 3 and min((vp(a, p) for a in quotient[1:])) >= 4
    r = -quotient[0] / p ** 3
    digit = r.numerator * pow(r.denominator, -1, p) % p
    print('Branch:', p, b, 'constant', digit)
    return digit

def chi(a, p):
    return (pow(a, (p - 1) // 2, p) + 1) % p - 1

def W(k):
    return sum((comb(2 * j, j) * comb(3 * j, j) * comb(k, 3 * j) * (-3) ** (k - 3 * j) for j in range(k // 3 + 1)))

def compare(p, b):
    m = p ** 3
    return sum((comb(2 * k, k) * W(k) * pow(b, -k, m) for k in range(p))) % m

def dsum(p, d, b, extra=0):
    mod = p ** (3 + extra)
    return sum(((g(d, k) if d in (3, 4) else comb(2 * k, k) * comb(3 * k, k) * comb(6 * k, 3 * k)) * pow(b, -k, mod) for k in range(p))) % mod

def refutations():
    p = 47
    m = p ** 3
    z = dsum(p, 6, (-15) ** 3, 1)
    assert z == 2907044 and z % p == 0
    lhs = chi(p, 3) * compare(p, -27) % m
    middle = -9 * dsum(p, 4, 81) * pow(40, -1, m) % m
    third = 45 * dsum(p, 4, -3969) * pow(28, -1, m) % m
    fourth = -375 * chi(-15, p) * (z // p) * pow(16, -1, m) % m
    terminal = 45 * p ** 2 * pow(256 * comb(3 * (p // 7), p // 7) ** 2, -1, m) % m
    print('4.17(ii):', lhs, middle, third, fourth, terminal)
    assert lhs == middle == third == terminal == 64061 and fourth == 81733
    p = 23
    m = p ** 3
    z = dsum(p, 6, -12288000, 1)
    assert z % p == 0
    x = dsum(p, 3, -192)
    y = 800 * chi(10, p) * (z // p) * pow(7, -1, m) % m
    assert (x, y) == (4761, 1058)
    print('4.21(ii):', x, y)

def diagnostics():
    for p, a in [(5, 2), (7, 1)]:
        n = 2 * p**a // 3 + 1
        assert sum((21*k + 8) * comb(2*k, k)**3 for k in range(n)) % (p**(a + 4)) == 8*p**a
    from sympy import primerange
    cases = [(7, 3, 8, -2), (7, 2, 54, -3), (14, 3, -44, -11), (38, 7, -108, -3), (133, 26, 243, -3), (602, 85, -972, -3), (4154, 481, -5292, -3)]
    terms = [comb(2 * k, k) * W(k) for k in range(101)]
    count = count2 = 0
    for p in primerange(5, 102):
        for A, C, b, s in cases:
            if b % p:
                v = sum(((A * k + C) * terms[k] * pow(b, -k, p ** 2) for k in range(p)))
                assert (v - C * chi(s, p) * p) % p ** 2 == 0
                count += 1
        if p % 4 == 3 and p != 11:
            m = p ** 3
            end = 5 * p ** 2 * pow(12 * comb((p - 3) // 2, (p - 3) // 4) ** 2, -1, m) % m
            assert chi(p, 3) * dsum(p, 6, 12 ** 3) % m == end
            assert 121 * chi(33, p) * dsum(p, 6, 66 ** 3) * pow(13, -1, m) % m == end
            assert -3 * dsum(p, 4, 648) % m == end
            assert -5 * chi(p, 3) * compare(p, 54) * pow(3, -1, m) % m == end
            count2 += 1
    print('Finite tests for 4.29 and 4.20(ii):', count, count2)
    for d, b, A, C, scale, exc in [(3, -192, 5, 1, 1, True), (4, -1024, 20, 3, 2, False), (4, -12288, 28, 3, 2, False), (4, 20736, 10, 1, 2, True)]:
        V = 0
        for n in range(1, 501):
            V = V * b + (A * (n - 1) + C) * g(d, n - 1)
            if n >= 2:
                t = 2 * n + 1
                while t % 3 == 0:
                    t //= 3
                ans = F(V, scale * n * (2 * n + 1) * comb(2 * n, n))
                assert ans.denominator == (3 if exc and t == 1 else 1)
                if d == 4 and b < 0:
                    assert (-1) ** (n - 1) * ans > 0
    print('Finite denominator tests through 500 passed.')
if __name__ == '__main__':
    refutations()
    diagnostics()
    check(3, 3375, 15, 33, 4)
    S = dsum(11, 3, 3375)
    K = sum((k * g(3, k) * pow(3375, -k, 1331) for k in range(11))) % 1331
    assert (S, K) == (242, 1018) and (33 * K + 4 * S + 44) % 1331 == 0
    for row in [(3, -192, 3, 5, 1, -1), (4, -1024, 5, 20, 3), (4, -12288, 9, 28, 3), (4, 20736, 10, 10, 1), (4, -82944, 13, 260, 23), (3, -27, 15, 15, 4), (3, 8, 2, 10, 3), (3, 216, 6, 6, 1)]:
        check(*row)
    for r in [(5, 3, -192, 5, 1, -1, 0), (5, 4, -1024, 20, 3, 1, 3), (5, 4, -82944, 260, 23, 1, 0), (13, 4, -82944, 260, 23, 1, 3), (5, 3, -27, 15, 4, -1, 1), (5, 3, 8, 10, 3, 1, 0), (7, 4, -12288, 28, 3, 1, 4), (5, 4, 20736, 10, 1, -1, 4)]:
        assert branch(*r[:-1]) == r[-1]
