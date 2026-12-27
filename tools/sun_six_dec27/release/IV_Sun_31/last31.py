"""Direct and reduced tests of the last half sum, over integer residue rings."""
from math import isqrt
from multiprocessing import Pool
def test(p):
    h=p//2
    M=p**7
    a=p**2
    q=p**3
    # inverses of all positive residues modulo p^7 by a single reverse pass
    f=[1]
    for i in range(1,p):f.append(f[-1]*i%M)
    iv=[0]*p
    g=pow(f[-1],-1,M)
    for i in range(p-1,0,-1):
        iv[i]=f[i-1]*g%M
        g=g*i%M
    H=sum(iv)%p**4
    assert H%a==0
    U=H//a
    # half-length sum at base 4096 by the term ratio
    t=1
    S=3
    b=pow(4096,-1,M)
    W=J=L=0
    w=1
    for k in range(1,h+1):
        v=iv[k]
        t=t*b*pow(2*(2*k-1)*v,3,M)*3*(3*k-1)*(3*k-2)*v*v%M
        S=(S+t*(74*k*k+27*k+3))%M
        L=(L+v)%p
        w=w*4*k*k*iv[2*k-1]**2%a
        W=(W+w*pow(v,3,a))%a
        J=(J+L*pow(v,3,p))%p
    assert (4*S-12*a+9*q*H)%M==0
    # independent product formula for the interior terms, modulo p^3
    D=pow(4,h,q)
    c=f[2*h]*pow(f[h]*f[h]*D,-1,q)%q
    m=(-1)**h*D*pow(c,5,q)%q
    R=1
    T=0
    for j in range(h):
        d=2*j+1
        if j:R=R*(1+p*iv[j])*pow((1-p*iv[2*j])%q,-1,q)%q
        R=R*pow((1+p*iv[d])%q,-3,q)%q
        T=(T+(2*d+p)*pow(iv[d],3,q)*R)%q
    T=8*m*T%q
    assert T%p==0
    I=T//p
    assert (W-42*U-4*p*J)%a==0
    assert (I+46*U-12*p*J)%a==0
    assert (W+8*p*J-I-88*U)%a==0
    return p,S,U,W,J,I
if __name__=='__main__':
    if not __debug__: raise ValueError('Enable assertions')
    ps=[p for p in range(7,10001,2) if all(p%i for i in range(2,isqrt(p)+1))]
    print('p,S,H_over_p2,W,J,I')
    with Pool(4) as pool:
        for row in pool.imap(test,ps):print(*row,sep=',',flush=True)
    assert len(ps)==1226
