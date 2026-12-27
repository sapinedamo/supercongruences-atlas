"""Two-thirds cutoff. Run without -O. The checks of the last digit are experimental.
Use --cuda executable for the fast run with PrimeLabCUDA's primelab on PYTHONPATH.
"""
from math import comb,isqrt
import sys, json, subprocess, hashlib

def primes_cpu(n):
    return [p for p in range(5,n+1,2) if all(p%d for d in range(3,isqrt(p)+1,2))]

def direct(p):
    l=p//3
    c=2*l+1
    m=p*p
    D=comb(2*l,l)
    y=sum((1+(comb(2*l,l+k)*pow(D,-1,m))**2)*pow(k,-2,m)
          for k in range(1,l+1))%m
    assert (2*y-sum((1+comb(2*k+2*l,k+l)*pow(D*comb(2*k,k),-1,m))*pow(k,-2,m)
                    for k in range(1,l+1)))%m==0
    if p%3==1:
        return [y,0,1,1]
    t=sum(comb(l,i)**2*pow(i-c,-2,p) for i in range(l+1))%p
    h=comb(2*c,c)%m
    if p<=61:
        n=(m-1)//3
        C=comb(2*n,n)
        u=pow(C//p,-1,m)
        z=sum((1+(comb(2*n,n+p*j)//p*u)**2)*pow(j,-2,m) for j in range(1,l+1))
        z+=sum((comb(2*n,n+k)*u*pow(k,-1,m))**2 for k in range(1,n+1) if k%p)
        assert (2*z-2*y-h*t)%m==0
    return [y,t,D%p,h]

def test(p,row):
    y,t,d,g=row
    assert (2*y+t*g)%(p*p)==0
    if p%3==2:
        assert (t*(2*(p//3)+1)*d*d-1)%p==0
        assert g%p==0 and g!=0
    else:
        assert [t,d,g]==[0,1,1]

if __name__=='__main__':
    receipt={}
    if '--cuda' in sys.argv:
        from primelab import primes
        ps,meta=primes(5,60000)
        assert meta['backend']=='cuda' and meta['fallback'] is False
        assert ps==primes_cpu(60000)
        output=subprocess.run([sys.argv[sys.argv.index('--cuda')+1]],
                input=' '.join(map(str,ps)),text=True,stdout=subprocess.PIPE,check=True).stdout.splitlines()
        rows=[list(map(int,line.split())) for line in output[1:]]
        receipt=dict(sieve=meta,prime_list_cpu_match=True,kernel='heights85.cu',
                     kernel_ms=float(output[0]),block_threads=64)
    else:
        ps=primes_cpu(251)
        rows=[direct(p) for p in ps]
    assert len(rows)==len(ps)
    for p,row in zip(ps,rows):
        assert len(row)==4
        try:
            if p<=251 and receipt:
                assert row==direct(p)
            test(p,row)
        except AssertionError:
            print('failure',p,row)
            raise
    stream=''.join(' '.join(map(str,[p,*row]))+'\n' for p,row in zip(ps,rows))
    receipt.update(primes=len(ps),last_prime=ps[-1],direct_primes=sum(p<=251 for p in ps),
         inert=sum(p%3==2 for p in ps),failures=0,
         canonical_sha256=hashlib.sha256(stream.encode('ascii')).hexdigest())
    print(json.dumps(receipt))
