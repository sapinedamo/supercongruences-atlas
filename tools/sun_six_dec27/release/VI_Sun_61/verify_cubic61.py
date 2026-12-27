"""Independent checks for the cubic normalization of the Catalan sum.
Run under Python 3.10+ with SymPy. None of the checks enter the proof.
"""
from fractions import Fraction as Fr
from itertools import combinations
from sympy import symbols, cancel, diff

indices = (-1, 0, 1, 2, 3, 4)  # vertical + and - are labelled 3 and 4
b = {i: (1,i) if i<=2 else (0,1) for i in indices}
z = {i: 1 if i<4 else -1 for i in indices}
c = dict(zip(indices,(1,-1,-1,1,0,0)))
tau = dict(zip(indices,((0,0),(0,5),(0,-5),(0,0),(-2,0),(2,0))))

def det(x,y):
    return x[0]*y[1]-y[0]*x[1]

def D(i,j):
    return det(b[i],b[j])

def a(i,j):
    if not D(i,j):
        return Fr(0)
    return Fr(c[i]*det(b[j],tau[j])-c[j]*det(b[j],tau[i]),D(i,j))

def K(i,j,k):
    return (a(i,k)*c[j]-a(i,j)*c[k])*D(j,k)

terms = [(i,j,k,K(i,j,k)) for i in indices for j,k in combinations(indices,2) if K(i,j,k)]

def check_identities():
    V,y = symbols('V y')
    x = y*(V-1)/(1-V*y)
    R = (1+x+y)*(1+1/x+1/y)
    assert cancel(R-(1-V/y)*(1-V*y**2)/((1-V)*(1-V*y))) == 0
    W = 5-4/(R-1)
    assert cancel(W*V*diff(x,V)/x-5*(V/(V-1)+V*y/(1-V*y))+4*y/(1-y*y)) == 0
    for i,C in zip((0,1,3,4),(Fr(-5,2),Fr(5,2),2,-2)):
        trip = (i,-1,2)
        for m in range(3):
            u,v,w = trip[m:]+trip[:m]
            assert K(u,v,w)/D(v,w)**2 == C
    print('Rational coordinates, differential, twelve determinant ratios: OK')

def coefficient(M,N,p,q):
    # Coefficient of -E/B, before applying any harmonic cancellation.
    total = 0
    for i,j,k,weight in terms:
        w = weight.numerator*pow(weight.denominator,-1,q)
        for u in range(1,(M if i<=2 else M+N)+1):
            if u%p==0:
                continue
            target = (M-u*b[i][0],N-u*b[i][1])
            v,r = divmod(det(target,b[k]),D(j,k))
            if v<=0 or r:
                continue
            h,r = divmod(det(b[j],target),D(j,k))
            if h<=0 or r:
                continue
            denom = u*u*(1+(v%p!=0)+(h%p!=0))
            total += w*pow(denom,-1,q)*z[i]**u*z[j]**v*z[k]**h
    return total%q

def check_coefficients():
    for p,q in ((5,5),(5,25),(5,125),(7,7),(7,49),(11,11),(13,13)):
        count = 0
        for m in range(1,4):
            for n in range(-m,2*m+3):
                assert coefficient(m*q,n*q,p,q) == 0, (m,n,p,q)
                count += 1
        print('q =',q,':',count,'coefficients divisible by q')

def check_sums():
    # Direct rows of the original G(k) Catalan sum, no period transform.
    limit = 750
    catalan = [1]
    for i in range(1,limit):
        catalan.append(catalan[-1]*(4*i-2)//(i+1))
    prefix=[0]
    for k in range(limit):
        row=1
        total=0
        for j in range(k+1):
            total += row**2*(6*j+1)*catalan[j]
            row = row*(k-j)//(j+1)
        prefix.append(prefix[-1]+total)
    for p in (5,7,11,13,17,19,23,29,31):
        height=0
        for n in range(1,limit//p+1):
            h,Q=0,p
            while n%Q==0:
                h+=1
                Q*=p
            height=max(height,h)
            assert (prefix[p*n]-prefix[n])%(Q**3)==0, (p,n)
        print(f'p = {p}: all n <= {limit//p}, max v_p(n) = {height}')

if __name__=='__main__':
    check_identities()
    check_coefficients()
    check_sums()
