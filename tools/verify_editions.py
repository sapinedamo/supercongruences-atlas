#!/usr/bin/env python3
"""Run 'python3 verify_editions.py' (Python 3.9+). Prints a JSON array.

The source numbers 2.* refer to arXiv:2007.12042v4, 5.* to
doi:10.3934/math.2022153. Interpret a ≡ b (mod p^r) as v_p(a-b) >= r.
Use the entire sums in Q before reducing. Never invert a p-multiple
term by term. Examples with p dividing the base are identified separately.
These tests concern only the indicated clauses and editions.
"""
import json
from fractions import Fraction as Q
from math import comb as C


def block(p, d, m, slope=0, power=0):
    """Sum the indicated factorial ratio times m^(-k) for 0 <= k < p.

    For positive power divide by (k+1)^power if slope=1 and
    (2k-1)^power if slope=2. The default is the unweighted sum.
    """
    total = Q(0)
    for k in range(p):
        b = C(2*k, k)
        if d == 2:
            g = b**3
        elif d in (3, 4):
            g = b**2 * C(d*k, (d-2)*k)
        elif d == 6:
            g = b * C(3*k, k) * C(6*k, 3*k)
        else:
            raise ValueError(d)
        total += Q(g, m**k * (slope*k + 3 - 2*slope)**power)
    return total


def leg(a, p):
    u = pow(a, (p-1)//2, p)
    return -1 if u == p-1 else u


def residue(q, n):
    q = Q(q)
    return q.numerator * pow(q.denominator, -1, n) % n


def valuation(q, p):
    if q == 0:
        raise ValueError("Expected a nonzero rational number")
    a, b = Q(q).as_integer_ratio()
    n = 0
    while a % p == 0:
        a //= p
        n += 1
    while b % p == 0:
        b //= p
        n -= 1
    return n


def verify():
    rows = []

    def add(number, locator, params, modulus, lhs, rhs, scope, expected):
        pair = residue(lhs, modulus), residue(rhs, modulus)
        if pair != expected or pair[0] == pair[1]:
            raise ArithmeticError((number, pair))
        rows.append(dict(id=f"AT-{number:03}", locator=locator, parameters=params,
                         modulus=modulus, lhs=pair[0], rhs=pair[1], scope=scope))

    p = 5
    add(90, "2.2, first sum, p ≡ 2 mod 3", "p=5", p**2,
        leg(10,p) * block(p,6,-12288000,1,1),
        1280*(2*p+1)*C(2*p//3,p//3)**2 + Q(1922,5)*p,
        "Domain issue. The printed p>3 includes a nonunit base. The twist is zero in Q. AIMS 5.2 excludes p=5.", (0,17))
    t = (-1)**(p//4)
    add(93, "2.5, second sum", "p=5, x=1, y=1", p**2,
        t * block(p,2,-512,1,2), -16 + (7-t)*p,
        "Split square denominator. AIMS 5.5 replaces 7 by 8.", (4,24))
    p = 89
    add(105, "2.17, second sum, p ≡ 1 mod 8", "p=89, x=9, y=2", p**2,
        block(p,4,28**4,1,2), 5576*9**2 - (3652+leg(p,3))*p,
        "Split square denominator. AIMS 5.17 uses a different coefficient of p.", (3096,7902))
    p = 5
    r7 = block(p,2,1,1,1)
    add(109, "2.21, fourth sum", "p=5, p ≡ 5 mod 7", p**2,
        leg(-1,p) * block(p,2,4096,2,2), Q(3,2)*r7-Q(3,64)*p,
        "Inert reciprocal-square weight. AIMS 5.21 replaces −3p/64 by 129p/64.", (8,18))
    p = 11
    add(111, "2.23, third sum", "p=11, x=2, y=1", p**2,
        block(p,4,-3969,2,1), Q(2102,189)-Q(7090,3969)*p,
        "Split weight 1/(2k−1). AIMS 5.23 replaces 2102 by 4204 and adds a term of order p².", (45,39))
    add(112, "2.24, third sum", "p=11, x=2, y=1", p**2,
        leg(-15,p)*block(p,6,(-15)**3,2,1), Q(2542,225)-Q(2138,1125)*p,
        "Split weight 1/(2k−1). AIMS 5.24 replaces 2542 by 5084 and adds a term of order p².", (73,9))
    p = 3
    add(238, "5.17, first sum", "p=3, x=1, y=1", p**3,
        block(p,4,28**4,1,1), -284+(142+144*leg(p,3))*p-p**2,
        "Split first weight. The domain excludes only 2 and 7. The character (3/3) is zero.", (16,25))
    p = 101
    s = Q(C(8*p//19,p//19)*C(10*p//19,4*p//19), C(5*p//19,2*p//19))
    add(301, "2.34(i), first sum", "p=101, p ≡ 6 mod 19", p,
        leg(-6,p)*block(p,6,(-96)**3,2,1), -Q(1183,2432)*s**2,
        "Split residue table. AIMS 5.34 puts class 6 with class 4 and uses denominator 342.", (16,78))

    # A necessary condition for the printed congruence modulo p^3 is
    # equality modulo p after both sides are multiplied by p^(-v_p(lhs)).
    for no, loc, p, d, m, slope, c, character, a, b, pair in [
        (262, "5.41(iii)", 5, 3, (-300)**3, 1, Q(684107,178), leg(-267,5), -43, 2, (1,0)),
        (303, "2.36", 11, 6, (-5280)**3, 2, -Q(155357161,51365952000), leg(11,67), -54, -1, (7,0)),
    ]:
        lhs = block(p,d,m)*block(p,d,m,slope,1)
        rhs = c*p**2
        if character != -1 or (valuation(lhs,p), valuation(rhs,p)) != (a,b):
            raise ArithmeticError(no)
        add(no, loc, f"p={p}, scale=p^{ -a}", p, lhs*p**(-a), rhs*p**(-a),
            f"Domain issue. Inert prime dividing the base. The original sides have valuations {a} and {b}. Residues shown after scaling, sufficient to disprove the literal congruence modulo p³. No conclusion for unit bases.", pair)
    return sorted(rows, key=lambda r: r['id'])


if __name__ == "__main__":
    print(json.dumps(verify(), ensure_ascii=False, indent=2))
