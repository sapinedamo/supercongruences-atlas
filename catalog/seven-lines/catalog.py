"""Real CM pullbacks of seven trinomial lines. Run in this directory.
Use python-flint. Variable in eta jets is a shift of y in tau=i*y."""
from flint import arb as R, arb_series as S, acb, ctx
from functools import lru_cache
from fractions import Fraction as Q
import csv
ctx.cap=3
ctx.dps=170
PI=R.pi()
lines=['VIII-6','VII-14a','VII-14b','VII-2a','VII-2b','VII-34','IX-6']
levels=[6,14,14,2,2,34,6]

def eta(y,d):
    assert y>R('0.25') and 1<=d<=34
    t=-2*PI*d
    q=(t*y).exp()
    val=S([1])
    for k in range(1,17):
        for j in (k*(3*k-1)//2,k*(3*k+1)//2):
            val+=(-1)**k*q**j*S([1,t*j,(t*j)**2/2])
    # Euler pentagonal sum. k=17 begins at j=425. Successive
    # j^2 exp(-pi*j/2) have ratio <.22. Dominate by all j.
    err=R('0 +/- 1e-260')
    assert 2*(214*425)**2*(-PI*425/2).exp()<err.rad()
    val+=S([err]*3)
    a=t/24
    ans=(a*y).exp()*S([1,a,a*a/2])*val
    assert ans[0].overlaps(acb(0,d*y).modular_eta().real)
    return ans

def modular(l,y):
    e=lambda d:eta(y,d)
    if l==2:
        w=(e(2)/e(1))**24
        X=w/(1+64*w)**2
    if l==6:
        a=(e(1)*e(2)/(e(3)*e(6)))**4
        X=1/(a+81/a+14)
    if l==14:
        h=(e(2)*e(14)/(e(1)*e(7)))**3
        X=h/((1+h)*(1+8*h))
    if l==34:
        f=e(1)*e(2)/(e(17)*e(34))
        k=(e(1)*e(17)/(e(2)*e(34)))**4
        F=f+17/f
        X=(F+2)/(k+16/k+5*F+18)
    if l==2: G=1-256*X
    if l==6: G=(1+4*X)*(1-32*X)
    if l==14: G=(1-4*X)*(1-18*X+49*X**2)
    if l==34: G=(1-X)*(1-X-4*X**2)*(1-9*X+16*X**2)
    E=-(X.derivative()/X)/(2*PI)
    Z=E/G.sqrt()
    assert E[0]>0 and G[0]>0
    lam=(1/y+Z[1]/Z[0])/(2*PI*E[0])
    return X[0],lam,G[0].sqrt(),Z[0]

@lru_cache(None)
def cm(l,N):
    y=(R(N.numerator)/(l*N.denominator)).sqrt()
    return (y,)+modular(l,y)

def inverse(i,X,s):
    if i==0:return (27*X+s*9*(X*(1+4*X)).sqrt())/(1-5*X)
    if i==1:return -2*X/(1-7*X+((1-7*X)**2-4*X).sqrt())
    if i==2:return s*X.sqrt()
    if i==3:
        h=64*X.sqrt()
        return (h+s*(h*h+4*h).sqrt())/2
    if i==4:
        h=X.sqrt()
        f=lambda t:t**3+12*h*t*t-h
        t=h.root(3)
        for j in range(18): t=(t-f(t)/(3*t*t+24*h*t)).mid()
        a,b=t-R('1e-119'),t+R('1e-119')
        assert a>0 and f(a)<0 and f(b)>0
        return s*a.union(b)
    if i==5:return 2*X/(1-X)
    if i==6:return (2*X/(1-16*X+(1-32*X).sqrt())).root(3)

def parameters(i,x):
    C=(R(2),R(1))
    def sq(b,c,z):return [C,(b,c),(b,c)],z
    if i==0:
        B=(3-x)*(9+x)
        return [(1-x,R(1)),(B,9*B),(B,9*B)],x/(B*(3+x)**4)
    if i==1:return sq(1+x*x,x*x,x/((1+x)**3*(1-3*x+4*x*x)))
    if i==2:
        u=x*x*(2*x-1)**2/((x-1)**2*(7*x*x-2*x-1))
        return sq(R(1),u,-x*(x-1)**2*(7*x*x-2*x-1)/((2*x+1)*(5*x*x-1)**2))
    if i==3:return sq(2-x,R(2),x/(4*(1+x)*(2+x)**2))
    if i==4:
        u=-(3*x-1)**4/(3*(4*x-1)*(6*x-1)**2)
        return sq(R(1),u,3*x*(4*x-1)*(6*x-1)**2/((3*x+1)**2*(12*x*x-1)))
    if i==5:
        u=4*x*(x+2)/(x*x+2*x+4)**2
        return sq(R(1),u,x*x*(x*x+2*x+4)**2/(4*(x-2)**2*(x*x-2)**2))
    if i==6:
        f=x*x-x+1
        b=(2*x**5+12*x**4-2*x**3+5*x*x+1)/(x*f*f)
        a=-(2*x**4-4*x**3-6*x*x+8*x-1)/(f*f)
        return [C,(b,R(1)),(a,R(1))],1/(a+b)**2

def data(i,x):
    # Rational functions from Seven Lines, Tables 2 and 3
    if i==0: # VIII-6
        X,r=x*x/((x+9)*(5*x+9)),(x+3)**2/((x+9)*(5*x+9)).sqrt()
        alpha=-x**2*(5*x**3 - 3*x**2 + 531*x + 891)/(27*(x + 3)*(5*x - 3)*(13*x + 9))
        beta=(x - 3)*(x + 9)*(5*x**2 + 36*x + 27)/(27*(5*x - 3)*(13*x + 9))
        qrho=x*(5*x**2 + 66*x + 81)/((x + 3)*(x + 9)*(5*x + 9))
        kappa=(x + 9)*(5*x + 9)/(54*(x + 3))
    if i==1: # VII-14a
        X,r=-x*(1+x)/(1-7*x),((1+x)**3*(1-3*x+4*x*x)).sqrt()/(1-7*x)
        alpha=-8*x*(4*x**2 - 3*x + 1)/(7*(3*x - 1)*(5*x**2 - 2*x + 1))
        beta=(x - 3)*(x + 1)*(4*x**2 - 3*x + 1)/(7*(3*x - 1)*(5*x**2 - 2*x + 1))
        qrho=x*(42*x**3 - 31*x**2 + 16*x - 7)/((x + 1)*(7*x - 1)*(4*x**2 - 3*x + 1))
        kappa=(x + 1)*(7*x - 1)/(7*x**2 - 2*x - 1)
    if i==2: # VII-14b
        X,r=x*x,(1-5*x*x)*((1+2*x)/(1-2*x)).sqrt()
        alpha=8*x*(2*x + 1)*(3*x - 1)*(x**2 - 2*x - 1)/(7*(x + 1)*(3*x + 1)*(19*x**3 - x**2 - 3*x + 1))
        beta=(2*x + 1)*(5*x + 3)*(5*x**2 - 1)*(7*x**2 - 2*x - 1)/(7*(x + 1)*(3*x + 1)*(19*x**3 - x**2 - 3*x + 1))
        qrho=2*x*(20*x**3 - 5*x**2 - 5*x + 1)/((2*x - 1)*(2*x + 1)*(5*x**2 - 1))
        kappa=1/2
    if i==3: # VII-2a
        X,r=x**4/(4096*(1+x)**2),1+x/2
        alpha=-4*x**2*(x + 1)/((3*x + 2)*(7*x**2 + 4*x - 4))
        beta=(x + 1)*(x + 2)*(x**2 - 4*x - 4)/((3*x + 2)*(7*x**2 + 4*x - 4))
        qrho=x/(x + 2)
        kappa=(x + 1)/(2*(x + 2))
    if i==4: # VII-2b
        X,r=x**6/(1-12*x*x)**2,(1+3*x)/(1-3*x)
        alpha=-24*x**2*(12*x**2 - 1)*(36*x**3 - 6*x**2 - 4*x + 1)/((2*x + 1)*(3*x - 1)**3*(6*x + 1)*(72*x**2 + 18*x - 1))
        beta=(3*x + 1)*(4*x - 1)*(12*x**2 - 1)*(6*x**2 - 3*x - 1)/((2*x + 1)*(3*x - 1)**2*(6*x + 1)*(72*x**2 + 18*x - 1))
        qrho=-6*x/((3*x - 1)*(3*x + 1))
        kappa=(12*x**2 - 1)/(6*(2*x - 1)*(2*x + 1))
    if i==5: # VII-34
        X,r=x/(x+2),R(2).sqrt()*(2-x)*(2-x*x)/((x+2)**2*(x+2).sqrt())
        alpha=x**2*(x + 1)*(x**4 + 4*x**3 - 36*x**2 - 16*x + 80)/(136*(x - 1)*(x + 2)*(x**3 - x - 2))
        beta=-(x - 2)*(x**2 - 2)*(x**3 + 2*x**2 + 6*x - 12)/(68*(x - 1)*(x**3 - x - 2))
        qrho=x*(x**3 + 14*x**2 - 10*x - 28)/(2*(x - 2)*(x + 2)*(x**2 - 2))
        kappa=(x + 2)/2
    if i==6: # IX-6
        X,r=x**3/(1+8*x**3)**2,(16*x**4+4*x**3-3*x*x+x+1)/((1+8*x**3)*(x*x-x+1))
        alpha=-2*x*(1024*x**13 - 8192*x**12 + 7680*x**11 + 4624*x**10 - 4712*x**9 + 2646*x**8 + 2112*x**7 - 372*x**6 + 288*x**5 + 469*x**4 + 37*x**3 - 24*x**2 + 13*x + 1)/(3*(2*x + 1)*(4*x + 1)*(x**2 - x + 1)**3*(4*x**2 + 2*x + 1)*(8*x**2 + 4*x - 1)*(16*x**2 - 4*x + 1))
        beta=2*(4*x**3 + 1)*(16*x**4 + 4*x**3 - 3*x**2 + x + 1)*(32*x**5 + 40*x**4 - 16*x**3 - 7*x**2 - 2*x - 1)/(3*(2*x + 1)*(4*x + 1)*(x**2 - x + 1)**2*(4*x**2 + 2*x + 1)*(8*x**2 + 4*x - 1)*(16*x**2 - 4*x + 1))
        qrho=-2*x*(64*x**8 + 32*x**7 - 116*x**6 + 24*x**5 + 18*x**4 - 36*x**3 + 5*x**2 + 4*x - 1)/((2*x + 1)*(x**2 - x + 1)*(4*x**2 - 2*x + 1)*(16*x**4 + 4*x**3 - 3*x**2 + x + 1))
        kappa=-(2*x + 1)*(4*x**2 - 2*x + 1)/(3*(2*x - 1)*(4*x**2 + 2*x + 1))
    return X,r,alpha+beta*qrho,beta/kappa

def scale(pair):
    b,c=pair
    return abs(b)+2*c.sqrt() if c>0 else (b*b-4*c).sqrt()

def compute(i,N,s=1):
    l=levels[i]
    y,X,L,g,Z=cm(l,Q(N))
    x=inverse(i,X,s)
    XX,r,c,d=data(i,x)
    assert X.overlaps(XX)
    W=d*L-c
    C=d*r/(2*y*g)
    h=R(1)
    par,z=parameters(i,x)
    v=rate=z
    for pair in par:
        rate*=scale(pair)
        v*=pair[0]
    assert abs(rate)<1 and C.is_finite() and abs(C)>0
    assert min(t.rel_accuracy_bits() for t in (W,C,x,L,X,rate))>280
    return (x,X,L,W,C,rate,v,z,h*r*Z),par

def selections():
    for i,s,lo in [(0,1,8),(0,-1,14),(1,-1,3),
         (2,1,4),(2,-1,6),(3,1,8),(3,-1,36),
         (4,1,18),(4,-1,36),(5,1,4),(6,1,8)]:
        for k in range(2*lo,513):
            N=Q(k,2)
            if N.denominator==1 or N<=100: yield i,N,s

def show(t):return t.str(50,radius=False)
def run():
    rows=[]
    for i,N,s in selections():
        vals,par=compute(i,N,s)
        x=vals[0]
        if i in (3,4) and s<0:assert abs(x)<(R(1)/20 if i==3 else R(1)/80)
        rows.append([lines[i],str(N),'+' if s>0 else '-']+list(map(show,vals))+[show(m) for p in par for m in p])
    with open('CM.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow('line N sign x X lambda W C signed_rate a1 z F b1 c1 b2 c2 b3 c3'.split())
        w.writerows(rows)
    print('CM.csv:',len(rows))
if __name__=='__main__':run()
