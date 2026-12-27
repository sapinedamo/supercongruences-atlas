"""Independent reduction at -19, with optional jets84 CUDA input through 49999."""
import sys, subprocess, hashlib, json
from math import comb
import jets84
def chi(n,p):
    return (pow(n,p//2,p)+1)%p-1
def direct(p):
    s=0
    for k in range(p):
        g=comb(2*k,k)*comb(3*k,k)*comb(6*k,3*k)
        a=2*k-1
        if a==p:
            assert g%p==0
            g//=p;a=1
        s+=g*pow(a*pow(-96,3*k,p),-1,p)
    return chi(-6,p)*s%p
def verify(p,V):
    t=1;u=1
    for a in (1,4,5,6,7,9,11,16,17):
        n=a*p//19
        while t<=n:u=u*t%p;t+=1
        if a==1:P=u
        else:P=P*u%p
    if chi(p,19)==1:
        assert (1368*V*P*P+1183)%p==0,(p,'split')
    else:
        assert (12*V*P*P-19)%p==0,(p,'inert')
    return P
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    if len(sys.argv)>1:
        ps=jets84.primes_cpu(50000)
        lines=subprocess.run([sys.argv[1]],input=' '.join(map(str,ps)),text=True,stdout=subprocess.PIPE,check=True).stdout.splitlines()
        assert len(lines)==len(ps)+1
        assert hashlib.sha256(''.join(str(p)+' '+l+'\n' for p,l in zip(ps,lines[1:])).encode()).hexdigest()=='39a153ceec16f958c79a41bbdd778af8bf232f920391f4579d7ba102536293c0'
    else:ps=jets84.primes_cpu(251)
    counts=[0,0];dig=hashlib.sha256()
    for i,p in enumerate(ps):
        if p==19:continue
        if p<=251:V=direct(p)
        if len(sys.argv)>1 and p>5:
            s,k,t=map(int,lines[i+1].split()[95:98])
            z=pow(-512,-1,p)
            v=chi(-6,p)*(-4*(1-z)*t+(4*z-2)*k+(20*z*pow(36,-1,p)-1)*s)%p
            if p<=251:assert v==V,(p,V,v)
            V=v
        P=verify(p,V)
        dig.update(f'{p} {V} {P}\n'.encode())
        counts[int(chi(p,19)<0)]+=1
    print(json.dumps(dict(split=counts[0],inert=counts[1],last=ps[-1],failures=0,digest=dig.hexdigest())))
