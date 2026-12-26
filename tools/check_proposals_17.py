#!/usr/bin/env python3
"""Replay the 13 preprint proposals and four Atlas deductions, using exact arithmetic.

Python 3.10+, standard library. Counts refer to comparisons, not new proofs.
Run from the repository root: python3 tools/check_proposals_17.py --limit 251
"""
import argparse
from collections import Counter
from fractions import Fraction as Q
from math import comb, gcd, isqrt

import check_reciprocal_sums as reciprocal

# §12.1. The coefficients below use V in (M5), not x^2 in every case.
CUBIC = {
    1458: ('AT-156', -48), 8: ('AT-160', -8), 64: ('AT-167', -11),
    -27: ('AT-174', -15), -8640: ('AT-177', -75), -1728: ('AT-309', -51)
}
SPLIT = {
    8: ((87,1000,-213,500,39,500), (-1347,50000,5703,25000,-6009,25000)),
    64: ((12,121,-147,242,51,242), (-411,2662,7089,5324,-5253,5324)),
    -27: ((4,75,-64,225,16,225), (4,3375,64,1125,-508,3375)),
    -8640: ((4,729,-35,1458,1,486), (-19,39366,17,78732,1,2916)),
    -1728: ((2,289,-191,5202,47,5202), (-349,265302,-209,176868,-49,530604))
}
# §28.1, rows 1–6 and 8–11. Row 7 is outside the 17 groups.
# Each row gives b, A, C, S and q for the unweighted formula, when applicable.
SEXTIC = (
    ((-15)**3,63,8,-15,0), (255**3,133,8,-255,0), (20**3,28,3,-5,0),
    (66**3,63,5,-33,0), (54000,11,1,-15,0), (-12288000,506,31,-30,0),
    ((-96)**3,342,25,-6,19), ((-960)**3,5418,263,-15,43),
    ((-5280)**3,261702,10177,-330,67), ((-640320)**3,545140134,13591409,-10005,163)
)
RECIPROCAL = {1458:'AT-102', 8:'AT-106', -8640:'AT-259', -1728:'AT-260'}


