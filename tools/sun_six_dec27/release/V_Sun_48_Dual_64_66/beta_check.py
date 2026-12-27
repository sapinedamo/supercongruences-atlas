"""Independent CPU checks of the two contributions to the beta criterion.

Use Python 3.8+ and no external packages. Pass an optional inclusive bound.
All arithmetic is exact. The direct calculation uses the three-term
recurrence for the Delannoy polynomials over Z/(p^3).
"""
import argparse


def inert_primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytes(1 + (limit - i * i) // i)
    return [p for p in range(5, limit + 1, 6) if sieve[p]]


def check(p):
    m = (p - 2) // 3
    a = 2*m + 1
    inv = [0, 1]
    for i in range(2, p):
        inv.append((- (p//i) * inv[p % i]) % p)
    def choose_row(n):
        row = [1]
        for k in range(1, n+1):
            row.append(row[-1] * (n-k+1) * inv[k] % p)
        return row
    c = choose_row(m)
    d = choose_row(a)
    B = inv[(m+1) * d[m] % p]
    h = [0]
    for i in range(1, m+1):
        h.append((h[-1]+inv[i]) % p)
    # Integrate A(2) and J(-1) directly.
    A = J = 0
    for j in range(m+1):
        A += c[j] * (h[m]-h[j]) * pow(-2,j,p) * inv[m+1+j]
        J += c[j] * inv[m+1+j]**2
    A = A * pow(2,m+1,p) % p
    J %= p
    # Independently take the coefficients of the beta moment formula.
    F = [0] + [d[i] * inv[c[i]] * inv[i] % p for i in range(1,m+1)]
    C = D = 0
    left = right = 0
    for i in range(1, m+1):
        left = (left + F[i]) % p
        right = (inv[2] * ((-1)**i * inv[i] - right)) % p
        C += left * d[m-i]
        D += right * d[m-i]
    C %= p
    D %= p
    assert (C * B * pow(2, m+1, p) - A) % p == 0
    assert (D * B * pow(2, m+1, p) - J) % p == 0
    # Direct original sum via recurrence for d_k.
    R = p**3
    x = -pow(3,-1,R) % R
    b = u = 1
    v = 0
    total = 1
    for k in range(1,p):
        ik = pow(k,-1,R)
        b = b * (x-k+1) * ik % R
        v,u = u, ((2*x+1) * u + (k-1) * v) * ik % R
        total = (total + b*u) % R
    assert (9 * total - 2 * p*p * B * (C+D)) % R == 0
    diff = 0
    first = second = 0
    for j in range(m):
        first = (first+d[j]) % p
        second = (second*inv[2]+(-1)**j*d[j]) % p
        diff += (first-second)*F[m-j]
    assert (C + D - diff) % p == 0
    h = p//2
    b = choose_row(h)
    S = sum(b[i]*inv[i]*inv[c[i]] for i in range(1,m+1))
    alt = sum(b[i]*inv[i]*(-1)**i for i in range(1,m+1))
    H = sum(inv[1:h+1])
    assert (2*A-B*(S-alt)) % p == 0
    assert (J+B*(H+alt)) % p == 0
    assert (S-3*alt-2*H) % p == 0
    r = p//6
    left_tail = sum(inv[1:a+1])+sum((-1)**j*d[j]*inv[j] for j in range(1,r+1))
    right_tail = 2*(-1)**r*sum((-1)**j*b[j]*inv[2*j+1] for j in range(r+1))
    assert (right_tail-alt-H) % p == 0
    assert (left_tail-3*right_tail-S+3*alt+2*H) % p == 0
    assert (C + D) % p == 0, p


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('limit', type=int, nargs='?', default=10000)
    args = parser.parse_args()
    primes = inert_primes(args.limit)
    for p in primes:
        check(p)
    print(f'Checked {len(primes)} inert primes, 5 <= p <= {args.limit}.')
