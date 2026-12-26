"""Small integer checks for the 2019 author copy, Conjectures 20, 26, 27, 45, 68, 76 and 99.

Run with Python 3.8 or newer. No third-party dependencies. The assertions
check individual residues only. They imply no identity for all primes.
"""
from math import comb


def symbol(a, p):
    """Legendre symbol for the odd primes used below, allowing p to divide a."""
    r = pow(a, (p - 1) // 2, p)
    return -1 if r == p - 1 else r


def w(n):
    # The j=0 term is -1. For j > 0 the quotient is twice Catalan(j-1).
    return -1 + sum(comb(n, 2*j) * comb(2*j, j) // (2*j-1)
                    for j in range(1, n//2 + 1))


def domb(n):
    return sum(comb(n, k)**2 * comb(2*k, k) * comb(2*n-2*k, n-k)
               for k in range(n+1))


def apery(n):
    return sum(comb(n, j)**2 * comb(n+j, j)**2 for j in range(n+1))


def check_edges():
    # Theorem 14.3 excludes 3,13,47. Theorem 14.4 excludes 5,13.
    # In 27(i) there is no right-hand branch at 5.
    for base,p,expected in [(8,3,7),(8,13,0),(8,47,0),(-27,13,0)]:
        lhs = sum(comb(2*k,k)**2 * comb(3*k,k)*pow(base,-k,p*p)
                  for k in range(p)) % (p*p)
        assert lhs == expected
        print(f"SUN19-{26 if base==8 else 27:03d}(i) p={p}, base={base}, residue={lhs} mod {p*p}")
    for p, bases in [(5,(-8,64,-512,648)), (7,(16,256,-144)), (11,(1,4096,81,-3969))]:
        def term(b,k):
            c = comb(2*k,k)
            return c**2 * (comb(4*k,2*k) if b in (648,-144,81,-3969) else c)
        def sign(b):
            if b == -512:
                return symbol(2,p)
            return symbol(-1,p) if b in (256,1,81) else 1
        vals = [sign(b)*sum(term(b,k)*pow(b,-k,p**3) for k in range(p)) % (p**3)
                for b in bases]
        if p == 11:
            assert vals == [1095,1095,1095,236]
        else:
            assert len(set(vals))==1
        print(f"SUN19-020 sample p={p}, residues={vals} mod {p**3}")


def check45():
    def polynomial(n,x):
        return sum(comb(2*j,j)**2 * comb(2*n-2*j,n-j)*x**(n-j)
                   for j in range(n+1))
    for p,expected in [(7,21),(11,22),(13,143)]:
        lhs = sum((7*k-24)*comb(2*k,k)*polynomial(k,196)*pow(3200,-k,p*p)
                  for k in range(p)) % (p*p)
        rhs = -24*symbol(6,p) % (p*p)
        assert (lhs,rhs) == (expected,24) and lhs != rhs
        print(f"SUN19-045(ii) p={p}, sum={lhs}, printed RHS={rhs} mod {p*p}")


def check68():
    for p, expected in [(3, 8), (11, 82)]:
        total = sum((8*k+9)*w(k)**2 for k in range(p))
        assert total % p == 0
        lhs = total // p % (p*p)
        rhs = (24+10*symbol(-1,p)-9*symbol(p,3)-18*symbol(3,p)) % (p*p)
        assert (lhs, rhs) == (expected, 5) and (lhs-rhs) % p == 0
        print(f"SUN19-068(ii) p={p}, sum/p={lhs}, printed RHS={rhs} mod {p*p}")


def check76():
    for p, expected in [(5, 5), (13, 0)]:
        sums = tuple(sum(domb(k)*pow(base, -k, p*p) for k in range(p)) % (p*p)
                     for base in (1, 64))
        assert sums == (expected, expected)
        print(f"SUN19-076 p={p}, bases 1 and 64 give {sums} mod {p*p}")


def check99():
    for p, x, y, expected in [(19, 2, 1, (317, 355)), (31, 4, 1, (4, 66))]:
        assert p == x*x + 15*y*y and p % 15 in (1, 4)
        v, v_next = 2, 7
        total = 0
        for k in range(p):
            total += apery(k)*v
            v, v_next = v_next, 7*v_next-v
        lhs = total % (p*p)
        rhs = (8*x*x - 2*p) % (p*p)
        assert (lhs, rhs) == expected
        print(f"SUN19-099(i) p={p}, sum={lhs}, printed RHS={rhs} mod {p*p}")


if __name__ == "__main__":
    check_edges()
    check45()
    check68()
    check76()
    check99()
