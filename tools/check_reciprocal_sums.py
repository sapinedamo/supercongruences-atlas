#!/usr/bin/env python3
"""Check the four proposed proofs in docs/RECIPROCAL_SUMS.md using Python 3.9+.

Run python3 check_reciprocal_sums.py [--limit 97]. Uses only the standard library.
Checks exact coefficient identities, mandatory small primes, and a finite sample
of the original congruences. A passing run does not prove the assumed inputs.
"""
import argparse
from fractions import Fraction as Q
from math import comb, isqrt

BASES = (1458, 8, -8640, -1728)


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def leg(a, p):
    u = pow(a, (p-1)//2, p)
    return -1 if u == p-1 else u


def mod(q, modulus):
    q = Q(q)
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def form(n, a, b):
    for y in range(1, isqrt(n//b)+1):
        x = isqrt((n-b*y*y)//a)
        if a*x*x + b*y*y == n:
            return x, y
    raise ValueError((n, a, b))


def raw(p, b):
    """Return S0,S1,S2 and C,D,V. Cancel all poles in Q first."""
    out = [Q(0)]*6
    for k in range(p):
        s = Q(comb(2*k,k)**2 * comb(3*k,k), b**k)
        for i, term in enumerate((s, k*s, k*k*s, s/(k+1), s/(k+1)**2, s/(2*k-1))):
            out[i] += term
    return out


def reduction(b, S, K, T, p, p2):
    z = Q(108,b)
    C = 2*S + Q(9,2)*K - 9*(1-z)*T/z - p2
    D = 9*(1-1/z)*K - Q(9,2)*S + Q(13,2)*C - p
    V = (4*z-4)*T + (4*z-2)*K + (8*z/9-1)*S
    return C, D, V


def coefficients():
    """Test each basis vector, so these are identities of linear expressions."""
    for i in range(4):
        X, p, H, p2 = [Q(int(i == j)) for j in range(4)]
        for s in (-1,1):
            # X = x^2, H = p^2/X for 1458 and 8.
            S = 4*X-2*p-H/4
            C,D,V = reduction(1458,S,2*(s*p-S)/15,
                              (56*X-14*(2+s)*p)/1125-7*H/2250,p,p2)
            check(C == 2*s*p-p2 and V == -61*S/81-44*s*p/243, (1458,i,s))
            if i<2:
                check(D == 42*X-(22+2*s)*p, (1458,'D',i,s))
            C,D,V = reduction(8,S,3*(p-S)/10,
                              87*4*X/1000-213*p/500+39*H/2000,p,p2)
            check(C == 11*X/2-7*p/2-p2 and V == -X+7*p/2+17*H/8,(8,i))
            if i<2:
                check(D == 31*X/4-29*p/4,(8,'D',i))
            # Here X = a*x^2, H = p^2/X, s = +1 or -1 by class.
            S = s*(X-2*p-H)
            C,D,V = reduction(-8640,S,(s*p-S)/9,
                              s*(4*X/729-35*p/1458+H/486),p,p2)
            check(C == s*(11*X/2-20*p)-p2 and
                  V == s*(-29*X/36+517*p/360+31*H/40),(-8640,i,s))
            if i<2:
                check(D == s*(122*p-199*X/4)-p,(-8640,'D',i,s))
            C,D,V = reduction(-1728,S,7*(s*p-S)/51,
                              s*(2*X/289-191*p/5202+47*H/5202),p,p2)
            check(C == s*(83*X/34-132*p/17)-p2 and
                  V == s*(-475*X/612+547*p/408+17*H/24),(-1728,i,s))
            if i<2:
                check(D == s*(366*p/17-655*X/68)-p,(-1728,'D',i,s))
    for G,p in ((Q(1),Q(0)),(Q(0),Q(1))):
        for s in (-1,1):
            y = reduction(1458,0,2*s*p/15,8*G/75-14*s*p/1125,p,0)
            check(y == (-12*G+2*s*p,-78*G-(1+2*s)*p,-32*G/81-44*s*p/243),
                  (1458,'inert',G,p,s))
        y = reduction(8,0,3*p/10,-3*G/200-63*p/250,p,0)
        check(y == (-G/8-3*p/4,-13*G/16-27*p/8,-3*G/4+3*p),
              (8,'inert',G,p))
    for b,u,v in [(-8640,Q(1,9),Q(11,2)),(-1728,Q(7,51),Q(83,34))]:
        check(1+Q(9,8)*(4-Q(b,27))*u*u == v,(b,'product'))


def direct(p,b):
    S,K,T,C,D,V = raw(p,b)
    out = []
    def test(label,left,right,power):
        m = p**power
        lhs,rhs = mod(left,m),mod(right,m)
        check(lhs==rhs,(p,b,label,m,lhs,rhs))
        out.append(f"{label}={lhs} mod {m}")

    s = leg(-1,p)
    if b==1458:
        if leg(-3,p)==1:
            x,y = form(p,1,3)
            test('C',C,2*s*p-p*p,3)
            test('D',D,42*x*x-(22+2*s)*p,2)
            test('V',V,-Q(61,81)*(4*x*x-2*p-Q(p*p,4*x*x))-Q(44,243)*s*p,3)
        else:
            G = (1+2*p+Q(4,3)*(2**(p-1)-1)-Q(3,2)*(3**(p-1)-1))*comb((p-1)//2,p//6)**2
            test('C',C,-12*G+2*s*p,2)
            test('D',D,-78*G-(1+2*s)*p,2)
            test('V',V,-Q(32,81)*G-Q(44,243)*s*p,2)
    elif b==8:
        if leg(-2,p)==1:
            x,y = form(p,1,2)
            test('C',C,-11*y*y+2*p-p*p,3)
            test('D',D,-Q(31,2)*y*y+Q(p,2),2)
            test('V',V,2*y*y+Q(5,2)*p-Q(17,16*y*y)*p*p,3)
            test('2020 C',C,Q(11,2)*x*x-Q(7,2)*p,2)
            test('2020 D',D,Q(31,4)*x*x-Q(29,4)*p,2)
            test('2020 V',V,Q(7,2)*p-x*x,2)
        else:
            G = (1+(4+2*s)*p-4*(2**(p-1)-1)
                 -Q(p,2)*sum(Q(1,i) for i in range(1,p//8+1)))*comb((p-1)//2,p//8)**2
            R2 = (5-4*s)*G
            test('C',C,-R2/8-Q(3,4)*p,2)
            test('D',D,-Q(13,16)*R2-Q(27,8)*p,2)
            test('V',V,-Q(3,4)*R2+3*p,2)
            test('2020 D',D,-Q(13 if p%8==5 else 117,16)*G-Q(27,8)*p,2)
    else:
        h = 75 if b==-8640 else 51
        if leg(-h,p)<0:
            test('SC',S*C,(Q(11,2) if h==75 else Q(83,34))*p*p,3)
        else:
            a = 1 if (p%15 in (1,4) if h==75 else leg(p,3)==1) else 3
            x,y = form(4*p,a,h//a)
            X,d = a*x*x,(1 if a==1 else -1)
            test('S',S,d*(X-2*p-Q(p*p,X)),3)
            if h==75:
                test('C',C,d*(-Q(825,2*a)*y*y+2*p)-p*p,3)
                test('D',D,d*(Q(14925,4*a)*y*y-77*p)-p,2)
                test('V',V,d*(-Q(29,36)*X+Q(517,360)*p+Q(31,40*X)*p*p),3)
            else:
                test('C',C,d*(-Q(249,2*a)*y*y+2*p)-p*p,3)
                test('D',D,d*(Q(1965,4*a)*y*y-17*p)-p,2)
                test('V',V,d*(Q(475,12*a)*y*y-Q(127,72)*p-Q(a,72*y*y)*p*p),3)
    if p>3:
        # I(z) and the product with the actual p-2 cutoff, before using moment inputs.
        z = Q(108,b)
        invariant = (1-z)*(2*S*T-K*K)-z*S*K-Q(2,9)*z*S*S
        check(mod(invariant+Q(2,9)*z*p*p,p**3)==0,(p,b,'invariant'))
        last = Q(comb(2*p-2,p-1)**2*comb(3*p-3,p-1),p*b**(p-1))
        delta = S*(C-last)-S*S-Q(9,8)*(4-Q(b,27))*K*K-p*p
        check(mod(delta,p**3)==0,(p,b,'truncated product'))
    if p>7:
        for observed,predicted,r in zip((C,D,V),reduction(b,S,K,T,p,p*p),(3,2,3)):
            check(mod(observed-predicted,p**r)==0,(p,b,'reduction',r))
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit',type=int,default=97,help='upper prime bound, at least 7')
    bound=parser.parse_args().limit
    if bound<7:
        parser.error('limit must include 3, 5 and 7')
    coefficients()
    print('Exact linear coefficient and inert-product identities passed.')
    pairs=tests=0
    for p in range(3,bound+1,2):
        if any(p%q==0 for q in range(2,isqrt(p)+1)):
            continue
        for b in BASES:
            if b%p==0 or (p==17 and b==-1728):
                continue
            res=direct(p,b)
            pairs+=1
            tests+=len(res)
            if p<=7:
                print(f'p={p}, b={b}   '+', '.join(res))
    print(f'Passed {tests} direct comparisons over {pairs} eligible prime/base pairs through {bound}.')
    print('These finite checks cannot prove the moment inputs.')


if __name__ == "__main__":
    main()
