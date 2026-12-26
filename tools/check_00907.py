"""Direct exact checks for docs/HEXAGON_00907.md. Python >=3.9, standard library."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt
import sys


def mod(x, m):
    return x.numerator * pow(x.denominator, -1, m) % m


def eq(x, y, m, where):
    if mod(x - y, m):
        raise AssertionError((where, m, mod(x, m), mod(y, m)))


def character(a, p):
    return (pow(a, p // 2, p) + 1) % p - 1


def direct(p, b):
    """Use the factorial definition. All rational factors cancel before reduction."""
    h = p // 2
    sign = character(-1 if b == 4096 else -15 if b == -3375 else 1, p)
    cube = b in (1, 4096)
    values = []
    for k in range(p):
        if cube:
            g = comb(2*k, k)**3
        elif b == -3375:
            g = factorial(6*k) // (factorial(3*k) * factorial(k)**3)
        else:
            g = factorial(4*k) // factorial(k)**4
        values.append(Q(sign*g, b**k))
    S = sum(values)
    C = sum(x/(k+1) for k, x in enumerate(values[:h+1] if cube else values))
    D = sum(x/(k+1)**2 for k, x in enumerate(values))
    V = [sum(x/(2*k-1)**j for k, x in enumerate(values))
         for j in range(1, 4 if cube else 2)]
    return [S, C, D, *V]


def table(p, b):
    """Predictions in order S, C, D, V_1, V_2, V_3 with their own moduli."""
    h, r, m = p // 2, p % 7, p // 7
    t, w = character(-1, p), character(-15, p)
    split = p % 4 == 1 if b == 648 else r in (1, 2, 4)
    if split:
        d = 4 if b == 648 else 7
        Y = next(y*y for y in range(1, isqrt(p//d)+1)
                 if isqrt(p-d*y*y)**2 == p-d*y*y)
        X = p-d*Y
        S = 4*X-2*p-Q(p*p, 4*X)
        L = Q(p*p, Y)
        rows = {
            1: [-44*Y+2*p, -68*Y, -36*Y+14*p-7*L/4,
                -284*Y+34*p+23*L/4, -804*Y-18*p-39*L/4],
            4096: [72*Y+2*p, -1136*Y+(64-t)*p, 22*Y-Q(7*p,4)-7*L/256,
                   -17*Y+Q(97*p,64)+5*L/256, Q(201*Y,16)-Q(81*p,64)-3*L/256],
            81: [2*p-Q(100*Y,3)-p*p, Q(4*p,3)-Q(436*Y,9),
                 Q(436*Y,27)-Q(50*p,81)-23*L/324],
            -3969: [2*p-Q(196*Y,3)-p*p, Q(188*p-356*X,9),
                    Q(4204*Y,189)-Q(7090*p,3969)-2929*L/111132],
            -3375: [2*p-Q(188*Y,5)-w*p*p, Q(172*Y,25)-(Q(7,5)+w)*p,
                    Q(5084*Y,225)-Q(2138*p,1125)-11*L/500],
            648: [2*p-Q(40*Y,3)-p*p, Q(112*X-64*p,9),
                  -Q(76*X,27)+Q(104*p,81)+Q(67*p*p,324*X)]}
        return [S, *rows[b]], [3,3,2,3,3,3]
    if b == 648:
        A = (2*p+2-2**(p-1))*comb(h,p//4)**2
        return [0, -Q(3*A,2)-Q(p,3), -11*A-Q(10*p,9),
                -Q(2*A,9)+Q(10*p,81)], [2]*4
    u = {3: -2, 5: Q(8,3), 6: -Q(44,5)}[r]*comb(3*m, m)
    R = sum(Q(comb(2*k,k)**3,k+1) for k in range(h+1))
    eq(R, -Q(u*u,7), p, ('septic',p))
    eq(R, -Q({3:1,5:16,6:4}[r]*comb(3*p//7,m)**2,7), p, ('floors',p))
    a = Q(p*p,u*u)
    rows = {
        1: [-11*a, R, 6*R+2*p, 32*R+48*p, -96*R-96*p, 192*R+144*p],
        4096: [-9*a/32, -64*R-66*p, -384*R-(456+t)*p, -R/2-Q(3*p,4),
               3*R/2+Q(129*p,64), -3*R-Q(243*p,64)],
        81: [-50*a/9, 3*R/2+Q(4*p,3), 11*R+Q(94*p,9), 16*R/9+Q(208*p,81)],
        -3969: [7*a/9, -21*R-Q(64*p,3), -154*R-Q(1612*p,9), 32*R/63+Q(3088*p,3969)],
        -3375: [-188*a/75, 15*R/4+Q(18*p,5), 69*R/2+(Q(963,25)-w)*p,
                -8*R/15-Q(112*p,125)]}
    return rows[b], [3,2,2,2,2,2]


def verify(limit):
    count = nh = npr = 0
    for p in range(3,limit+1,2):
        if any(p % d == 0 for d in range(3,isqrt(p)+1,2)):
            continue
        npr += 1
        results = {}
        for b in (1,4096,81,-3969,-3375,648):
            if p == 7 and b != 648 or b % p == 0:
                continue
            observed = results[b] = direct(p, b)
            expected, powers = table(p, b)
            assert len(expected) == len(observed)
            for j, (x,y,k) in enumerate(zip(observed,expected,powers)):
                eq(x,y,p**k,(p,b,j))
                count += 1
        if p % 7 in (3,5,6):
            eq(results[1][3]+64*results[4096][3],0,p**3,('comparison',p))
            count += 1
            if p>3:
                j = {3:comb(3*p//7,p//7),5:comb(6*p//7,2*p//7),
                     6:comb(3*p//7,p//7+1)}[p%7]
                eq(results[1][0],-Q(11*p*p,j*j),p**3,('alternative',p))
                H = [Q(0)]
                for k in range(1,p):
                    H.append(H[-1]+Q(1,k))
                harmonic = sum(comb(2*k,k)**3*(H[2*k]-H[k]) for k in range(p//2+1))
                R = results[1][1]
                eq(harmonic,Q(7*p,6*R),p*p,('harmonic',p))
                assert mod(harmonic,p*p)
                nh += 1
                count += 2
    print(f'{npr} odd primes through {limit}, {count} congruences, '
          f'{nh} nonzero harmonic residues mod p^2')


if __name__ == '__main__':
    verify(int(sys.argv[1]) if len(sys.argv) > 1 else 211)
