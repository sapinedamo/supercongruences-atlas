"""Check Nos. 85–97 and the ordinary moments of degrees 0 through 8."""
from fractions import Fraction as F
from math import comb,isqrt
from sys import argv
from V_certificates import CASES

def symbol(a,p):
    t=pow(a,(p-1)//2,p)
    return -1 if t==p-1 else t

def represent(p,a,b,odd=False):
    for x in range(1,isqrt(p//a)+1):
        v=p-a*x*x
        if (not odd or x%2) and v%b==0 and isqrt(v//b)**2==v//b:
            return x,isqrt(v//b)
    raise AssertionError((p,a,b))

def terms(p,a,b,r,base,kind=2):
    u,v,w,t=0,1,2,a
    S=[0]*4
    for k in range(p):
        f=comb(2*k,k)
        g=comb(3*k,k)*f
        ratio={2:f**3, 3:g*f, 6:g*comb(6*k,3*k), 1:g}[kind]
        c=ratio*pow(base,-k,p**3)
        S=[(x+c*y)%(p**3) for x,y in zip(S,(u,w,k*u,k*w))]
        for j in range(r):
            u,v,w,t=v,a*v-b*u,t,a*t-b*w
    return S

def test(i,p):
    a,b,r,base,n=CASES[i]
    if i in (86,87,88) and p==5 or i==97 and p==3:
        return 0
    s,t,u,v=terms(p,a,b,r,base)
    count=0
    def check(x,y=0,d=2):
        nonlocal count
        h=F(x)-y
        assert h.denominator%p and h.numerator%(p**d)==0,(i,p,x,y,d)
        count+=1
    chi=symbol(-n,p)
    e=symbol(-1,p)
    if i==96 and p==7: check(s)
    if chi==-1:
        check(s); check(t)
        if i==86 or i==88 or i==96 and p>3 or i==97 and p!=19: check(u,0,1)
        if i==88 and p>3 or i==96 and p>3 or i==97 and p!=19: check(v,0,1)
        if i==89:
            check(14*u,-p*(16+15*e)); check(21*v+4*t,12*p*(5+6*e))
    if chi!=1:
        return count
    if i in (86,92,94) and e==1:
        x,y=represent(p,1,n)
        check(s,0,3);check(t,(-1)**y*(8*x*x-4*p))
        if i==86: check(10*u,(-1)**y*(3*p-4*x*x))
    if i in (87,90,91,93,95):
        if symbol(a*a-4*b,p)==1:
            x,y=represent(p,1,2 if i==95 else n)
            check(t,e*(8*x*x-4*p))
            check(s,0,3)
        elif i==95:
            x,y=represent(p,1,2)
            check(s,20*e*(p-2*x*x));check(t,196*e*(2*x*x-p))
        else:
            x,y=represent(p,2,n//2)
            m,l={87:(16,-36),90:(-4,12),91:(-140,396),93:(7280,-39204)}[i]
            check(s,m*e*(4*x*x-p)); check(t,l*e*(4*x*x-p))
    if i==88:
        x,y=represent(p,1,4)
        check(t,(81-80*symbol(p,5))*(8*x*x-4*p))
        if symbol(p,5)==1:
            x,y=represent(p,1,25)
            check(s,0,3); check(6*u,(-1)**y*(3*p-4*x*x)); check(2*v,(-1)**y*(3*p-4*x*x))
        else:
            check(s,288*(p-2*x*x)); check(3*u,110*x*x,1); check(v,-82*x*x,1)
    if i==89:
        x,y=represent(p,1,2)
        check(t,(2-e)*(8*x*x-4*p))
        if e==1:
            check(s,0,3);check(14*u,3*p-4*x*x);check(7*v+2*t,4*p,3)
        else:
            check(s,4*p-8*x*x);check(14*u,20*x*x+21*p)
            check(21*v+4*t,-132*p,3);check(28*u+5*s,62*p,3)
    if i==96:
        x,y=represent(p,1,7)
        check(s,0,3);check(t,8*x*x-4*p);check(42*u,3*p-4*x*x);check(2*v,3*p-4*x*x)
    if i==97:
        x,y=represent(p,1,7)
        check(t,(64*e-63)*(8*x*x-4*p))
        if e==1:
            check(s,0,3);check(399*u,8*(3*p-4*x*x));check(57*v,32*(3*p-4*x*x))
        else:
            check(s,(-1)**y*32*(p-2*x*x));check(3591*u,-8*(3492*x*x+4535*p));check(171*v,32*(660*x*x+857*p))
    return count

def other(p):
    count=0
    def eq(x,y=0,d=2):
        nonlocal count
        h=F(x)-y
        assert h.denominator%p and h.numerator%(p**d)==0,(p,x,y,d)
        count+=1
    def signed(x):
        return x if x%3==1 else -x
    if p>5:
        s,t,u,v=terms(p,1,-1,1,27,1)
        if p%15 in (1,4):
            x=signed(represent(p,1,15)[0])
            eq(15*u,2*(F(p,x)-2*x));eq(t,4*x-F(p,x));eq(3*v+2*t,4*x)
        elif p%15 in (2,8):
            y=signed(represent(p,3,5)[1])
            eq(s,F(p,5*y)-4*y);eq(3*u,4*y);eq(3*v,4*y)
    if p>3:
        s,t,u,v=terms(p,4,2,1,108,1)
        if p%24 in (1,7):
            x=signed(represent(p,1,6)[0])
            eq(6*u,2*x-F(p,x));eq(t,4*x-F(p,x));eq(3*v-t,-2*x)
        elif p%24 in (5,11):
            x=signed(represent(p,2,3)[0])
            eq(s,2*x-F(p,4*x));eq(3*u,x);eq(3*v,4*x)
    return count

# Modular quadratic algebra (it can be a product). Never choose a square root
# of the discriminant of the recurrence modulo p.
ELL={86:(-1,8,-1,40),87:(-1,8,-1,30),88:(-1,8,-1,24),
     89:(-1,7,-1,56),90:(-1,8,-1,48),91:(-1,8,-17,528),
     92:(-1,8,-7,312),93:(-1,8,-37,1914),94:(-1,8,-101,12432),
     95:(-1,8,-1,112),96:(-1,8,-1,168),97:(-8,57,-2,399)}
def ordinary(i,p):
    a,b,r,base,n=CASES[i]
    d=a*a-4*b
    if p<=7 or n*d%p==0 or symbol(-n,p)!=1:return 0
    m=p**3
    class Quad:
        def __init__(self,x,y=0):
            self.x,self.y=x%m,y%m
        def __neg__(s):return Quad(-s.x,-s.y)
        def __add__(s,t):
            if not isinstance(t,Quad):t=Quad(t)
            return Quad(s.x+t.x,s.y+t.y)
        __radd__=__add__
        def __sub__(s,t):return s+(-t)
        def __rsub__(s,t):return (-s)+t
        def __mul__(s,t):
            if not isinstance(t,Quad):t=Quad(t)
            return Quad(s.x*t.x+d*s.y*t.y,s.x*t.y+t.x*s.y)
        __rmul__=__mul__
        def bar(s):return Quad(s.x,-s.y)
        def norm(s):return (s*s.bar()).x
        def __pow__(s,e):
            if e<0:return (s.bar()*pow(s.norm(),-1,m))**(-e)
            return Quad(1) if not e else s*(s**(e-1))
        def __truediv__(s,t):return s*(t**(-1) if isinstance(t,Quad) else pow(t,-1,m))
        def __rtruediv__(s,t):return t*(s**(-1))
    e=symbol(-1,p)
    switch=symbol(d,p)==-1
    if i in [86,92,94] and e<0:return 0
    D=Quad(0,1)
    a0=(D+a)/2
    z=64*(a0**r)/base
    if (1-z).norm()%p==0:return 0
    A,B,C,E=ELL[i]
    ell=(Quad(A)/B+C*D/E)
    R=Quad(1)
    factor=Quad(1)
    deg=1
    if i in (86,92,94) or (i==88 and not switch):
        x,y=represent(p,1,n)
        R=factor=Quad((-1)**y)
    elif i==88:
        x,y=represent(p,1,4)
        g=a0**12
        j=pow(5,(p-1)//4,p)
        j=j-(j*j+1)*pow(2*j,-1,m)
        R=j/g
        factor=1/g # here the square used is for the factor of norm p
    elif i in (89,96,97):
        x,y=represent(p,1,2 if i==89 else 7)
        if switch:
            h=5+2*D if i==89 else 255+16*D
            R=h.bar()/h
            factor=3-D if i==89 else -127+8*D
    else:
        if switch:
            deg=2
            x,y=represent(p,2,n//2) if i!=95 else represent(p,1,2)
            if i==95:x=y
            g=a0**(r//2)
            R=((-1 if i!=95 else 1)*symbol((g+1/g).x,p))/g
            factor=-R/2
        else:
            x,y=represent(p,1,2 if i==95 else n)
            R=factor=Quad(e)
    tr=2*deg*x
    L=tr**2-2*p*deg-(p*deg)**2*pow(tr,-2,m)
    M=factor*L
    f=z/(1-z)
    H=2*ell**2+f*(ell+Quad(1)/8)
    J=4*ell+f
    def sig(q):return q.bar() if switch else q
    expected=[M,2*ell*M-2*p*R*sig(ell),
        H*M-J*p*R*sig(ell)+p**2*R**2/M*sig(J*ell-H)]
    # All coefficients below are in increasing order. P_2=(X+1/2)^3.
    inv8=pow(8,-1,m)
    coeff=[j*inv8%m for j in (1,6,12,8)]
    for _ in range(6):
        assert coeff[-1]==1
        expected.append(f*sum((x*y for x,y in zip(coeff[:-1],expected)),Quad(0)))
        coeff=[(a+b)%m for a,b in zip([0]+coeff,coeff+[0])]
    vals=[Quad(0) for _ in expected]
    power=Quad(1)
    for k in range(p):
        for j in range(len(expected)):
            vals[j]+=power*(k**j*comb(2*k,k)**3)
        power=power*z/64
    for j,(u,v) in enumerate(zip(vals,expected)):
        r=u-v
        assert not (r.x or r.y),(p,i,j,r.x,r.y)
    return len(expected)

if __name__=='__main__':
    bound=int(argv[1]) if len(argv)>1 else 251
    primes=[p for p in range(3,bound+1,2) if all(p%j for j in range(2,isqrt(p)+1))]
    for p,initial in ((5,[7,0,17,18]),(7,[0,46,40,31])):
        assert [x%(p*p) for x in terms(p,4,2,1,108,1)]==initial
    print('85',sum(other(p) for p in primes),'checks')
    for i in CASES:
        print(i, sum(test(i,p) for p in primes),'Lucas checks,',
              sum(ordinary(i,p) for p in primes),'ordinary moments',flush=True)
