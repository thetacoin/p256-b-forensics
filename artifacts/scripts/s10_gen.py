import ecdsa.curves
from sympy import isprime
K = ecdsa.curves.NIST256p
c = K.curve
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
p = int(c.p()); a = int(c.a())
n = int(K.order)
# generator from library
g = K.generator
print("library generator G =", g)
print("Gx (library) =", g.x())
print("Gx == N?", g.x() == N)
# verify N is x-coord of a point of order n on y^2 = x^3 + a x + b
rhs = (pow(N,3,p) + a*N + int(c.b())) % p
qr = pow(rhs,(p-1)//2,p)
print("Legendre(N^3+a N+b / p) =", qr)
y = pow(rhs,(p+1)//4,p)
print("y^2 == rhs?", (y*y)%p == rhs)
def add(P,Q,p):
    if P is None: return Q
    if Q is None: return P
    if P[0]==Q[0] and (P[1]+Q[1])%p==0: return None
    if P==Q:
        lam=(3*P[0]*P[0]+a)%p*pow(2*P[1],p-2,p)%p
    else:
        lam=(Q[1]-P[1])%p*pow((Q[0]-P[0])%p,p-2,p)%p
    x=(lam*lam-P[0]-Q[0])%p
    return (x,(lam*(P[0]-x)-P[1])%p)
def mul(k,P,p):
    R=None
    while k:
        if k&1: R=add(R,P,p)
        P=add(P,P,p); k>>=1
    return R
print("n*(N,y) =", mul(n,(N,y),p))
print("n*(Gx,Gy) =", mul(n,(g.x(),g.y()),p))
print("N bit_length =", N.bit_length(), "; n bit_length =", n.bit_length())
print("N/n ratio =", N/n)
print("str(n) contains str(N)?", str(n).find(str(N)), "; str(N) contains str(n)?", str(N).find(str(n)))