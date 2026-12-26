"""Exact checks for Sun 2019 Nos. 61, 65, 67, 69, 72, 73, 74 and 78."""

from fractions import Fraction as F
from functools import lru_cache
from math import comb, isqrt


def B(k):
    return comb(2*k, k)


@lru_cache(maxsize=None)
def T(k, b=1, c=1):
    return sum(comb(k, 2*j)*B(j)*c**j*b**(k-2*j) for j in range(k//2+1))


@lru_cache(maxsize=None)
def domb(k):
    return sum(comb(k, j)**2*B(j)*B(k-j) for j in range(k+1))


def leg(a, p):
    t = pow(a, (p-1)//2, p)
    return t if t <= 1 else -1


def residue(x, modulus):
    return x.numerator*pow(x.denominator, -1, modulus) % modulus


KNOWN = {
    ("65 literal comparison", 5): (20, 0),
    ("69(iii) split B", 7): (4, 39),
    ("69(iii) split B", 13): (132, 80),
    ("69(iii) split B", 19): (201, 220),
    ("69(iii) split B", 31): (97, 717),
    ("69(iii) split B", 37): (1174, 952),
    ("69(iii) split B", 43): (250, 1153),
}
SEEN = set()


def check(label, p, lhs, rhs, exponent=2):
    diff = lhs-rhs
    if diff.numerator % p**exponent or diff.denominator % p == 0:
        key = (label,p)
        if key not in KNOWN or diff.denominator % p == 0:
            raise ArithmeticError((key, lhs, rhs, exponent))
        pair = residue(lhs,p**exponent), residue(rhs,p**exponent)
        if pair != KNOWN[key]:
            raise ArithmeticError((key,pair,KNOWN[key]))
        print('Literal mismatch', key, 'residues', pair, 'mod', p**exponent)
        SEEN.add(key)


def representation(n, a, b):
    for y in range(isqrt(n//b)+1):
        x = isqrt((n-b*y*y)//a)
        if a*x*x+b*y*y == n:
            return x, y
    return None


def forms(p, rows):
    for a, b, f in rows:
        pair = representation(f*p, a, b)
        if pair:
            return 4*a*pair[0]**2//f - 2*p
    return 0


def sum65(p):
    def S(x):
        return sum((-1)**k*sum(comb(k,j)*comb(k+j,j)*x**j
                               for j in range(k+1))**3 for k in range(p))
    v = leg(-1,p)*forms(p, [(1,3,1)])
    for x, sign in ((2,1), (F(-1,4),1), (F(1,8),leg(-2,p))):
        check(('65',x), p, sign*S(x), v)
    check('65 second', p, leg(-1,p)*S(F(1,2)), forms(p,[(1,6,1),(2,3,1)]))
    check("65 literal comparison",p,S(-4),leg(-5,p)*S(F(-1,16)))
    if p != 5:
        v = forms(p, [(1,15,1),(3,5,1)])
        check('65 third', p, S(-4), v)
        check('65 third alternate', p, leg(-5,p)*S(F(-1,16)), v)


def sum69(p):
    def U(n,b,c,base=16,catalan=False):
        return sum(F(B(k)*T(2*k,b,c),base**k*(k+1 if catalan else 1))
                   for k in range(n))
    h = (p+1)//2
    for n in (1,3,5,7,9):
        for b,c,chi in ((4,1,1),(8,9,leg(3,p))):
            if p==3 and b==4:
                continue
            diff = U((p*n+1)//2,b,c)-chi*U((n+1)//2,b,c)
            check(('69(i)',n,b), p, diff/(n*n*B(n//2)), 0)
    if p==3:
        return
    sign = leg(-1,p)
    check('69(ii) first', p, U(h,4,1,16,True), F(4,3)*(leg(3,p)-p*sign))
    check('69(ii) second', p, U(h,3,4,4), sign*F(7-3**p,4))
    if p%3==1:
        x,_ = representation(p,1,3)
        x = x if x%3==1 else -x
        target = sign*(2*x-F(p,2*x))
        check('69(iii) split A', p, U(h,2,3), target)
        check('69(iii) split B', p, U(p,4,-3), target)
        check('69(iii) half control', p, U(h,4,-3), target)
    else:
        target = sign*F(3*p,comb(h,h//3))
        check('69(iii) inert A', p, -2*U(h,2,3), target)
        check('69(iii) inert B', p, U(h,4,-3), target)


def trinomial_sums(p):
    def S(b,c,base,step=1,w=0,d=1):
        return sum(F((w*k+d)*B(k)*T(step*k,b,c)**2,base**k) for k in range(p))
    for m in (3,5):
        if m==3:
            lhs = S(7,12,4)
            if p != 3:
                check('72(i) comparison', p, lhs, S(3,3,36,2), (5+leg(-1,p))//2)
        else:
            lhs = S(9,20,4,2)
            if p != 11:
                check('72(ii) comparison', p, lhs, S(19,-20,484))
        if p%4==3:
            target=0
        elif p != m:
            x,y=representation(p,1,1)
            if x*y % m==0:
                target=4*(y if x%m==0 else x)**2 - 2*p
            else:
                target=4*x*y*(1 if (x-y)%m==0 else -1)
        else:
            continue
        check(('72 table',m),p,lhs,target)
    if p>3:
        if p!=7:
            check('73(i)',p,S(3,-3,-108),forms(p,[(1,21,1),(3,7,1),(1,21,2),(3,7,2)]))
        check('73(i) weighted',p,S(3,-3,-108,1,56,19),F(p,2)*(21*leg(p,7)+17))
        terms=[B(n)*sum(F(comb(n,k)*comb(n+2*k,2*k)*B(k),64**k)
                         for k in range(n+1)) for n in range(p)]
        if p!=17:
            check('73(ii)',p,sum(terms),forms(p,[(1,51,4),(3,17,4)]))
        check('73(ii) weighted',p,sum((17*k+9)*v for k,v in enumerate(terms)),
              F(p,3)*(34*leg(p,17)-7))
    if p not in (3,7,11,17,31):
        check('74(i)',p,S(73,576,434**2),forms(p,[(1,102,1),(2,51,1),(3,34,1),(6,17,1)]))
    if p not in (7,31):
        check('74(ii)',p,S(73,576,434**2,1,2800512,435257),p*(466752*leg(-6,p)-31495))


def dilation(p):
    def sum67(n):
        return sum((-1)**k*(105*k+44)*B(k)**2*T(k) for k in range(n))
    def sum78(n):
        return sum(F((40*k*k+26*k+5)*B(k)**2*domb(k),(-256)**k) for k in range(n))
    q2=(2**(p-1)-1)//p
    check('78 prime',p,sum78(p),5*p**2+2*p**3*q2-3*p**4*q2**2,5)
    for n in range(1,8):
        if p%3==1:
            check(('67',n),p,F(sum67(p*n)-p*sum67(n),(p*n*B(n))**2),
                  (-1)**n*6*((3**(p-1)-1)//p)*T(n-1),1)
        check(('78',n),p,(-256)**(n-1)*(sum78(p*n)-p*p*sum78(n))/((p*n)**3*B(n)**2),
              F(q2,2)*domb(n-1),1)


@lru_cache(maxsize=None)
def bern(n):
    if n == 0:
        return F(1)
    return -sum(comb(n+1,j)*bern(j) for j in range(n))/(n+1)


@lru_cache(maxsize=None)
def fg(k):
    return ((-1)**k*sum(comb(k,j)**3*(-8)**j for j in range(k+1)),
            sum(comb(k,j)**2*(6*j+1)*(B(j)//(j+1)) for j in range(k+1)))


def sum61(p):
    f,g=zip(*(fg(k) for k in range(p)))
    check('61(ii) reciprocal', p, sum(F(f[k],k) for k in range(1,p)),
          -6*((2**(p-1)-1)//p),1)
    if p>3:
        h=[sum((F(1,j*j) for j in range(1,k+1)),F(0)) for k in range(p)]
        z=sum(comb(p-2,j)*bern(j)/3**(p-2-j) for j in range(p-1))
        check('61(ii) prime',p,sum(f),leg(p,3)-p*p*z/12,3)
        check('61(ii) harmonic F',p,sum(f[k]*h[k] for k in range(p)),z,1)
        check('61(ii) harmonic G',p,sum(g[k]*h[k] for k in range(p)),5*p*bern(p-3)/3)
        for n in range(1, (3 if p <= 13 else 2)):
            check(('61(i) powers',n),p,F(sum(fg(k)[1] for k in range(p**(n-1), p**n)),p**(3*n)),
                  -4*bern(p-3)/3,1)
    for n in range(1,10):
        a=sum(fg(k)[0] for k in range(p*n))-leg(p,3)*sum(fg(k)[0] for k in range(n))
        check(('61(i) F',n),p,F(a,n*n),0)
        if p>3:
            check(('61(i) G',n),p,F(sum(fg(k)[1] for k in range(n,p*n)),n**3),0,3)


def integer_sums():
    w67 = w74 = w78 = 0
    for n in range(1,151):
        k=n-1
        w67 = -w67 + (105*k+44)*B(k)**2*T(k)
        w74 = 434**2*w74 + (2800512*k+435257)*B(k)*T(k,73,576)**2
        w78 = -256*w78 + (40*k*k+26*k+5)*B(k)**2*domb(k)
        x=F(w67,2*n*B(n))
        y=F(w74,n*comb(2*n-1,n-1))
        z=F((-1)**k*w78,n*n*B(n)**2)
        if x.denominator!=1 or x<=0 or y.denominator!=1 or y.numerator%2!=1 or (n>1 and (z.denominator!=1 or z<=0)):
            raise ArithmeticError((n,x,y,z))


if __name__ == "__main__":
    integer_sums()
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43):
        if p>3:
            sum65(p)
        sum61(p)
        sum69(p)
        trinomial_sums(p)
        dilation(p)

    if SEEN != set(KNOWN):
        raise ArithmeticError(("Expected mismatches missing", set(KNOWN)-SEEN))
    print("All other scanned comparisons passed, including the half-cutoff control.")
