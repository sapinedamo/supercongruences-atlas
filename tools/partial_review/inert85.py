"""PMD 4.20(ii), run with Python 3.11, assertions enabled."""
import json,sys,subprocess,hashlib
from math import comb,isqrt,factorial as f
def cpu(n):
    return [p for p in range(7,n+1,4) if p!=11 and all(p%i for i in range(2,isqrt(p)+1))]
def direct(p):
    m=p**3
    def W(n):
        return sum((-3)**(n-3*j)*comb(n,3*j)*comb(3*j,j)*comb(2*j,j) for j in range(n//3+1))
    a=b=c=d=0
    for n in range(p):
        sext=f(6*n)//(f(3*n)*f(n)**3)
        a+=sext*pow(1728,-n,m)
        b+=sext*pow(66**3,-n,m)
        c+=f(4*n)//f(n)**4*pow(648,-n,m)
        d+=comb(2*n,n)*W(n)*pow(54,-n,m)
    return [u%m for u in (a,b,c,d)]
def test(p,row):
    a,b,c,d=row
    l=(p-3)//4
    if p<=401:k=comb(2*l,l)%p
    else:
        x=1;y=1
        for i in range(1,l+1):x=x*(l+i)%p;y=y*i%p
        k=x*pow(y,-1,p)%p
    eta=1 if p%3==1 else -1
    chi=1 if pow(33,p//2,p)==1 else -1
    m=p**3; q=p*p
    assert all(0<=v<m for v in row)
    assert (12*k*k*eta*a-5*q)%m==0,(p,row,'12')
    assert (12*121*chi*k*k*b-65*q)%m==0,(p,row,'66')
    assert (36*k*k*c+5*q)%m==0,(p,row,'648')
    assert (4*eta*k*k*d+q)%m==0,(p,row,'W')
if __name__=='__main__':
    if len(sys.argv)==1:
        for p in cpu(101):test(p,direct(p))
        print('Passed CPU checks through 101')
        sys.exit()
    from primelab import primes
    ps,meta=primes(5,60000)
    assert meta['backend']=='cuda' and meta['fallback'] is False
    ps=[p for p in ps if p%4==3 and p!=11]
    assert ps==cpu(60000)
    data=subprocess.run([sys.argv[1]],input=' '.join(map(str,ps)),text=True,stdout=subprocess.PIPE,check=True)
    rows=[list(map(int,line.split())) for line in data.stdout.splitlines()]
    assert len(rows)==len(ps)
    for p,row in zip(ps,rows):
        test(p,row)
        if p<=251:assert row==direct(p)
    stream=''.join(' '.join(map(str,[p,*row]))+'\n' for p,row in zip(ps,rows))
    print(json.dumps(dict(sieve=meta,kernel='inert85.cu',cpu_prime_list=True,primes=len(ps),direct_primes=sum(p<=251 for p in ps),
         last=ps[-1],first_values=rows[0],last_values=rows[-1],failures=0,canonical_sha256=hashlib.sha256(stream.encode('ascii')).hexdigest())))

