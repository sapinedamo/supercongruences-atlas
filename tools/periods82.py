"""Reproduce the five-base comparison. Default uses exact binomials on CPU.
--cuda executable requires the compiled periods82.cu and PrimeLabCUDA's primelab.
No floating point is used in the residues. Run without -O.
"""
from math import comb,isqrt
import sys, json, subprocess, hashlib

def primes_cpu(n):
    return [p for p in range(5,n+1,2) if all(p%d for d in range(3,isqrt(p)+1,2))]

def direct(p):
    ans=[]
    for d,B in [(2,1),(2,4096),(4,81),(3,216),(4,2304)]:
        m=p**3
        row=[0]*7
        for k in range(p):
            g=comb(2*k,k)**2*{2:comb(2*k,k),3:comb(3*k,k),4:comb(4*k,2*k)}[d]
            w=pow(B,-k,m)
            for j,b in enumerate([1,1,1,1,k+1,(k+1)**2,2*k-1]):
                if b%p==0:
                    assert g%b==0
                    h=g//b
                else:
                    h=g*pow(b,-1,m)
                row[j]=(row[j]+w*h*(k**j if j<4 else 1))%(p**2 if j==5 else m)
        ans.extend(row)
    return ans

def test(p,row):
    q=p*p
    m=q*p
    e=1 if p%3==1 else -1
    h=(-1)**(p//2)
    S,K,T,U,C,D,V=row[21:28]
    s,k,t,u,c,d,v=row[28:35]
    assert (6*K+S-e*p)%m==0 and (8*k+s-e*p)%m==0
    r=1 if p%8 in (1,7) else -1
    L=comb(p//2,p//24)*comb(p//2,5*p//24)%p
    coef={1:1,5:1,7:-1,11:-1,13:5,17:5,19:-77,23:-77}[p%24]
    assert (3*c-coef*L)%p==0
    if r*e==1:
        a=1 if e==1 else 2
        x=next(x for x in range(1,isqrt(p//a)+1) if
               6//a*isqrt((p-a*x*x)//(6//a))**2==p-a*x*x)
        l=4*a*x*x
        inv=pow(l,-1,m)
        assert (e*s-l+2*p+q*inv)%m==0
        assert (256*e*t-3*l+8*p+4*q*inv)%m==0
        assert (4096*e*u-13*l-12*p+16*q*inv)%m==0
        assert (3*(c+q)-e*(l+2*p))%m==0
        assert (9*e*d-70*l+(148+9*e)*p)%q==0
        assert (72*e*v+55*l-98*p-56*q*inv)%m==0
    else:
        assert s%q==S%q==0
        assert (128*t-36*r*T+(2*r+1)*e*p)%q==0
        assert (128*e*t-4*C+(1+e)*p)%q==0
        assert (1024*e*u-6*C-(8 if e==1 else 11)*p)%q==0
        assert (3*e*c+8*C-(2*e+4)*p)%q==0
        assert (9*e*d+176*C-(35*e-8)*p)%q==0
        assert (36*e*v+4*C-(e-6)*p)%q==0
    if p!=7:
        s1,k1,t1,u1,c1,d1,v1,s2,k2,t2,u2,c2,d2,v2,s3,k3,t3,u3,c3,d3,v3=row[:21]
        if p>7:
            assert (21*k1+8*s1-8*p)%m==0
            assert (42*k2+5*s2-5*h*p)%m==0
            assert (35*k3+8*s3-8*p)%m==0
        if p%7 in (3,5,6):
            assert (9*s1-352*h*s2)%m==0
            if p>7:
                assert (1323*t1-168*c1+256*p)%q==0
                assert (2646*h*t2-336*c1-349*p)%q==0
                assert (6125*t3-1260*c1-96*p)%q==0
        else:
            assert (s1-h*s2)%m==0

if __name__=='__main__':
    receipt={}
    if '--cuda' in sys.argv:
        from primelab import primes
        ps,meta=primes(5,50000)
        assert meta['backend']=='cuda' and meta['fallback'] is False
        assert ps==primes_cpu(50000)
        output=subprocess.run([sys.argv[sys.argv.index('--cuda')+1]],
                input=' '.join(map(str,ps)),text=True,stdout=subprocess.PIPE,check=True).stdout.splitlines()
        rows=[list(map(int,line.split())) for line in output[1:]]
        receipt=dict(sieve=meta,prime_list_cpu_match=True,kernel='periods82.cu',
                     kernel_ms=float(output[0]),block_threads=64)
    else:
        ps=primes_cpu(251)
        rows=[direct(p) for p in ps]
    assert len(rows)==len(ps)
    for p,row in zip(ps,rows):
        assert len(row)==35
        try:
            if p<=251 and receipt:
                assert row==direct(p)
            test(p,row)
        except AssertionError:
            print('failure',p,row)
            raise
    stream=''.join(' '.join(map(str,[p,*row]))+'\n' for p,row in zip(ps,rows))
    receipt.update(primes=len(ps),last_prime=ps[-1],base_vectors=5*len(ps),
         direct_primes=sum(p<=251 for p in ps),inert24=sum(p%24 in (13,17,19,23) for p in ps),
         inert7=sum(p%7 in (3,5,6) for p in ps),failures=0,
         canonical_sha256=hashlib.sha256(stream.encode('ascii')).hexdigest())
    print(json.dumps(receipt))
