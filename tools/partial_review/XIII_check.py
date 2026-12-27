"""Exact finite checks of the three statements and intermediate evaluations.
Python >= 3.9, no external dependencies.  Run with assertions enabled.
"""
from math import comb, isqrt
from fractions import Fraction as F


def primes(n):
    return [p for p in range(3, n + 1, 2)
            if all(p % j for j in range(2, isqrt(p) + 1))]


def transform(d, B, n):
    def A(k):
        return {2: comb(2*k, k)**2, 3: comb(2*k, k)*comb(3*k, k),
                4: comb(2*k, k)*comb(4*k, 2*k),
                6: comb(3*k, k)*comb(6*k, 3*k)}[d]
    return sum((-1)**k*comb(n, k)*B**(n-k)*A(k) for k in range(n + 1))


def sequence(d, B, n):
    G = [1, B - B*(d-1)//(d*d)]
    for k in range(1, n):
        q, r = divmod((2*B*k*(k+1)+G[1])*G[k] - B**2*k*k*G[k-1], (k+1)**2)
        assert not r
        G.append(q)
    for k in range(81):
        assert G[k] == transform(d, B, k), (d, k)
    return G


def towers(d, B, limit=6600):
    G = sequence(d, B, limit)
    count = [0, 0]
    for p in primes(113):
        inert = {3: p % 3 == 2, 4: p % 8 in (5, 7), 6: p % 4 == 3}[d]
        if (d, p) in ((4, 3), (6, 5)):
            for n in range(p, 1 + limit//p, p):
                assert (G[p*n]-G[n]) % (p*p) == 0
                assert (G[p*n-1]-G[n-1]) % (p*p) == 0
        for m in sorted({1, 2, 3, 5, 7, 9, p, 2*p, 3*p}):
            r = 0
            while m*p**(r+1) <= 2*limit+1:
                r += 1
                n = m*p**r
                if n <= limit:
                    assert (G[n]-G[n//p]) % p**(2*r) == 0, (d, p, m, r, 'A')
                    count[0] += 1
                if inert and r >= 2 and m % 2:
                    assert (G[(n-1)//2]-p*p*G[(n//(p*p)-1)//2]) % p**(2*r-1) == 0, (d, p, m, r, 'B')
                    count[1] += 1
    print(f'd={d}, index <= {limit}, odd primes <= 113: A={count[0]}, B={count[1]}')


def zero(x, q):
    return x.numerator % q == 0 and x.denominator % q != 0


def midpoint(bound=401):
    G = sequence(2, 16, bound//2)
    E = [1]
    for j in range(1, bound//2+1):
        E.append(-sum(comb(2*j, 2*k)*E[k] for k in range(j)))
    count = [0, 0]
    for p in primes(bound):
        if p == 3:
            continue
        h = (p-1)//2
        l = h//2
        T = comb(h, l)**2
        S = F(G[h], 16**h)
        W, term, coeff, whip = F(1), F(1), F(0), F(1)
        H2 = [F(0)]
        for k in range(1, h+1):
            j = k-1
            term *= F((j-h)*(3*j-3*h+p)*(3*j-3*h+2*p), k*(3*k-p)*(3*k+p))
            W += term
            H2.append(H2[-1]+F(1, k*k))
            whip *= F((j-h)*(j+h+1)*(2*j+1), 2*k**3)
            coeff += whip*H2[-1]
        L2 = sum((-1)**k*comb(h, k)**3*H2[k] for k in range(h+1))
        assert zero(coeff-L2, p)
        assert zero(W-S-p*p*(F(1,9)+F((-1)**h,36))*L2, p**3)
        if h % 2:
            assert W == 0
            assert coeff == -F(16**l, h*h*comb(2*l, l)**2)
            assert zero(L2+F(4,T), p)
            rhs = F(p*p,3*T)
        else:
            W0 = F(T, 2**(p-1))
            exact = F(1)
            for k in range(l):
                exact *= F(9*(2*k+1)*(2*k+1-p), 2*(3*k+3-p)*(6*k+6+p))
            assert W == exact
            assert coeff == W0*(H2[l]/2-H2[h])
            assert zero(W/W0-1-p*p*H2[l]/36, p**3)
            assert zero(H2[l]-4*E[(p-3)//2], p)
            rhs = 2**(p-1)*T*(1-F(p*p*E[(p-3)//2],6))
        assert zero(G[h]-rhs, p**3), (p, 'C')
        count[h % 2] += 1
    print(f'5 <= p <= {bound}: C split={count[0]}, inert={count[1]}')
    print('Defining transforms at indices 0 to 80: 324 comparisons across four signatures')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    for pair in ((3,27), (4,64), (6,432)):
        towers(*pair)
    midpoint()

rows = [(8,7,3,-2,28,3,-5), (54,7,2,-3,63,5,-33), (-44,14,3,-11,154,15,-2),
        (-108,38,7,-3,342,25,-6), (243,133,26,-3,133,8,-255),
        (-972,602,85,-3,5418,263,-15), (-5292,4154,481,-3,261702,10177,-330)]


def weighted(limit=251):
    from math import factorial as fac
    def direct(n):
        return sum(comb(n,3*j)*(-3)**(n-3*j)*fac(3*j)//fac(j)**3 for j in range(n//3+1))
    def g(j):
        return fac(6*j)//(fac(3*j)*fac(j)**3)
    w = [comb(2*n,n)*direct(n) for n in range(limit)]
    c = [g(n) for n in range(2*limit)]
    count, blocks, exceptional, polys = 0, 0, [], 0
    for p in primes(limit):
        if p == 3:
            continue
        q = p*p
        if 5 < p <= 71:
            h = (p-1)//2
            coeffs = [0]*(p+h+1)
            def add_y(power,offset,coeff):
                for i in range(power+1):
                    coeffs[offset+i] += coeff*comb(power,i)*12**i
            for j in range(h+1):
                if 3*j > h:
                    add_y(h+p-3*j,3*j,c[j])
                    continue
                e = (c[j+p]*pow(c[p],-1,q)-c[j]) % q
                add_y(h-3*j,3*j,3*pow(2,-1,q)*c[j])
                add_y(h-3*j,p+3*j,6*c[j]+2*e)
                add_y(h+p-3*j,3*j,-pow(2,-1,q)*c[j])
            assert all((a-(w[i] if i<p else 0)) % q == 0 for i,a in enumerate(coeffs)), p
            polys += 1
        for b,A,C,s,T,V,S in rows:
            if not b % p:
                continue
            z = pow(b,-1,q)
            lhs = sum((A*k+C)*w[k]*pow(z,k,q) for k in range(p))%q
            assert lhs == C*p*pow(s,(p-1)//2,p)%q, (b,p,lhs)
            count += 1
            if p == 5 or (b+12)%p == 0:
                exceptional.append((b,p,lhs))
                continue
            x = pow(b+12,-3,p**3)
            eps = 1 if pow(S,(p-1)//2,p)==1 else -1
            for n in (1,2):
                def partial(m):
                    return sum((T*k+V)*c[k]*pow(x,k,p**3) for k in range(m))
                assert (partial(n*p)-p*eps*partial(n))%p**3 == 0, (n,p,b)
                blocks += 1
    print(f'D at 5 <= p <= {limit}: {count} sums, {blocks} block comparisons')
    print(f'Polynomial transformation at 7 <= p <= 71: {polys} primes')
    print('Exceptional triples (b,p,residue):',exceptional)

if __name__ == '__main__':
    weighted()


def sextic(bound=401):
    from math import factorial as fac
    count = 0
    for p in primes(bound):
        if p <= 3 or p%4 != 3:
            continue
        h = (p-1)//2
        l = h//2
        r = (p//6)//2
        eta = -1 if p%3 == 2 else 1
        q = p**3
        x = pow(1728,-1,q)
        S = sum(fac(6*k)//fac(3*k)//fac(k)**3*pow(x,k,q) for k in range(p))
        L = 4**(h-1)*(fac(r)*fac(h-1-r))**2
        assert (L*comb(2*l,l)**2 + 3*eta) % p == 0
        assert (36*S+5*p*p*L) % q == 0
        assert (12*comb(2*l,l)**2*eta*S - 5*p*p) % q == 0
        count += 1
    print(f'E at 7 <= p <= {bound}: {count} inert primes, including 11')


if __name__ == '__main__':
    sextic()
def full_chain(bound=401):
    """Verify all four inert terms and the two Hasse Hessians directly."""
    from math import factorial as f
    def W(n):
        return sum(comb(n,3*j)*(-3)**(n-3*j)*f(3*j)//f(j)**3 for j in range(n//3+1))
    quart = [f(4*k)//f(k)**4 for k in range(bound)]
    sext = [f(6*k)//(f(3*k)*f(k)**3) for k in range(3*bound)]
    w = [comb(2*k,k)*W(k) for k in range(bound)]
    total = 0
    for p in primes(bound):
        if p%4 != 3 or p in (3,11):
            continue
        q = p**3
        eta = -1 if p%3 == 2 else 1
        chi = 1 if pow(33,(p-1)//2,p)==1 else -1
        l = (p-3)//4
        K = comb(2*l,l)**2
        def evaluation(seq,b,i=0):
            x = pow(b,-1,q)
            return sum(k**i*seq[k]*pow(x,k,q) for k in range(p))%q
        s6 = evaluation(sext,66**3)
        s4 = evaluation(quart,648)
        sw = evaluation(w,54)
        if p == 7:
            print('p=7 raw residues (66^3,648,W54)',s6,s4,sw)
        else:
            b6 = chi*K*1331*pow(33*1323,-1,p)%p
            b4 = 9*K*pow(49,-1,p)%p
            assert (evaluation(sext,66**3,2)-2*b6)%p==0
            assert (evaluation(quart,648,2)-2*b4)%p==0
            # Interpolate row zero at the three adjacent sextic blocks.
            f0,f1,f2 = [evaluation(sext[p*j:],66**3)*pow(sext[j],-1,q)%q for j in (0,1,2)]
            c2 = (f2-2*f1+f0)*pow(2,-1,q)%q
            c1 = (f1-f0-c2)%q
            assert all(c%(p*p)==0 for c in (f0,c1,c2))
            z = pow(54,-1,q)
            y = 1+12*z
            chi11 = 1 if pow(11,(p-1)//2,p)==1 else -1
            closed = chi11*(f0+2*z*c1+(2*z*y*pow(3,-1,q)+4*z*z)*c2)%q
            assert (36*K*closed+13*eta*p*p)%q==0, ('closed',p)
            assert (9*K*(sw-closed)-eta*p*p)%q==0, ('correction',p)
            h = (p-1)//2
            assert sum(w[k]*pow(z,k,p)*pow(k+1,-1,p) for k in range(h+1))%p==0
            u = [0,1]
            for n in range(1,h):
                u.append((-3*(3*n*n+3*n+1)*u[n]-27*n*n*u[n-1])*pow(n+1,-2,p)%p)
            S = 3*sum(comb(2*k,k)*u[k]*pow(z,k,p) for k in range(h+1))%p
            assert (sw-closed-18*eta*p*p*z*S)%q==0, ('companion',p)
            assert ((1+36*z+432*z*z)*evaluation(w,54,2)*S+12*eta*z)%p==0

        assert (12*121*chi*K*s6-65*p*p)%q==0,(6,p)
        assert (36*K*s4+5*p*p)%q==0,(4,p)
        assert (4*eta*K*sw+p*p)%q==0,('W',p)
        total+=1
    print('Full inert chain, primes through',bound,'excluding 3,11:',total)


if __name__ == '__main__':
    full_chain()
