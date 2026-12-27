"""Finite certificate for the Hankel modulo-eight theorem. Python 3, no -O."""
from collections import defaultdict,deque
from functools import lru_cache
from math import comb
import json
O=(0,0,0)
I={O:1}
T={(1,0,0):1}
D={O:1,(2,0,0):1,**{(1,x,y):-1 for x,y in [(1,0),(1,1),(0,1),(-1,0),(-1,-1),(0,-1)]}}
@lru_cache(None)
def canon(i,j):
    a=[]
    for _ in range(6):
        a.extend(((i,j),(j,i)))
        i,j=i-j,i
    return min(a)
def mul(A,B):
    s=defaultdict(int)
    for (i,j,k),a in A.items():
        for (x,y,z),b in B.items():
            s[i+x,j+y,k+z]+=a*b
    return {k:v%8 for k,v in s.items() if v%8}
def fold(A):
    s=defaultdict(int)
    for (i,j,k),v in A.items():
        s[i,*canon(j,k)]+=v
    return tuple(sorted((k,v%8) for k,v in s.items() if v%8))
D=mul(D,{O:1,(1,0,0):-1})
D3=mul(D,mul(D,D))
D4=mul(D,D3)
@lru_cache(None)
def edges(monomial,bit):
    i,j,k=monomial
    return fold({((i+x)//2,(j+y)//2,(k+z)//2):b for (x,y,z),b in D4.items()
                 if (i+x)%2==bit and (j+y)%2==0 and (k+z)%2==0})
def step(state,bit,mod):
    s=defaultdict(int)
    for k,v in state:
        for j,a in edges(k,bit):
            s[j]+=a*v
    return tuple(sorted((k,v%mod) for k,v in s.items() if v%mod))
def dec(state,bits,mod):
    for i in bits: state=step(state,i,mod)
    return state
def verify(state,pattern,mod):
    # pattern is an eventually periodic sequence (initial exception, tail)
    def split(pattern,b):
        first,tail=pattern
        n=len(tail)
        new=tuple(tail[(2*i+b)%n] for i in range(n))
        while len(new)%2==0 and new[:len(new)//2]==new[len(new)//2:]:new=new[:len(new)//2]
        return (first if b==0 else new[0],new)
    todo=deque([(state,pattern)])
    seen=set()
    while todo:
        s,t=todo.popleft()
        if (s,t) in seen:continue
        seen.add((s,t))
        assert dict(s).get(O,0)%mod==t[0],(s,t)
        for b in (0,1):todo.append((step(s,b,mod),split(t,b)))
    return len(seen)
def main():
    A=mul(mul({O:1,(0,0,1):-1},{O:1,**T}),D3)
    B=mul(A,{O:1,(1,0,0):-1})
    E=mul(B,{O:1,(4,0,0):1})
    R=(1,3,7,5,1,7,3,5)
    return dict(parity=verify(dec(fold(B),[],2),(1,(0,)),2),
        diagonal=verify(dec(fold(A),[0],8),(1,R),8),
        pairs=verify(dec(fold(E),[1,0,0],4),(0,(2,)),4))
if __name__=='__main__':
    print(json.dumps(main()))

