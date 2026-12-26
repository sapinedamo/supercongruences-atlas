"""Finite checks of the statement identifications in docs/COMPARISONS_11.md.

Python 3.10+, standard library. No Lean compilation or numerical priority test.
"""
from collections import Counter
from fractions import Fraction as F
from math import comb, isqrt

primes = [p for p in range(5, 102) if all(p % q for q in range(2, isqrt(p)+1))]
tests = Counter()


def residue(value, mod):
    return value.numerator * pow(value.denominator, -1, mod) % mod


def eq(label, actual, expected, mod, detail):
    assert residue(actual - expected, mod) == 0, (label, detail, actual % mod, expected % mod, mod)
    tests[label] += 1


def v_sequence(d, b, N):
    v = [1, b]
    for n in range(1, N):
        term = (2*n+1)*(d*n*(n+1)+b)*v[n] - d*d*n**3*v[n-1]
        val, rem = divmod(term, (n+1)**3)
        assert rem == 0
        v.append(val)
    return v


def coefficients(N):
    B, E, U = [F(1)], [1], [1]
    for n in range(1, N+1):
        B.append(-sum(comb(n+1, j)*B[j] for j in range(n))/(n+1))
        E.append(-sum(comb(n, j)*E[n-j] for j in range(2, n+1, 2)))
        U.append(-2*sum(comb(n, j)*U[n-j] for j in range(2, n+1, 2)))
    return B, E, U


def first_moments(B, E, U):
    # V_n(t) = v_n(1+2t(t+1)). Use rational recurrence before modular reduction.
    for t in (F(1, 2), F(-1, 2), F(-1, 3), F(-1, 4), F(-1, 6)):
        x = 1 + 2*t*(t+1)
        v = [1, x]
        for n in range(1, max(primes)-1):
            v.append(((2*n+1)*(n*(n+1)+x)*v[n]-n**3*v[n-1])/(n+1)**3)
        for p in primes:
            rhs = {F(1, 2): -2*p**4+19*p**6, F(-1, 2): p-F(7, 3)*p**4*B[p-3],
                   F(-1, 3): (-1)**(p//3)*p*p-10*p**4*U[p-3],
                   F(-1, 4): (-1)**((p-1)//2)*p*p-10*p**4*E[p-3],
                   F(-1, 6): (-1)**(p//3)*p*p-F(65, 2)*p**4*U[p-3]}
            val = sum((2*n+1)*v[n]**2 for n in range(p))
            eq('AT-004', val, rhs[t], p**(7 if t > 0 else 5), (t, p))


def weighted_g():
    N = max(primes)
    c = [comb(2*n, n) for n in range(N)]
    g = [sum(c[k]**2*c[n-k]*4**(n-k) for k in range(n+1)) for n in range(N)]
    for p in primes:
        def x2(d):
            return next((p-d*y*y for y in range(1, isqrt(p//d)+1)
                         if isqrt(p-d*y*y)**2 == p-d*y*y), None)
        def value(a, weighted, mod):
            return sum((n if weighted else 1)*c[n]*g[n]*pow(a, -n, mod) for n in range(p))
        for d, a, b, factor, sign in ((4, 72, 576, -8, 1), (3, 48, -192, 4, -1),
                                     (7, 63, -4032, 64, -8)):
            if p == d:
                continue
            x = x2(d)
            rhs = sign*((4*x-3*p) if x is not None else p)
            for base, mult in ((a, 1), (b, factor)):
                eq('AT-044 weighted', mult*value(base, True, p**2), rhs, p**2, (base, p))
        if p % 8 in (1, 3):
            x = x2(2)
            rhs = 4*x-2*p-F(p*p, 4*x)
        else:
            rhs = (F(1, 3) if p % 8 == 5 else F(-3, 2))*F(p*p, comb(p//4, p//8)**2)
        eq('AT-044 midpoint', value(128, False, p**3), rhs, p**3, p)


def v_digits(B):
    for e, d, b, c1, c2, h1, h2 in [
        (2, 16, 8, 40, 2624, F(-3, 2), -124),
        (3, 27, 15, 132, 16416, F(-92, 27), F(-1504, 3)),
        (4, 64, 40, 704, 233984, F(-17, 2), -3196),
        (6, 432, 312, 16120, 41544000, F(-1705, 54), F(-264940, 3))]:
        v = v_sequence(d, b, 750)
        def diff(N, p, shift):
            return v[N-1] - d**(2*(N-N//p))*v[N//p-1] if shift else v[N] - v[N//p]
        for p in primes:
            for m, coef, shifted in ((1, c1, h1), (2, c2, h2)):
                key = 'extra unshifted' if (e, m) == (6, 2) else 'AT-063'
                eq(key, diff(m*p, p, False), coef*p**3*B[p-3], p**4, (e, p, m))
                key = 'central shifted' if e == 2 else 'AT-064'
                eq(key, diff(m*p, p, True), shifted*p**3*B[p-3], p**4, (e, p, m))
        for p in ([3] if e == 2 else []) + [5, 7, 11, 13, 17, 19]:
            for m in range(1, 7):
                for r in range(1, 6):
                    N = m*p**r
                    if N > 750:
                        break
                    for shift in (False, True):
                        delta = diff(N, p, shift)
                        detail = (e, p, m, r, shift)
                        eq('cubic divisibility', delta, 0, p**(3*r), detail)
                        if p > 3 and r > 1:
                            eq('higher digit', delta, p**(3*r-3)*diff(m*p,p,shift),
                               p**(3*r+1), detail)


def q_sums():
    # Integer recurrence for Q, cross-checked directly on a prefix by the Franel transform.
    q = [1, -6]
    for n in range(1, 625):
        a, rem = divmod((-17*n*(n+1)-6)*q[n]-72*n*n*q[n-1], (n+1)**2)
        assert rem == 0
        q.append(a)
    franel = [sum(comb(n, k)**3 for k in range(n+1)) for n in range(31)]
    for n in range(31):
        assert q[n] == sum(comb(n,k)*(-8)**(n-k)*franel[k] for k in range(n+1))
    for p in primes:
        eps = 1 if p % 3 == 1 else -1
        for r in range(1, 5):
            N = p**r
            if N > 625:
                break
            m, mod = N//p, p**(2*r+1)
            eq('Q boundary', q[m], -6, p, (p,r))
            eq('Q boundary', q[m-1], eps**(r-1), p, (p,r))
            for base, add, sign, c in ((-8, 3, 1, 9), (-9, -2, -1, 8)):
                val = sum((n+add)*q[n]*pow(base,-n,mod) for n in range(N))
                mao_ni = sign*N*N*pow(base,1-m,mod)*(q[m]+c*eps*q[m-1])
                eq('Mao and Ni', val, mao_ni, mod, (p,r,base))
                eq('AT-079 and AT-212', val, sign*N*N*(-6+c*eps**r), mod, (p,r,base))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    B, E, U = coefficients(max(primes)-3)
    first_moments(B, E, U)
    weighted_g()
    v_digits(B)
    q_sums()
    print('Primes 5 through 101:', len(primes))
    for label, count in tests.items():
        print(label, count)
    print('Modular comparisons:', sum(tests.values()))
