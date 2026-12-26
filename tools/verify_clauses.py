"""Check specific clauses of arXiv:1803.10051v7 and 2111.04538v2.

Use rational arithmetic before reduction. In particular, do not invert a
denominator divisible by p. This checks the literal printed expressions.
An excluded prime, an erratum or a weaker congruence is a different claim.
"""
from fractions import Fraction as Q
from math import comb
import json


def central(k):
    return comb(2*k, k)


def h3(k):
    return central(k)**2 * comb(3*k, k)


def h4(k):
    return central(k)**2 * central(2*k)


def h6(k):
    return central(k) * comb(3*k, k) * central(3*k)


def apery2(n):
    return sum(comb(n,k)**2 * comb(n+k,k) for k in range(n+1))


def apery3(n):
    return sum(comb(n,k)**2 * comb(n+k,k)**2 for k in range(n+1))


def domb(n):
    return sum(comb(n,k)**2 * central(k) * central(n-k) for k in range(n+1))


def almkvist(n):
    return sum(central(k)*comb(3*k,k)*comb(n,3*k)*comb(n+k,k)*(-3)**(n-3*k)
               for k in range(n//3+1))


def S(f,b,j,p):
    return sum(Q(k**j*f(k), b**k) for k in range(p))


def K(b,p):
    return sum(Q(h3(k),(k+1)*b**k) for k in range(p))


def chi(a,p):
    x = pow(a,(p-1)//2,p)
    return -1 if x == p-1 else x


def R3(p):
    return (1+2*p+Q(4,3)*(2**(p-1)-1)-Q(3,2)*(3**(p-1)-1))*comb((p-1)//2,p//6)**2


def R2(p):
    e = (-1)**((p-1)//2)
    h = sum(Q(1,k) for k in range(1,p//8+1))
    return (5-4*e)*(1+(4+2*e)*p-4*(2**(p-1)-1)-Q(p,2)*h)*comb((p-1)//2,p//8)**2


def val(n,p):
    assert n
    t = 0
    while n % p == 0:
        n //= p
        t += 1
    return t


def mismatch(n,clause,p,r,a,b,scope,extra=''):
    a,b = Q(a),Q(b)
    diff = a-b
    assert diff
    v = val(diff.numerator,p)-val(diff.denominator,p)
    assert v < r
    def residue(q):
        if q.denominator % p == 0:
            return f'nonintegral (v_{p}={-val(q.denominator,p)})'
        return q.numerator * pow(q.denominator,-1,p**r) % (p**r)
    return dict(id=f'AT-{n:03d}',locator=clause,parameters=f'p={p}'+extra,
                modulus=p**r,lhs=residue(a),rhs=residue(b),
                scope=scope+f' Difference has valuation {v}, below {r}.')


def checks():
    p = 3
    yield mismatch(14,'4.3, second formula',p,4,apery2((p**2-1)//2),p**2*apery2(0),
                   'The prime 3 is allowed in the printed tower.',', m=1, r=2')
    p = 23
    yield mismatch(32,'4.21(ii)',p,3,S(h3,-192,0,p),Q(800,161)*chi(10,p)*S(h6,-12288000,0,p),
                   'First comparison. The factor 161 has a prime divisor 23.')
    p = 5
    yield mismatch(153,'2.11, cubic',p,2,S(h3,108,3,p),-Q(92,2187)*R3(p),
                   'Inert branch at the endpoint p=5.')
    yield mismatch(154,'2.12, quadratic',p,2,S(h4,-144,2,p),Q(2,25)*R3(p)+Q(13*p,125),
                   'Evaluate the entire right side before testing integrality.')
    p,x = 7,2
    yield mismatch(155,'2.13, quadratic',p,3,chi(p,5)*S(h6,54000,2,p),
                   Q(236*x*x-199*p*p,11979)-Q(37*p*p,47916*x*x),
                   'Printed middle term contains p twice. A single p changes the test.',', x=2, y=1')
    p = 5
    yield mismatch(159,'2.17, quadratic',p,2,S(h4,28**4,2,p),
                   Q(147,25600)*R2(p)-Q(359*p,64000)*chi(p,3),
                   'Inert branch with 5 dividing both coefficient denominators.')
    p = 7
    yield mismatch(161,'2.19, quadratic',p,2,chi(-5,p)*S(h6,20**3,2,p),
                   -Q(25,1568)*R2(p)+Q(9*p,2744),
                   'Inert branch with 7 dividing the coefficient denominators.')
    yield mismatch(168,'2.26, quadratic',p,2,chi(-2,p)*S(h6,(-32)**3,2,p),
                   Q(16,539)*K(64,p)-Q(159*p,41503),
                   'Here (7/11) is negative and 7 divides 539.')
    p = 11
    yield mismatch(175,'2.33, quadratic',p,2,S(h3,15**3,2,p),
                   Q(80,1089)*K(-27,p)+Q(184*p,3993)*chi(p,3),
                   'Class 11 modulo 30, where 11 divides 1089.')
    p = 5
    yield mismatch(310,'2.37, quadratic',p,2,S(h3,(-48)**3,2,p),
                   Q(1,9225)*K((-48)**3,p)-Q(53*p,1260750)*chi(p,3),
                   'Here (-123/5) is negative and 5 divides 9225.')
    p = 3
    yield mismatch(178,'3.1, cubic',p,3,S(apery3,1,3,p),
                   -Q(13,32)+Q(37*p,64)-Q(19*p*p,256),
                   'The odd prime 3 is admitted.',', x=y=1')
    yield mismatch(184,'3.7, cubic',p,3,S(domb,8,3,p),
                   -Q(5,4)+Q(17*p,8)+Q(p*p,32),
                   'The odd prime 3 is admitted.',', x=y=1')
    p = 11
    yield mismatch(193,'3.16, quadratic, third branch',p,2,S(almkvist,9,2,p),
                   Q(chi(p,3),8)*K(216,p)-Q((1+16*chi(p,3))*p,32),
                   'The printed residue 11 occurs in two branches. Only the third is tested.')


if __name__ == '__main__':
    print(json.dumps(list(checks()), indent=2, ensure_ascii=False))
