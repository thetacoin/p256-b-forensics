# s26b: INTERLEAVED GLV: d1*Q + d2*phi(Q) in ONE 128-step double-and-add loop vs full 256-bit mul
import random, time
from sympy.ntheory.residue_ntheory import sqrt_mod
from ecdsa.curves import SECP256k1
p2 = 2**256 - 2**32 - 977
n2 = int(SECP256k1.order)
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
rhs = (pow(N,3,p2)+7) % p2
y = pow(rhs,(p2+1)//4,p2)
Q = (N, y)
s_n = sqrt_mod(-3 % n2, n2); inv2 = pow(2, n2-2, n2)
lam = ((s_n - 1) * inv2) % n2
s_p = sqrt_mod(-3 % p2, p2); inv2p = pow(2, p2-2, p2)
beta = ((s_p - 1) * inv2p) % p2
def inv(x): return pow(x, p2-2, p2)
def add(P,Qq):
    if P is None: return Qq
    if Qq is None: return P
    if P[0]==Qq[0] and (P[1]+Qq[1])%p2==0: return None
    if P==Qq: l = 3*P[0]*P[0]%p2*inv(2*P[1])%p2
    else: l = (Qq[1]-P[1])%p2*inv((Qq[0]-P[0])%p2)%p2
    x=(l*l-P[0]-Qq[0])%p2
    return (x,(l*(P[0]-x)-P[1])%p2)
def mul(k,P):
    R=None
    while k:
        if k&1: R=add(R,P)
        P=add(P,P); k>>=1
    return R
phiQ = ((beta*Q[0])%p2, Q[1])
def mul_split(d1,d2):
    R=None
    for i in range(127,-1,-1):
        R = add(R,R)
        if (d1>>i)&1: R = add(R,Q)
        if (d2>>i)&1: R = add(R,phiQ)
    return R
random.seed(11)
TR=30
pairs=[(random.randrange(1,1<<128), random.randrange(1,1<<128)) for _ in range(TR)]
d_list=[(d1 + lam*d2) % n2 for d1,d2 in pairs]
# correctness
okc = all(mul(d,Q)==mul_split(d1,d2) for d,(d1,d2) in zip(d_list,pairs))
print("interleaved GLV equals full mul on all 30 pairs:", okc)
t0=time.perf_counter()
for d in d_list: mul(d,Q)
t_full=time.perf_counter()-t0
t0=time.perf_counter()
for d1,d2 in pairs: mul_split(d1,d2)
t_glv=time.perf_counter()-t0
print(f"full 256-bit scalar mult x{TR}: {t_full:.2f}s")
print(f"interleaved GLV (128 steps, two addends) x{TR}: {t_glv:.2f}s")
print(f"speedup full/Glv: {t_full/t_glv:.2f}  (doubling count halves: 256 -> 128; extra point additions eat into the gain in pure Python)")