"""Direct interval sums and elementary geometric remainders. No CM assertion is inferred from small errors."""
from catalog import *
from math import log,ceil

def check(i,N,s):
    (x,X,L,W,C,r,v,z,F0),par=compute(i,N,s)
    q=abs(r)
    m=ceil(-105/log(float(q)))
    while True:
        tail=q**m*((m+abs(W)+1)/(1-q)+q/(1-q)**2)
        if tail<R('1e-36'):break
        m+=max(m//10,1)
    (a,b),(c,d),(e,f)=par
    b=a*a-4*b
    d=c*c-4*d
    f=e*e-4*f
    X=Y=Z=F=J=R(0)
    A=B=D=p=R(1)
    for n in range(m):
        val=A*B*D*p
        F+=val
        J+=(n+W)*val
        A,X=((2*n+1)*a*A-n*b*X)/(n+1),A
        B,Y=((2*n+1)*c*B-n*d*Y)/(n+1),B
        D,Z=((2*n+1)*e*D-n*f*Z)/(n+1),D
        p*=z
    dif1=abs(J-C/PI)+tail
    dif0=abs(F-F0)+tail
    assert dif1<R('1e-32') and dif0<R('1e-32'),(i,N,s,m,dif0,dif1)
    return m,dif0.upper(),dif1.upper()

if __name__=='__main__':
    total=0
    results=[]
    for i,N,s in selections():
        m,a,b=check(i,N,s)
        results.append([lines[i],str(N),s,m,a.str(10),b.str(10)])
        total+=m
    print('rows:',len(results),'terms:',total,'maximum length:',max(t[3] for t in results))
    print('all weighted and unweighted errors bounded by 1e-32')
    with open('bounds.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['line','N','sign','terms','F_error_upper_ball','weighted_error_upper_ball'])
        w.writerows(results)
