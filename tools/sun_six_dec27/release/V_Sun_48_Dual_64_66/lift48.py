"""Finite checks for the product correction in Sun 48. Python 3.10+.
Run python3 lift48.py [maximum_prime]. No nonstandard dependencies.
"""
from math import comb, isqrt
from sys import argv


def evaluate(p, first):
    h, q = p // 2, p**2
    inv = lambda n: pow(n, -1, q)
    # X^2, Y/X, S, T, Xu. This avoids adjoining square roots.
    if first:
        x, m = -2, 96
        square, ratio, S, T, Xu = 3*inv(4), 0, -inv(2), 1, inv(2)
    else:
        x, m = inv(2), 14
        square, ratio, S, T, Xu = -63, inv(9), 8, -4*inv(3), 6
    V, U = 16*x*inv(m) % q, 64*inv(m) % q
    B = (1-V) % q
    XY, ST = square*ratio % q, S*T % q
    assert (square+S*S-1) % q == (square*ratio**2+T*T-1) % q == 0
    assert (B*XY-1-V+U) % q == (B*ST+U) % q == 0
    assert (Xu*(1+XY-ST)-S*XY-square*T) % q == 0
    # Legendre polynomial and logarithmic-coordinate derivative, both
    # divided by X^(h mod 2). Evaluated directly from Rodrigues' formula.
    parity = h % 2
    a = b = c = 0
    for j in range(h//2+1):
        coeff = (-1)**j * comb(h, j) * comb(2*h-2*j, h)
        term = coeff * pow(2, -h, q) * pow(square, h//2-j, q) % q
        a += term
        b += term * pow(ratio, h-2*j, q)
        c += term * (h-2*j)
    assert a % p == 0 and c % p != 0
    target = -(-1)**h * inv(2) if first else 3*inv(8)
    assert (pow(square, parity, q)*a*c - p*target) % q == 0
    # Averages of (r+d xi)^k by expanding moments of the symmetric average.
    r, d = (1-XY)*inv(2) % p, ST*inv(2) % p
    z = V*inv(B) % p
    assert (r+d+z) % p == 0
    moment = [comb(2*j, j)*pow(4, -j, p) % p for j in range(h//2+1)]
    weights = [comb(h, j) % p for j in range(h+1)]
    inner = [0]
    for j in range(1, h+1):
        inner.append((inner[-1]+pow(z, j, p)*pow(j*weights[j], -1, p)) % p)
    R = 0
    for k in range(h+1):
        avg = sum(comb(k, 2*j)*pow(r, k-2*j, p)*pow(d, 2*j, p)*moment[j]
                  for j in range(k//2+1)) % p
        R += weights[k]**2 * avg * inner[h-k]
    assert (R*c+(-1)**h*pow(S, p-2, p)*Xu*b) % p == 0
    # Direct convolution independent of the polynomial calculations.
    central = [comb(2*n, n) % q for n in range(p)]
    L = [i*i % q for i in central]
    D = [i*pow(x, n, q) % q for n, i in enumerate(central)]
    direct = sum(central[n]*pow(m, -n, q)*sum(i*j for i,j in zip(L,D[n::-1]))
                 for n in range(p)) % q
    assert (pow(B,-h,q)*direct - pow(square, parity, q)*a*b
            + p*inv(2)*pow(V,h,p)*R) % q == 0
    assert direct == 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable all checks.")
    last = int(argv[1]) if len(argv)>1 else 199
    totals = [0, 0]
    for p in range(5,last+1,2):
        if any(p % d == 0 for d in range(3,isqrt(p)+1,2)):
            continue
        for k, active in enumerate((p % 6 == 5, p % 7 in (3,5,6))):
            if active:
                evaluate(p,k == 0)
                totals[k] += 1
    print(f"p <= {last}, passed (-2,96) = {totals[0]}, (1/2,14) = {totals[1]}")

