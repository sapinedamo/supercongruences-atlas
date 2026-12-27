#!/usr/bin/env python3
"""Check the exact cubic factorizations and exterior products in the inert proof.
Python 3, SymPy. No numerical prime search is used in this certificate.
"""
import sympy as sp

X,Y = sp.symbols('X Y')
W, D = 1-X, 1-Y
U, V, A = W+Y, W-Y, Y+X
cubic = Y**2 + X**3 - 1

def check_cubic(expr):
    assert sp.rem(sp.expand(expr), cubic, Y) == 0

check_cubic(X*(Y**2*D - V**2) + A*U*W*D)
check_cubic(X*W**2*D + Y*U*D - X*V**2)
check_cubic(D*(1+Y) - X**3)
print('Cubic polynomial certificate passed.')

# Free multiplicative group modulo signs on X,W,Y,D,U,V,
# with 1+Y replaced by X^3/D. Wedges as skew matrices.
x,w,y,d,u,v = [sp.eye(6)[:,i] for i in range(6)]
def wedge(a,b):
    return a*b.T - b*a.T

def reduced(d,u,v):
    return wedge(u+w-x-2*y, 2*v-2*y-d)

def certificate(d,u,v):
    return (-3*wedge(d,y) - 8*wedge(w-y,u-y)
            + wedge(y+u-x-2*w, 2*v-2*w-d))

def delta(F):
    return F(d,u,v) - F(3*x-d,v,u)

assert delta(reduced) - 3*wedge(2*d-3*x,w) == delta(certificate)
print('All 15 exterior coefficients agree over the integers.')
