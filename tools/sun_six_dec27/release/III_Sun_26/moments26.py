"""Finite checks for the proof of Sun (2.27). Python 3.10+, standard library.
Run python3 moments26.py with assertions enabled. The computation is exact.
"""
from fractions import Fraction as Q
from math import comb, factorial

def g(n):
    return comb(2*n,n)**2 * comb(3*n,n)

def ratio(n,b):
    return Q(g(n), b**n)

def val(q,p):
    if not q:
        return float('inf')
    def count(n):
        v=0
        while n%p==0:
            n//=p
            v+=1
        return v
    return count(q.numerator)-count(q.denominator)

def red(q,p,k):
    return q.numerator*pow(q.denominator,-1,p**k) % (p**k)

def digit(p,b,i,X):
    return sum(n**i * ratio(n,b) for n in range(p*X,p*X+p)) / ratio(X,b)

def coeff(y):
    D=len(y)-1
    c=[]
    for j in range(D+1):
        c.append(y[0]/factorial(j))
        y=[b-a for a,b in zip(y,y[1:])]
    w=[c[-1]]
    for i in range(D-1,-1,-1):
        w=[a-i*b for a,b in zip([0]+w,w+[0])]
        w[0]+=c[i]
    return w

def divide(y,b):
    # D_b F(X) = P(X)F(X+1)/b - X^3 F(X), b=108 or 8
    k=2 if b==108 else 3
    h=coeff(y)
    u=[Q(0)]*(len(h)-k)
    for t in range(len(u)-1,-1,-1):
        d=Q(2*t+3,2) if k==2 else Q(108,b)-1
        u[t]=h[t+k]/d
        h.append(Q(0))
        h[t+3]+=u[t]
        for i in range(t+1):
            a=comb(t,i)*u[t]/b
            for j,c in enumerate([12,78,162,108]):
                h[i+j]-=a*c
        assert not any(h[t+k:])
        h=h[:t+k]
    return h,u

def det(A):
    if len(A)==1:
        return A[0][0]
    return sum((-1)**j*x*det(minor(A,0,j)) for j,x in enumerate(A[0]))

def minor(A,i,j):
    return [r[:j]+r[j+1:] for r in A[:i]+A[i+1:]]

def matrix3():
    p=3
    rs=[red(ratio(3*n,8)/ratio(n,8),p,3) for n in range(4)]
    assert rs==[1,10,19,1]
    B=[[sum(a**i*ratio(a,8) for a in range(m*27)) for i in range(3)] for m in range(1,4)]
    d=val(det(B),3)
    adj=min(val(det(minor(B,i,j)),3) for i in range(3) for j in range(3))
    print('R(X) residues at 0,1,2,3 modulo 27:',rs)
    print('p=3, B_3 determinant order and minimum cofactor order:', d,adj)
    assert (d,adj)==(13,4)

def matrix5():
    M=[]
    for i in [0,1]:
        h,u=divide([digit(5,108,i,a) for a in range(61)],108)
        M.append([red(t,5,3) for t in h])
        assert all(val(t,5)>=3 for t in u)
    assert M==[[50,100],[9,75]] and val(det(M),5)==2
    print('p=5, transpose of digit matrix modulo 125:', M)
    print('p=5, both digit quotients zero modulo 125')

def endpoint(p,b,D):
    y=[(3*digit(p,8,0,a)+10*digit(p,8,1,a)-p*(10*a+3))*Q(b,8)**a for a in range(D+1)]
    h,u=divide(y,b)
    T=-Q(49*p*p,4)*sum(Q(1,j) for j in range(1,p))
    assert all(val(t,p)>=5 for t in h)
    assert all(val(t-(T if i==1 else 0),p)>=5 for i,t in enumerate(u))
    print('p=%d, D=%d, remainder zero, quotient modulo p^5 = %d X' % (p,D,red(T,p,5)))

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions must be enabled')
    matrix3()
    matrix5()
    endpoint(3,8,36)
    endpoint(5,108,60)
