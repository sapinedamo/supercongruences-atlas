"""Check Nos. 85–97, corrected No. 98 and counterexamples to No. 100."""
from fractions import Fraction as F
from math import comb,isqrt
from sys import argv
from lucas81_cm import CASES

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
            if i!=87 or p%40 in (1,9):check(s,0,3)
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
        s,t,_,_=terms(p,24,-3,1,-72,3)
        if p>7 and p%4==3: eq(s);eq(t)
        if p%12==1:
            x=represent(p,1,9)[0]
            eq(s,0,3);eq(t,8*x*x-4*p)
        if p%12==5:
            x,y=represent(p,1,1)
            c=symbol(x*y,3)*x*y
            eq(7*s,-4*c);eq(t,16*c)
            assert (7*s-8*c)%p and (t+32*c)%p
            if p==5: print('98(i), p=5, actual',s%25,t%25,'printed',8*c*pow(7,-1,25)%25,-32*c%25)
    if p not in (5,7):
        s,t,_,_=terms(p,720,-5,1,819200,6)
        if symbol(p,5)*symbol(p,7)==-1:
            if p!=23: eq(s)
            eq(t)
        if symbol(p,5)==symbol(p,7)==1:
            if p%4==3:
                eq(t,0,3)
            else:
                eq(s,0,3)
                x=represent(4*p,1,35)[0]
                assert (t-2*x*x+4*p)%(p*p)==0 or (t+2*x*x-4*p)%(p*p)==0,p
                count+=1
    return count

if __name__=='__main__':
    bound=int(argv[1]) if len(argv)>1 else 101
    primes=[p for p in range(3,bound+1,2) if all(p%j for j in range(2,isqrt(p)+1))]
    for i in CASES:
        print(i, sum(test(i,p) for p in primes),'checks')
    print('85 and corrected 98',sum(other(p) for p in primes),'checks')

    for p,expected in [(5,75),(29,21025)]:
        u,v=0,1
        ds=[]
        for k in range(p):
            d=sum(comb(k,j)*comb(k+j,j) for j in range(k+1))
            ds.append((128*k+53)*d**3*u % (p**3))
            u,v=v,6*v-u
        assert (sum(ds)-30*p)%(p**3)==expected
        print('100, p =',p,'difference',expected)
