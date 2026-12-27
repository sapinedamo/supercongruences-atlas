"""Independent checks for the higher-precision cubic Franel proposition.

Run with Python 3 and SymPy. All primes, heights, offsets and multipliers
are specified below. These checks do not enter the proof.
"""
from functools import lru_cache
from math import gcd
from sympy import Symbol, cancel, diff, I, sqrt, simplify

def check_pencil():
    k, t = Symbol('k'), Symbol('t')
    x, y = 1+t, 1+k*t
    v, L, M = 2*k-1, k*k-k+1, k*(2-k)
    A = ((k-2)*(k-1)**2, k*k*(1-2*k), 1+k)
    B = ((1-k)*(2*k-1), k*(1-k*k), M)
    Z = (L/t+M)/B[0]
    H = tuple(C/B[0] for C in A+B)
    Y = tuple(1-h/Z for h in H)
    R = (2*x-y)*(2*y-1)*(2-x)/(x*y)
    def check(r):
        assert cancel(r) == 0, r
    check(x*y*(1-R)-2*t*t*(L+M*t))
    check(Z-1-L*x/(t*B[0]))
    check(t/(x*y*(1-R))+diff(Z,t)/Z/(2*L))
    check(diff(v,k)/(v*v+3)-1/(2*L))
    for factor, Yi in zip((2*x-y, 2*y-1, 2-x, x, y, 1), Y):
        check(factor-Yi/Y[5])
    for h, hv in zip(H, (-(v-3)*(v-1)/(4*v), (v+1)**2/(2*(v-1)),
                        -(v+3)/(v*(v-1)), 1, (v+1)*(v+3)/(4*v),
                        (v-3)*(v+1)/(2*v*(v-1)))):
        check(h-hv)
    eta = (1+I*sqrt(3))/2
    W = (k-eta)/(k-1+eta)
    assert simplify(diff(W,k)/W-(2*eta-1)/L) == 0
    for h in H:
        assert simplify(h.subs(k, eta)-1) == 0
    # Polynomial of the five finite preimages of mu_6.
    assert simplify(((k-eta)**6-(k-1+eta)**6).expand()
                    +3*(2*eta-1)*k*(k-1)*(k-2)*(2*k-1)*(k+1)) == 0
    print('Pencil, three linear factors, coordinates, differential, six functions, cyclotomic preimages: OK')

def val(m,p):
    e = 0
    while m%p == 0:
        e += 1
        m //= p
    return e

def check_three():
    left = [max(val(2*q+1,3)+val(k,3) for k in range(1,2*q+1))
            for q in range(1,5)]
    right = [max(val(2*q+1,3)+val(q+d+1,3) for q in range(d))
             for d in range(1,5)]
    assert left == [1,1,1,3] and right == [0,1,1,2]
    print('Two bounds at the ramified prime, small cases:', left, right)

@lru_cache(maxsize=None)
def row(k):
    # a=x/y, b=y. Each factor has coefficients binomial(k,j)*(-2)^j
    # after extracting (-1)^k. Use exact integer recurrence.
    r = [1]
    for j in range(1,k+1):
        r.append((-2*(k-j+1)*r[-1])//j)
    return r

def s(n,i,j,m):
    z = 0
    for k in range(n):
        r = row(k)
        h0, h1 = max(0,-i,-i-j), min(k,k-i,k-i-j)
        z += (-1)**k*sum((r[h]%m)*(r[h+i]%m)*(r[h+i+j]%m)
                         for h in range(h0,h1+1))
    return z%m

def check_congruences():
    offsets = ((0,0), (1,0), (0,-1), (1,-2), (-1,2), (-2,1), (1,1))
    for p,e in ((3,4),(5,3),(7,2),(11,1),(13,1),(17,1),(19,1)):
        chi = 0 if p==3 else (1 if p%3==1 else -1)
        count = 0
        for h in range(e+1):
            for a in (1,2,3,4):
                n = a*p**h
                if p*n > 730 or a%p==0:
                    continue
                for i,j in set(offsets+tuple((r*p**h,s*p**h) for r,s in offsets)):
                    if max(abs(i),abs(i+j),abs(j)) >= n:
                        continue
                    m = p**(2+2*val(gcd(n,i,j),p))
                    z = (s(p*n,p*i,p*j,m)-chi*s(n,i,j,m))%m
                    assert z==0, (p,n,i,j,m,z)
                    count += 1
        print(f'p={p}, max v_p(n)={e}, verified {count} coefficient congruences')
    row.cache_clear()

if __name__ == '__main__':
    check_pencil()
    check_three()
    check_congruences()
