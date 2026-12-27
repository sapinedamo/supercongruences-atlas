"""Complete the ninth branch and check uniform multiplier normalizations.
Copy verify_towers_81.py into this directory. Use Python 3.10+ and SymPy.
"""
from fractions import Fraction as F
from verify_towers_81 import branch, g, chi, vp

assert branch(11,3,3375,33,4,-1)==6
rows=[(3,-192,5,1,-3),(4,-1024,20,3,-1),(4,-12288,28,3,-3),
      (4,20736,10,1,-2),(4,-82944,260,23,-1),(3,-27,15,4,-3),
      (3,8,10,3,1),(3,216,6,1,-3),(3,3375,33,4,-3)]
count=0
for d,b,A,C,s in rows:
    for p in [3,5,7,11,13,17,19]:
        if (p==3 and b!=-1024) or b%p==0:
            continue
        w=F(1,b)
        total=[F(0)]
        for k in range(p*p*2):
            total.append(total[-1]+(A*k+C)*g(d,k)*w**k)
        for n in [1,2,3,p-1,p,p+1,2*p]:
            u=(total[p*n]-chi(s,p)*p*total[n])*b**n/(n**3*g(d,n))
            if p==3:
                assert vp(u,p)>=1
            else:
                assert vp(u,p)>=3
                if n==1:
                    r=u
                assert vp(u-r,p)>=4
            count+=1
print('Exact multiplier checks:',count)
