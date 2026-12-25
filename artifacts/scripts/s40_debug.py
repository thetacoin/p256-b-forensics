from sympy import sqrt_mod, isprime
p, b, n = 68719476997, 5, 68719409263
def inv(x): return pow(x, p-2, p)
def aadd(P, Qq):
    if P is None: return Qq
    if Qq is None: return P
    if P[0]==Qq[0] and (P[1]+Qq[1])%p==0: return None
    if P==Qq: l = 3*P[0]*P[0]%p*inv(2*P[1])%p
    else: l = (Qq[1]-P[1])%p*inv((Qq[0]-P[0])%p)%p
    x = (l*l-P[0]-Qq[0])%p
    return (x, (l*(P[0]-x)-P[1])%p)
for x in range(2, 50):
    v = (x*x*x+b)%p
    if pow(v,(p-1)//2,p)==1: Q=(x, sqrt_mod(v,p)); break
MIX = 0x9E3779B97F4A7C15
STEPS = [(1,0),(-1,0),(0,1),(0,-1)]
print("MIX mod 4 =", MIX % 4, "; MIX mod 8 =", MIX % 8)
R = None; seen = {}
for i in range(20):
    x = R[0] if R is not None else 0
    sel = (x*MIX) % 4
    da, db = STEPS[sel]
    R = aadd(R, Q if da>0 else (Q[0],(-Q[1])%p)) if da else aadd(R, (sel))
    print(i, "sel =", sel, "point =", str(R)[:24], "x mod 4 =", x % 4)
    if R in seen: print("REVISIT at step", i, "seen size", len(seen)); break
    seen[R] = i
print("distinct:", len(seen))
print("x mod 4 distribution over 1000 random x:")
from collections import Counter
import random
random.seed(0)
print(Counter((random.randrange(1,p)*MIX)%4 for _ in range(1000)))
