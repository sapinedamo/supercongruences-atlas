"""Independent direct rational tests for the harmonic and unweighted comparisons."""
from math import comb, isqrt
from fractions import Fraction as Q


def mod(x,r):
    return x.numerator * pow(x.denominator,-1,r) % r


for p in range(3,212,2):
    if any(p%d==0 for d in range(3,isqrt(p)+1,2)):
        continue
    h=p//2
    H=[Q(0)]
    for i in range(1,p):
        H.append(H[-1]+Q(1,i))
    e=(-1)**h
    t=(pow(2,h,p)+1)%p-1
    a=comb(h,p//6)**2
    c=comb(h-1,p//4)**2
    periods={}
    harms={}
    for b in (16,256,-8,-512,64):
        if b>0 and b!=64 and p==3:
            continue
        z=Q(64,b)
        v=[Q(comb(2*k,k)**3,b**k) for k in range(h+1)]
        S=periods[b]=sum(v)
        T=sum(k*k*x for k,x in enumerate(v))
        U=harms[b]=sum(x*(H[2*k]-H[k]) for k,x in enumerate(v))
        if (b in (16,256) and p%3==2) or (b<0 or b==64) and p%4==3:
            Ts={16:-Q(2*a,9),256:-e*Q(2*a,9),-8:Q(2*c,9),-512:t*Q(2*c,9)}
            Ss={16:-Q(1,a),256:e*Q(1,8*a),-8:Q(3,4*c),-512:t*Q(1,8*c),64:-Q(1,4*c)}
            Us={256:0,-8:Q(7,12*c),-512:t*Q(1,6*c),64:-Q(1,6*c)}
            if p>3 and b in Ts:
                assert mod(T-Ts[b],p)==0,('T',p,b)
            assert mod(S-Ss[b]*p*p,p**3)==0, ('S',p,b)
            if p>3 and b in Us:
                assert mod(U-Us[b]*p,p*p)==0, ('U',p,b)
        elif b!=64:
            q=Q(b**(p-1)-1,p)
            assert mod(U-S*(q-p*q*q/2)/6,p*p)==0,('split',p,b)
    if p%4==1:
        assert mod(2*harms[-8]-harms[64],p*p)==0
        assert mod(3*harms[64]-2*t*harms[-512],p*p)==0
        assert mod(periods[64]-periods[-8],p**3)==0
        assert mod(periods[64]-t*periods[-512],p**3)==0
    else:
        assert mod(2*harms[-8]+7*harms[64],p*p)==0
        assert mod(harms[64]+t*harms[-512],p*p)==0
    if p%3==1:
        assert mod(2*harms[16]-e*harms[256],p*p)==0
        assert mod(periods[16]-e*periods[256],p**3)==0
print("Conjecture 54(i) and (ii) and both period comparisons through 211: OK")
