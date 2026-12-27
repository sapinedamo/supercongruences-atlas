"""Sun 61. Arithmetic certificate for the propagation of the Bernoulli term.
Run with Python 3.9+ and assertions enabled. No third-party packages.
The first two checks are rational operations on the coefficient tables.
The independent finite checks at the end use modular integer arithmetic.
No numerical comparison replaces the arguments for arbitrary heights.
"""
from fractions import Fraction as F

def beta(m, n):
    """Apply the J rule. T is the coefficient of ell B and S of c_ell."""
    assert 0 < m <= n and n != 2 * m
    T = F(0)
    S = F(0)

    def add(A, e, z, t=1, mask=None):
        nonlocal T, S
        if e <= 0:
            return
        if mask != None:
            if mask % 2:
                add(A, e, z, t)
            add(F(A, 2) * (1 if mask % 2 == 0 else -1), F(e, 2), z, 2 * t)
            return
        e = F(e)
        u = {1: 0, 2: -2, 3: -4, 6: -30}[e.denominator]
        v = {1: 0, 2: 0, 3: 1, 6: 5}[e.denominator]
        if e.numerator % 3 == 2:
            v = -v
        T -= F(A, t) * (e * (F(2, 3) - 2 * u) + F(z, t) * u)
        S -= F(A, t) * v

    def side(M, N):
        add(F(5, 2), N, N)
        if M > 2 * N:
            add(F(5, 2), N, N)
        add(-5, min(F(M, 2), N), N)
        add(-5, min(F(N, 2), M), N, 2)
        if 2 * M > N:
            if N % 2 == 0:
                add(F(5, 2), F(N, 2), F(N, 2))
            add(5, F(N, 2), N, 2)
            add(-5, F(2 * N - M, 3), N, 2)
    for a, b in ((m, n), (n, m)):
        side(a, b)
    D = n - m
    if m % 2:
        add(-2, D, D)
    add(4, min(D, m), D, 1, 1 - m)
    if m > D and (m - D) % 2:
        add(-2, D, D)
    add(-4, m, D, -1, 1 - m)
    if m % 2:
        add(4, F(m, 2), D, -1)
    if (m - D) % 2:
        add(4, F(m - D, 2), D, -1)
    add(-4, F(m - D, 3), D, -1, 1 - m + D)
    assert not S, (m, n, T, S)
    return T
R = F

class Pair(tuple):

    def __new__(cls, a, b):
        return super().__new__(cls, (R(a), R(b)))

    def __add__(self, v):
        return Pair(self[0] + v[0], self[1] + v[1])

    def __sub__(self, v):
        return self + -1 * v

    def __mul__(self, k):
        return Pair(self[0] * k, self[1] * k)
    __rmul__ = __mul__

def row(c, e):
    """Substitute the period increments for cutoff c and parity e."""
    c = R(c)
    v = {1: 0, 2: -2, 3: -4, 4: -9, 6: -30}
    J = R(v[(c / 2).denominator], 8)
    if e:
        J = v[c.denominator] - J

    def h(a, b=0):
        return Pair(3 * c * a * a, 0)

    def E(a, b=0):
        return h(a) * (R(7, 4) if (a * e + b) % 2 else R(1, 4))

    def th(a, b=0, d=1):
        u = 2 * a // d
        kap = {1: 0, 2: 2, 3: 8, 4: 20, 6: 70}
        t = kap[abs(u)]
        if d == 2 and (b - a * e) % 2:
            t = kap[2 * abs(u)] - t
        if u < 0:
            t = -t
        T = 3 * c * R(t - 2 * u * e, 8) + R(6, d) * (c * a + b) * J
        return Pair(0, T)

    def g(a, b=0):
        return h(a) - th(a, b) * R(1, a)

    def g2(a, b):
        return h(a) * R(1, 4) - th(a, b, 2) * R(2, a)

    def V(u, partial):
        r = u * e % 2
        s = (e - r) % 2

        def z(a, b, v):
            return h(a) * v + E(a, b) * R((-1) ** v, 2) - th(a, b) * v - th(a, b, 2) * (-1) ** v
        if not partial:
            return z(1, 0, r) + z(1, 0, s)
        return z(-u, 1, r) + z(1, 0, s) - z(1 + u, -1, s)
    D = [Pair(0, 0)] * 10
    if c == R(1, 2):
        D[1] = h(-2) + h(-1) * R(1, 2) + g(-1, 1) + g(-2, 1) * R(1, 2)
        D[2] = (h(3) + g(-2, 1)) * R(-1, 2)
        D[4] = g(-1, 1)
        D[8] = (V(1, 0) - V(1, 1)) * -2
        D[9] = V(2, 1) * 2
    if c == R(1, 3):
        D[2] = (h(3) + g(-2, 1)) * R(1, 2)
        D[3] = (E(-1, 1) + h(-2) - E(-3, 1) + (th(-1, 1, 2) + th(-2, 1) - th(-3, 1, 2)) * R(1, 2)) * R(-1, 2)
        D[5] = g2(-1, 1) * (2 * e)
        D[7] = g(1) * (-2 * (1 - e))
        D[9] = (V(2, 0) - V(2, 1)) * 2
    if c == 1:
        D[4] = g(-1, 1) * -1
        D[5] = g2(-1, 1) * (-2 * e)
        D[6] = g(1) * (2 * (1 - e))
        D[8] = V(1, 1) * -2
    return D
