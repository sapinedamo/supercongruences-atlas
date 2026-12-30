"""Replay the five bounded tests in docs/RECOVERY_44.md with Python 3.9+."""
from fractions import Fraction
from math import comb, isqrt


def primes(bound):
    return [p for p in range(2, bound + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def legendre(a, p):
    r = pow(a, (p - 1) // 2, p)
    return -1 if r == p - 1 else r


def trinomial(b, c, limit):
    values = [1, b]
    for k in range(1, limit):
        num = (2*k+1)*b*values[k] - k*(b*b-4*c)*values[k-1]
        q, r = divmod(num, k+1)
        assert r == 0
        values.append(q)
    return values


def checks():
    ps = primes(251)
    B = [comb(2*k, k) for k in range(252)]
    # Sun 38(ii), squared inner coefficients and the original outer weight.
    total = 0
    for k in range(101):
        inner = sum(Fraction(5**j * (B[j]*B[k-j])**2, comb(k, j))
                    for j in range(k+1))
        total = 576*total + (28*k+5)*B[k]*inner
        divisor = (k+1)*comb(2*k+1, k)
        assert (total/divisor).denominator == 1, ('38', k+1)
    print('38: 101 lengths')

    P = [sum(B[j]**2 * B[k-j]*196**(k-j) for j in range(k+1)) for k in range(252)]
    T = trinomial(4, -3, 251)
    C = trinomial(2, 3, 251)
    U, V = [0, 1], [2, 24]
    for k in range(2, 252):
        for seq in (U, V):
            seq.append(24*seq[-1] + 3*seq[-2])
    counts = dict.fromkeys(['45','69','71','98'], 0)
    for p in ps:
        if p == 2:
            continue
        mod, h = p*p, (p-1)//2
        if p != 5:
            lhs = sum((7*k-24)*B[k]*P[k]*pow(3200,-k,mod) for k in range(p))
            assert (lhs + 24*p*legendre(6,p)) % mod == 0, ('45', p)
            counts['45'] += 1
        if p > 3 and p % 3 == 1:
            x = next(x for x in range(-isqrt(p), isqrt(p)+1)
                     if x % 3 == 1 and (p-x*x) % 3 == 0 and
                     3*isqrt((p-x*x)//3)**2 == p-x*x)
            lhs = sum(B[k]*T[2*k]*pow(16,-k,mod) for k in range(h+1))
            rhs = legendre(-1,p)*(2*x-p*pow(2*x,-1,mod))
            assert (lhs-rhs) % mod == 0, ('69',p)
            counts['69'] += 1
        if p > 3:
            lhs = sum((3*k+1)*C[k]**3*pow(-64,-k,mod) for k in range(p))
            assert (lhs-p*legendre(-2,p)) % mod == 0, ('71',p)
            counts['71'] += 1
        if p % 12 == 5:
            x = next(x for x in range(1,isqrt(p)+1) if isqrt(p-x*x)**2 == p-x*x)
            y = isqrt(p-x*x)
            c = legendre(x*y,3)*x*y
            terms = [B[k]**2*comb(3*k,k)*pow(-72,-k,mod) for k in range(p)]
            s = sum(terms[k]*U[k] for k in range(p))
            t = sum(terms[k]*V[k] for k in range(p))
            assert (7*s+4*c) % mod == 0 and (t-16*c) % mod == 0, ('98',p)
            counts['98'] += 1
    print('Primes through 251:', counts)



def other_branches():
    # Independent checks of two readings suggested by the conflicting formulas.
    counts = [0, 0]
    nmax = 251
    B = [comb(2*n,n) for n in range(nmax)]
    A = [sum(comb(n,j)**2 * comb(n+j,j)**2 for j in range(n+1))
         for n in range(nmax)]
    v = [2,7]
    for n in range(2,nmax):
        v.append(7*v[-1]-v[-2])
    b = [sum(B[j]*comb(3*j,j)*comb(n,3*j)*comb(n+j,j)*(-3)**(n-3*j)
             for j in range(n//3+1)) for n in range(nmax)]
    for p in primes(nmax):
        if p % 15 in (1,4):
            x = next(x for x in range(1,isqrt(p)+1)
                     if 15*isqrt((p-x*x)//15)**2 == p-x*x)
            s = sum(A[k]*v[k] for k in range(p))
            assert (s-8*x*x+4*p) % (p*p) == 0, ('99',p)
            counts[0] += 1
        if p % 24 in (13,17,19,23):
            mod = p*p
            # The k=p-1 term has the integer Catalan factor B[k]/(k+1).
            K = sum((B[k]//(k+1))*B[k]*comb(3*k,k)*pow(216,-k,mod)
                    for k in range(p))
            e = legendre(p,3)
            q = sum(k*k*b[k]*pow(9,-k,mod) for k in range(p))
            t = sum(k**3*b[k]*pow(9,-k,mod) for k in range(p))
            assert (32*q-4*e*K+(1+16*e)*p) % mod == 0, ('193 quadratic',p)
            assert (64*t+12*e*K-(3+8*e)*p) % mod == 0, ('193 cubic',p)
            counts[1] += 1
    print('99 split primes and 193 inert primes through 251:', counts)



def check_harmonic_source():
    # Bernoulli recurrence: sum_{j=0}^n binom(n+1,j) B_j = 0 for n >= 1.
    bernoulli = [Fraction(1)]
    for n in range(1,43):
        bernoulli.append(-sum(comb(n+1,j)*b for j,b in enumerate(bernoulli))/(n+1))
    for p in primes(47):
        if p <= 3:
            continue
        h = h2 = h3 = Fraction(0)
        sums = [Fraction(0) for _ in range(7)]
        for k in range(1,p):
            old_h = h
            h += Fraction(1,k)
            h2 += Fraction(1,k*k)
            h3 += Fraction(1,k**3)
            b = comb(2*k,k)
            for i, base in enumerate((1,2,3,4)):
                sums[i] += b*h2/(k*base**k)
            sums[4] += Fraction(b,k)*(3*old_h+Fraction(1,k))
            sums[5] += (3*h-Fraction(1,k))/(k*k*b)
            sums[6] += Fraction(p*(-1)**(k-1),k**3*b)*(5*h3+Fraction(1,k**3))
        hp, bp = h/p**2, bernoulli[p-5]*p*p
        F = Fraction
        targets = [F(2,3)*hp+F(76,135)*bp, -F(3,16)*hp+F(479,1280)*bp,
                   -F(8,9)*hp+F(268,1215)*bp, -F(3,2)*hp+F(7,80)*bp,
                   -2*p*hp+F(18,5)*p*bp, -2*hp-F(2,5)*bp, 2*bernoulli[p-5]]
        for i, (s,t,d) in enumerate(zip(sums,targets,(3,3,3,3,4,3,1))):
            assert (s-t).numerator % p**d == 0, ('53',p,i)
        if p == 5:
            assert sums[5]-targets[5] == F(34375,3024)
    print('53: all seven source formulas at the 13 primes from 5 to 47')


if __name__ == '__main__':
    checks()
    other_branches()
    check_harmonic_source()