def symbol(a, p):
    u = pow(a, (p-1)//2, p)
    return -1 if u == p-1 else u


def x_squared(n, a, d):
    for y in range(1, isqrt(n//d)+1):
        x = isqrt((n-d*y*y)//a)
        if a*x*x+d*y*y == n:
            return x*x
    raise ValueError(('missing representation', n, a, d))


def check(key, case, observed, expected, modulus):
    error = Q(observed - expected)
    if gcd(error.denominator, modulus) != 1:
        raise ArithmeticError(('nonunit denominator', key, case, modulus))
    if error.numerator % modulus:
        raise ArithmeticError((key, case, modulus, observed, expected))


def split_pair(p, b):
    if b == 1458:
        X, e = x_squared(p,1,3), symbol(-1,p)
        return (Q(56*X-14*(2+e)*p,1125)-Q(7*p*p,2250*X),
                (904*X-(452-524*e)*p-Q(113*p*p,2*X))/84375)
    d = 1
    if b == 8:
        V = 4*x_squared(p,1,2)
    elif b == 64:
        V = x_squared(4*p,1,11)
    else:
        a = 1 if (p % 15 in (1,4) if b == -8640 else p % 3 == 1) else 3
        d = 1 if a == 1 else -1
        h = -CUBIC[b][1]
        V = (4 if b == -27 else 1)*a*x_squared(p if b == -27 else 4*p, a, h//a)
    return [d*(Q(i*V,j)+Q(k*p,l)+Q(m*p*p,n*V)) for i,j,k,l,m,n in SPLIT[b]]


def inert_pair(p, b, T):
    e, c = symbol(-1,p), symbol(p,3)
    if b == 1458:
        r = (1+2*p+Q(4,3)*(2**(p-1)-1)-Q(3,2)*(3**(p-1)-1))*comb((p-1)//2,p//6)**2
        return 8*r/75-Q(14*e*p,1125), 8*r/625+Q(524*e*p,84375)
    if b == 8:
        H = sum((Q(1,i) for i in range(1,p//8+1)),Q(0))
        r = (5-4*e)*(1+(4+2*e)*p-4*(2**(p-1)-1)-p*H/2)*comb((p-1)//2,p//8)**2
        return -3*r/200-Q(63*p,250), 243*r/10000+Q(1089*p,6250)
    if b == 64:
        return Q(3*T,11)-Q(81*p,242), -Q(243*T,242)+Q(3987*p,5324)
    if b == -27:
        return Q(4*T,45)-Q(8*c*p,75), -Q(8*T,75)-Q(88*c*p,3375)
    if b == -8640:
        return Q(T,729)+Q(symbol(p,5)*p,1458), -Q(T,39366)+Q(77*symbol(p,5)*p,78732)
    return Q(T,153)-Q(7*c*p,1734), -Q(T,1734)-Q(2905*c*p,530604)


def check_cubic(p, b, coeff, euler, tally):
    group, D = CUBIC[b]
    if (p == 3 and b != 8) or (p == 5 and b in (8,-27,-8640)) or b*D % p == 0:
        return
    m = p**4
    ib = pow(b,-1,m)
    terms = [(coeff[k]*pow(ib,k,m)) % m for k in range(p)]
    S,K,U,V = [sum(k**j*t for k,t in enumerate(terms)) % m for j in range(4)]
    if b == 1458:
        rhs = 2*symbol(-1,p)*p - Q(10*p**3*euler[p-3],9)
        check(group,('affine',p),15*K+2*S,rhs,m)
        tally[group,'affine'] += 1
        if p % 6 == 5:
            check('EXT-R26-09',p,S,0,p**3)
            tally['EXT-R26-09','vanishing'] += 1
        if p == 5:
            return  # The quadratic and cubic inert clauses exclude 5.
    if symbol(D,p) == 1:
        rhs, power = split_pair(p,b), 3
    else:
        # The last summand of T is zero mod p^2 (valuation of g_(p-1) is 3).
        T = sum(t*pow(k+1,-1,p*p) for k,t in enumerate(terms[:-1])) % (p*p)
        rhs, power = inert_pair(p,b,T), 2
    for j, value in enumerate((U,V)):
        check(group,(p,j+2),value,rhs[j],p**power)
        tally[group,'moments'] += 1


def check_sextic(p, row, coeff, tally):
    b,A,C,s,q = row
    if (p <= 5 and not (q == 19 and p == 5)) or b % p == 0:
        return
    m = p**3
    ib = pow(b,-1,m)
    terms = [(coeff[k]*pow(ib,k,m)) % m for k in range(p)]
    character = symbol(s,p)
    group = {0:'EXT-R26-11',19:'EXT-R26-12',43:'EXT-R26-16',67:'EXT-R26-14',163:'EXT-R26-15'}[q]
    check(group,(b,p),sum((A*k+C)*v for k,v in enumerate(terms)),p*character*C,m)
    tally[group,'weighted'] += 1
    if not q or p == q:
        return
    if q == 43:
        group = 'EXT-R26-13'  # Sun's A10, distinct from the weighted remark.
    if symbol(p,q) == 1:
        X = x_squared(4*p,1,q)
        check(group,('split',p),sum(terms),character*(X-2*p-Q(p*p,X)),p**3)
    else:
        check(group,('inert',p),sum(terms),0,p*p)
    tally[group,'unweighted'] += 1


def denominators(nmax, coeff, tally):
    for j,(b,A,C,_,q) in enumerate(SEXTIC[6:],12):
        group = f'EXT-R26-{j}'
        acc = C
        for n in range(2,nmax+1):
            acc = b*acc + (A*(n-1)+C)*coeff[n-1]
            den = 2*n*(2*n+1)*comb(2*n,n)
            t = 2*n+1
            while t % 3 == 0:
                t //= 3
            if den//gcd(acc,den) != (3 if t == 1 else 1):
                raise ArithmeticError(('denominator',group,n,q))
            tally[group,'denominators'] += 1


def replay(limit):
    tally = Counter()
    # Evaluate the original binomial coefficients, independently of the transfer.
    g3 = [comb(2*k,k)**2*comb(3*k,k) for k in range(limit)]
    g6 = [comb(2*k,k)*comb(3*k,k)*comb(6*k,3*k) for k in range(limit)]
    euler = {0:1}
    for n in range(2,limit-2,2):
        euler[n] = -sum(comb(n,j)*euler[j] for j in range(0,n,2))
    denominators(limit,g6,tally)
    reciprocal.coefficients()
    for p in range(3,limit+1,2):
        if any(p%j == 0 for j in range(2,isqrt(p)+1)):
            continue
        for b in CUBIC:
            check_cubic(p,b,g3,euler,tally)
        for row in SEXTIC:
            check_sextic(p,row,g6,tally)
        for b,group in RECIPROCAL.items():
            if b%p and (b,p) != (-1728,17):
                tally[group,'reciprocal'] += len(reciprocal.direct(p,b))
    return tally


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=251, help='Upper bound on primes and denominator indices')
    bound = parser.parse_args().limit
    if bound < 11:
        parser.error('Use a bound of at least 11.')
    results = replay(bound)
    ids = sorted({group for group,kind in results})
    if len(ids) != 17:
        raise ArithmeticError(('group count',ids))
    if bound == 499:
        import re
        from pathlib import Path
        doc = (Path(__file__).resolve().parents[1]/'docs/PROPOSED_PROOFS.md').read_text(encoding='utf8')
        table = re.findall(r'^\| .*?\[((?:AT|EXT-R26)-\d+)\].*? \| (\d+) \|$', doc, re.M)
        expected = {g:int(n) for g,n in table}
        observed = {g:sum(v for (i,_),v in results.items() if i == g) for g in ids}
        if observed != expected:
            raise ArithmeticError(('table mismatch',observed,expected))
    for g in ids:
        print(g, ', '.join(f'{kind} {n}' for (group,kind),n in results.items() if g == group))
    print(f'{len(ids)} groups, {sum(results.values())} direct comparisons through {bound}.')
    print('Finite checks alone cannot certify the general proofs or establish priority.')