cs = [R(1, 2), R(1, 3), R(1)]

def cen(p, m):
    """Evaluate d(m,m) by the nine centered harmonic rows."""
    N = p * m
    bb = sum((pow(i, -2, p * p) for i in range(1, p))) % (p * p) // p * 3 * pow(2, -1, p) % p
    S = [0]
    for i in range(1, p + 1):
        S.append((S[-1] + (pow(i, -1, p) if i < p else 0)) % p)

    def h(a):
        return S[(a - 1) % p] + F(pow(a, -1, p), 2)

    def E(a):
        return S[(a - 1) // 2 % p] + (1 - a % 2) * pow(a, -1, p)

    def th(a, d=1):
        return a // (d * p) + F(1, 2)

    def g(a):
        return h(a) - th(a) * pow(a, -1, p)

    def W(A, T):
        return E(T) + h(A) - E(2 * A - T) - (th(T, 2) + th(A) - th(2 * A - T, 2)) * pow(A, -1, p)

    def V(k, T, r):
        s = k - r

        def a(u, v):
            return v % 2 * h(u) + (-1 if v % 2 else 1) * E(u) / 2 if u else 0

        def z(u, v):
            return v % 2 * th(u) + (-1 if v % 2 else 1) * th(u, 2) if u else 0
        return a(T, r) + a(k, s) - a(k - T, s) - (z(T, r) + z(k, s) - z(k - T, s)) * pow(k, -1, p)
    D = {i: F(0) for i in range(10)}
    D[0] = -F(m, 3) * bb
    for k in range(1, N):
        if k % p == 0:
            continue
        inv = pow(k, -2, p)

        def add(i, c):
            D[i] += inv * c
        if 2 * k < N:
            add(1, h(N - 2 * k) + F(h(N - k), 2) + g(N - k) + F(g(N - 2 * k), 2))
            if 3 * k > N:
                add(2, -F(h(3 * k - N) + g(N - 2 * k), 2))
            if 3 * k < N:
                add(3, -F(W(N - 2 * k, N - k), 2))
        else:
            add(4, -g(N - k))
        if 3 * k > N and k % 2:
            add(5, -2 * g((N - k) // 2))
        if k % 2 == 0:
            add(6, 2 * g(k))
        if 3 * k < N and k % 2 == 0:
            add(7, -2 * g(k))
        add(8, -2 * V(k, min(k, N - k), k))
        if 2 * k < N:
            add(9, 2 * V(k, min(k, N - 2 * k), 0))
    Z = list(D.values())
    v = [F(z).numerator * pow(F(z).denominator, -1, p) % p for z in Z]
    return (10 * sum(v[:6]) - 4 * sum(v[6:])) % p

def check_mixed():
    """In each open region beta is homogeneous linear on each residue pair modulo six.
    Evaluate two independent points per region and residue pair to recover the slope."""
    assert beta(1, 1) == R(32, 3)
    count = 0
    for q in [121, 125]:
        for j, (lo, hi) in enumerate([(1, q // 2), (q // 2 + 1, q - 1), (1, q // 3), (q // 3 + 1, q // 2)]):

            def value(i):
                return beta(q - i, q) if j < 2 else beta(q - 2 * i, q - i)
            for i in range(lo, lo + 6):
                assert i + 6 <= hi
                target = [(R(-16, 3) if i % 2 == 0 else R(11, 2)) - 3 * ((q + i) % 3 == 0), R(-26, 3) if i % 2 == 0 else R(13, 6), -16 if i % 2 == 0 else R(-13, 2), -15][j]
                assert (value(i + 6) - value(i)) / 6 == target
                count += 1
    print('Mixed slopes checked', count)

def check_tables():
    """Rows 8 and 9 must be combined at c=1/2 before interpreting their increments."""
    expect = [[R(45, 2), R(-13, 2), 4, -3, -1, 6, -2, 3], [R(-15, 2), R(-3, 2), 3, -6, -4, R(3, 2), R(-29, 2), 6]]
    for t in [0, 1]:
        terms = [sum((row(c, e)[i][t] for c in cs for e in [0, 1])) for i in range(1, 10)]
        terms = terms[:7] + [sum(terms[7:])]
        assert terms == expect[t]
        print(('Harmonic', 'Floor')[t], *terms)

def direct(p, n):
    """Direct bivariate multiplication by P three times, truncated at (pn,pn)."""
    N = p * n
    W = [[0] * (N + 1) for _ in range(N + 1)]
    for i in range(N + 1):
        W[0][i] = W[i][0] = 5
        if i % 2:
            W[i][i] = -4
    for degree in range(1, 4):
        U = [[0] * (N + 1) for _ in range(N + 1)]
        for i, line in enumerate(W):
            for j, x in enumerate(line):
                if not x % p:
                    continue
                for a, b, sgn in [(1, 0, 1), (0, 1, 1), (2, 1, -1), (1, 2, -1)]:
                    top = min((N - i) // a if a else N, (N - j) // b if b else N)
                    for k in range(1, top + 1):
                        if k % p:
                            U[i + a * k][j + b * k] += sgn * x * pow(k, -1, p)
        W = [[v % p for v in L] for L in U]
    return {m: W[p * m][p * m] * pow(6, -1, p) % p for m in range(1, n + 1, 2)}

def check_diagonal():
    """Compare the centered formulas with direct coefficients including m=3, a multiple of three."""
    count = 0
    for p in [5, 7, 11, 13, 17, 19]:
        B = sum((pow(i, -2, p * p) for i in range(1, p))) % (p * p) // p * 3 * pow(2, -1, p) % p
        D = direct(p, 7)
        for m, x in D.items():
            assert x == cen(p, m)
            count += 1
        assert (D[7] - D[1] + 20 * B) % p == 0
        assert (D[1] + D[5] + 20 * B) % p == 0
    print('Direct mixed-variable cubic comparisons', count)

def check_axis():
    """Test the convolution before truncating the horizontal exponential."""
    count = 0
    for p, maxr in [(5, 4), (7, 3), (11, 2)]:
        for r in range(2, maxr + 1):
            q = p ** r
            md = p ** (2 * r + 1)
            coeff = [0]
            current = 0
            for m in range(1, q + 1):
                current = (current + sum((pow(i, -1, p * p * md) for i in range((m - 1) * p + 1, m * p)))) % (p * p * md)
                assert current % (p * p) == 0
                coeff.append(5 * (current // (p * p)) % md)
            from math import comb
            weights = [comb(q + i - 1, i) % md for i in range(q + 1)]
            for M in range(p, q + 1, p):
                t = 1
                while t * p < q and M % (t * p) == 0:
                    t *= p
                assert sum((coeff[M - i] * weights[i] for i in range(1, M + 1))) % (p * t * t) == 0
                count += 1
    print('Horizontal convolution checks', count)
def check_cutoffs():
    """Unit harmonic sums at all cutoffs, including translated sixths."""
    from math import gcd
    nu = {1: 0, 2: -2, 3: -4, 4: -9, 6: -30}
    rho = {1: 0, 2: 0, 3: 1, 6: 5}
    count = 0
    for p in [5, 7, 11, 13, 17, 19, 23, 29]:
        B = sum((pow(i, -2, p * p) for i in range(1, p))) % (p * p) // p * 3 * pow(2, -1, p) % p
        for ell in [p, p * p, p ** 3]:
            mod = p * ell
            h2 = [0]
            h3 = [0]
            for i in range(1, 2 * ell):
                h2.append((h2[-1] + (pow(i, -2, mod) if i % p else 0)) % mod)
                h3.append((h3[-1] + (pow(i, -3, p) if i % p else 0)) % p)
            c = (h2[ell // 3] - 26 * ell * B * pow(9, -1, mod)) % mod
            for v in nu:
                for u in range(1, 2 * v + 1):
                    if gcd(u, v) != 1:
                        continue
                    j = (u * ell - 1) // v
                    assert h3[j] == nu[v] * B % p
                    if v != 4:
                        c2 = (2 - 6 * nu[v]) * ell * u * B * pow(3 * v, -1, mod)
                        assert h2[j] == (c2 + rho[v] * [0, 1, -1][u % 3] * c) % mod
                    count += 1
    print('Harmonic cutoffs', count)

def check_recurrence():
    """Both progressions 6j+1 and 6j+5. The six-step change is only asserted away from multiples of three."""
    count = 0
    for p in [5, 7, 11, 13, 17, 19, 23, 29]:
        B = sum((pow(i, -2, p * p) for i in range(1, p))) % (p * p) // p * 3 * pow(2, -1, p) % p
        for m in [1, 5, 7, 11, 13, 17, 19, 23]:
            assert (cen(p, m + 6) - cen(p, m) + 20 * B) % p == 0
            count += 1
    print('Six-step recurrences', count)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    check_mixed()
    check_tables()
    check_diagonal()
    check_axis()
    check_cutoffs()
    check_recurrence()
