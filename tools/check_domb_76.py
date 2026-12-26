"""Finite cross-checks of docs/DOMB_76.md, separate from the deduction for all primes."""
from math import isqrt
from verify_sun2019 import domb


def check(limit=499):
    # Use the binomial definition for every coefficient, independently of the recursion.
    values = [domb(n) for n in range(limit)]
    counts = {1: 0, 3: 0, 'inert': 0, 'ramified': 0}
    for p in range(5, limit + 1, 2):
        if any(p % q == 0 for q in range(3, isqrt(p) + 1, 2)):
            continue
        m = p * p
        a = sum(values[:p]) % m
        b = sum(values[n] * pow(64, -n, m) for n in range(p)) % m
        assert all((pow(64, k, p) * values[p-1-k] - values[k]) % p == 0 for k in range(p))
        assert a == b, (p, a, b)
        if p == 5:
            assert a == 5
            counts['ramified'] += 1
        elif pow(-15, (p-1)//2, p) == p-1:
            assert a == 0, (p, a)
            counts['inert'] += 1
        else:
            representations = [(e, x) for e in (1, 3) for x in range(isqrt(p//e) + 1)
                               for y in range(isqrt(p//(15//e)) + 1)
                               if p == e*x*x + (15//e)*y*y]
            assert len(representations) == 1, (p, representations)
            e, x = representations[0]
            assert a == ((1 if e == 1 else -1) * (4*e*x*x - 2*p)) % m, (p, a, e, x)
            counts[e] += 1
    print(f'Checked {sum(counts.values())} primes from 5 through {limit}.', counts)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions are required.')
    check()
