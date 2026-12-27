"""MS (29.5), the first digit at primes 5 mod 6.
Pass the compiled weight_two85 executable as argument, with PrimeLabCUDA
on PYTHONPATH. Without arguments, run a small independent CPU sample.
"""
import json
import subprocess
import sys
from math import isqrt

def sieve(n):
    t=bytearray([1])*(n+1)
    for p in range(2,isqrt(n)+1):
        if t[p]:
            t[p*p::p]=bytes((n-p*p)//p+1)
    return [p for p in range(5,n+1,6) if t[p]]

def direct(p):
    return 9*sum(pow(j,-2,p) for j in range(1,p//3+1))%p

if __name__=='__main__':
    if len(sys.argv)==1:
        print([(p,direct(p)) for p in sieve(101)])
        sys.exit()
    from primelab import primes
    ps,receipt=primes(5,10000000)
    assert receipt['backend']=='cuda' and receipt['fallback'] is False
    ps=[p for p in ps if p%6==5]
    assert ps==sieve(10000000)
    proc=subprocess.run([sys.argv[1]],input=' '.join(map(str,ps)),text=True,
                        stdout=subprocess.PIPE,check=True)
    rows=list(map(int,proc.stdout.split()))
    assert len(rows)==len(ps)
    zeros=[]
    sample=[]
    for i,(p,v) in enumerate(zip(ps,rows)):
        if not v:zeros.append(p)
        if p<1000 or i%60000==0 or not v or p==ps[-1]:
            assert v==direct(p)
            sample.append([p,v])
    print(json.dumps(dict(sieve=receipt,primes=len(ps),maximum=ps[-1],
          sum_residues=sum(rows),sum_weighted=sum(v*p for v,p in zip(rows,ps)),
          cpu_prime_list=True, cpu_samples=len(sample), last=sample[-4:], zeros=zeros)))
