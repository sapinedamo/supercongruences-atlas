"""CPU cross-check and full CUDA replay. No floating point enters residues."""
import sys, subprocess, hashlib, json
from fractions import Fraction as F
from math import comb, isqrt
CASES = {
    86:(1,-1,6,64,5), 87:(1,-1,12,-64,10),
    88:(1,-1,24,64,25), 89:(2,-1,3,-8,2),
    90:(2,-1,4,-64,6), 91:(2,-1,12,-64,22),
    92:(3,-1,6,64,13), 93:(5,-1,12,-64,58),
    94:(12,-1,6,64,37), 95:(10,1,4,-64,18),
    96:(5,8,4,-4096,7), 97:(16,1,3,-1,7),
}

def symbol(a,p):
    t=pow(a,(p-1)//2,p)
    return -1 if t==p-1 else t

def represent(p,a,b,odd=False):
    for x in range(1,isqrt(p//a)+1):
        v=p-a*x*x
        if (not odd or x%2) and v%b==0 and isqrt(v//b)**2==v//b:
            return x,isqrt(v//b)
    raise AssertionError((p,a,b))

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


luc=[(1,-1,1,27,1),(4,2,1,108,1)]+[(*q[:4],2) for q in CASES.values()]
points=[(3,-192),(4,-1024),(4,-12288),(4,20736),(4,-82944),(3,-27),(3,8),(3,216),(3,3375),
        (4,2304),(4,648),(4,-3969),(6,-3375)]+[(6,-a**3) for a in (96,960,5280,640320)]+[(2,1),(2,4096)]
weights=[(5,1,-3),(20,3,-1),(28,3,-3),(10,1,-2),(260,23,-1),(15,4,-3),(10,3,1),(6,1,-3),(33,4,-3)]
sextic=[(19,342,25,-6),(43,5418,263,-15),(67,261702,10177,-330),(163,545140134,13591409,-10005)]
def primes_cpu(n):
    return [p for p in range(5,n+1,2) if all(p%j for j in range(3,isqrt(p)+1,2))]
def direct(p):
    m=p**3;row=[];g={i:[] for i in (1,2,3,4,6)}
    for k in range(p):
        r=comb(2*k,k);h=r*comb(3*k,k)
        for i,x in ((1,h),(2,r**3),(3,r*h),(4,r*r*comb(4*k,2*k)),(6,h*comb(6*k,3*k))):
            g[i].append(x%m)
    for a,b,r,base,d in luc:
        u,v,w,t=0,1,2,a;z=[0]*4
        for k in range(p):
            c=g[d][k]*pow(base,-k,m)%m
            z=[(x+c*y)%m for x,y in zip(z,(u,w,k*u,k*w))]
            for l in range(r):u,v,w,t=v,a*v-b*u,t,a*t-b*w
        row.extend(z)
    for d,base in points:
        for r in range(3):
            row.append(sum(g[d][k]*pow(base,-k,m)*k**r for k in range(p))%m if base%p else 0)
    return row
def terms(p,a,b,r,base,kind=2):
    j=luc.index((a,b,r,base,kind));return row[4*j:4*j+4]
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    receipt={}
    if len(sys.argv)==3 and sys.argv[1] in ('--cuda','--portable'):
        ps=primes_cpu(50000)
        if sys.argv[1]=='--cuda':
            from primelab import primes
            qs,meta=primes(5,50000)
            assert meta['backend']=='cuda' and meta['fallback'] is False and qs==ps
            receipt.update(sieve=meta,prime_list_cpu_match=True)
        s=subprocess.run([sys.argv[2]],input=' '.join(map(str,ps)),text=True,stdout=subprocess.PIPE,check=True).stdout.splitlines()
        rows=[list(map(int,line.split())) for line in s[1:]]
        receipt.update(kernel='jets84.cu',kernel_ms=float(s[0]),threads=64)
    elif len(sys.argv)==1:
        ps=primes_cpu(251);rows=[direct(p) for p in ps]
    else:raise SystemExit('python jets84.py [--portable EXE | --cuda EXE]')
    assert len(ps)==len(rows)
    cnt=dict(lucas=0,gram=0,transfer_n1=0,sextic=0,cubic_inert=0,branch_products=0,split_or_inert=0)
    for p,row in zip(ps,rows):
        m=p**3
        assert len(row)==113 and all(0<=r<m for r in row)
        if receipt and p<=251:
            ref=direct(p)
            assert row==ref,(p,[(i,x,y) for i,(x,y) in enumerate(zip(row,ref)) if x!=y][:4])
        cnt['lucas']+=other(p)+sum(test(i,p) for i in CASES)
        for j,(d,b) in enumerate(points):
            S,K,T=row[56+3*j:59+3*j]
            if b%p==0:assert S==K==T==0;continue
            if d==6 and p==5:continue
            N={2:64,3:108,4:256,6:1728}[d]
            assert (d*d*((b-N)*(2*S*T-K*K)-N*S*K)-(d-1)*N*(S*S-p*p))%m==0,('Gram',p,b)
            cnt['gram']+=1
            if j<9:
                A,B,h=weights[j]
                assert (A*K+B*S-B*symbol(h,p)*p)%m==0,('transfer',p,b)
                cnt['transfer_n1']+=1
            if 13<=j<17:
                q,A,B,h=sextic[j-13]
                if p==q:continue
                e=symbol(h,p)
                assert (A*K+B*S-B*e*p)%m==0,('sextic',p,q)
                cnt['sextic']+=1
                if (b-1728)%p==0:
                    z=F(1728,b);c=F(5,36);delta=2*c*z-2*(1-z)*F(B,A)**2
                    V=-4*(1-z)*T+(4*z-2)*K+(4*z*c-1)*S
                    error=S*V-delta*p*p
                    assert error.denominator%p and error.numerator%m==0 and S%(p*p)==0
                    cnt['branch_products']+=1
                    continue
                if symbol(-q,p)==1:
                    L=next(4*p-q*y*y for y in range(1,isqrt(4*p//q)+1) if isqrt(4*p-q*y*y)**2==4*p-q*y*y)
                    assert (e*S-L+2*p+p*p*pow(L,-1,p))%m==0,('split',p,q)
                else:assert S%(p*p)==K%p==0,('inert',p,q)
                cnt['split_or_inert']+=1
        if p>5 and p!=11 and symbol(-15,p)==-1:
            t=row[56+5*3+2];T=row[56+8*3+2]
            assert (3993*T-3300*t-536*symbol(p,3)*p)%(p*p)==0,('inert pair',p)
            cnt['cubic_inert']+=1
    stream=''.join(' '.join(map(str,[p,*row]))+'\n' for p,row in zip(ps,rows))
    receipt.update(primes=len(ps),last_prime=ps[-1],direct_primes=sum(p<=251 for p in ps),checks=cnt,
         residue_slots=113*len(ps),failures=0,digest=hashlib.sha256(stream.encode('ascii')).hexdigest())
    print(json.dumps(receipt))
