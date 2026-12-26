"""Finite tests of Z.-W. Sun (2019), 71 and 75(i). Run with Python 3.9+.
Default: independent CPU check. --cuda requires PrimeLabCUDA's primelab
module on PYTHONPATH, and the compiled trinomial_81 executable as next argument. No automatic CPU fallback.
"""
from math import comb, isqrt
import json
import sys


def primes_cpu(n):
    for x in range(7, n + 1, 2):
        if all(x % d for d in range(3, isqrt(x) + 1, 2)):
            yield x


def chi(a, p):
    return 1 if pow(a, (p-1)//2, p) == 1 else -1


def rhs(p, d):
    if chi(-d, p) == -1:
        return 0
    for u in (1, d//3 if d == 6 else 3):
        for x in range(1, isqrt(p//u)+1):
            if (d//u)*isqrt((p-u*x*x)//(d//u))**2 == p-u*x*x:
                return (1 if u == 1 else -1)*(4*u*x*x-2*p)
    raise ValueError((p, d))


def direct(p):
    m = p**3
    def t(k, b, c):
        return sum(comb(k, 2*j)*comb(2*j, j)*b**(k-2*j)*c**j
                   for j in range(k//2+1))**3 % m
    v = [0]*9
    for k in range(p):
        a, b, c = t(k, 2, 3), t(k, 2, 9), t(k, 22, 441)
        for i, (t3, z, w) in enumerate(((a,8,1), (a,-64,1), (b,-64,1), (b,512,1),
                (a,8,3*k+2), (a,-64,3*k+1), (c,(-80)**3,1), (c,16**3,1),
                (c,(-80)**3,126*k+31))):
            v[i] = (v[i]+w*t3*pow(z,-k,m)) % m
    return v


def check(p, values):
    a, b = rhs(p,6), rhs(p,15)
    targets = [a*chi(3,p), a, a, a*chi(3,p), p*(3*chi(3,p)-1),
               p*chi(-2,p), b*chi(-1,p), b*chi(5,p), 31*p*chi(-5,p)]
    misses = []
    for j, (v,w) in enumerate(zip(values,targets)):
        m = p**(3 if j == 5 and p <= 1447 else 2)
        if (int(v)-w) % m:
            misses.append((p,j,int(v)%m,w%m))
            if j == 5 and (int(v)-w) % p**2 == 0:
                continue
            if p == 7 and j in (6,7) and int(v)%49 == 7:
                continue
            raise ValueError((p, j, int(v), w, m))
    return misses


def cpu():
    ps = list(primes_cpu(101))
    failures = [f for p in ps for f in check(p, direct(p))]
    print(json.dumps(dict(cpu_direct=len(ps), max_prime=ps[-1], first=failures[:3], failures=len(failures))))


if __name__ == "__main__" and "--cuda" not in sys.argv:
    cpu()
elif __name__ == "__main__":
    import subprocess
    from primelab import primes

    ps, receipt = primes(7,50000)
    assert receipt["backend"] == "cuda" and receipt["fallback"] is False
    assert ps == list(primes_cpu(50000))
    output = subprocess.run([sys.argv[sys.argv.index('--cuda')+1]],
            input=' '.join(map(str,ps)), text=True, stdout=subprocess.PIPE,
            check=True).stdout
    rows = [list(map(int,line.split())) for line in output.splitlines()]
    assert len(rows) == len(ps) and all(len(r)==9 for r in rows)
    failures = [f for p,row in zip(ps,rows) for f in check(p,row)]
    for p, row in zip(ps,rows):
        if p <= 101:
            assert list(row) == direct(p)
    print(json.dumps(dict(sieve=receipt, kernel="trinomial_81.cu", primes=len(ps),
          max_prime=ps[-1], mod_p3_column_5=sum(p<=1447 for p in ps),
          mod_p2_or_better=9*len(ps), direct_vectors=sum(p<=101 for p in ps),
          prime_list_cpu_match=True, first=failures[:3],
          failures_by_column=[sum(f[1]==j for f in failures) for j in range(9)])))
