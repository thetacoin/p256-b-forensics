# s26: wall-clock comparison — full 256-bit scalar mult vs GLV split (two 128-bit muls + add) on the N-point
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
random.seed(11)
TR = 30
d_list = [random.randrange(1,n2) for _ in range(TR)]
t0=time.perf_counter()
for d in d_list: mul(d,Q)
t_full = time.perf_counter()-t0
# split: use exact decomposition via the eigenrelation with random 128-bit pairs mapped to the same d? 
# honest comparison: split a GIVEN d requires rounding; instead compare equal workloads:
# full: mul(d,Q). split-style: add(mul(d1,Q), mul(d2,phiQ)) with d1,d2 128-bit (covers scalars of the form d1+lam*d2)
pairs = [(random.randrange(1,1<<128), random.randrange(1,1<<128)) for _ in range(TR)]
t0=time.perf_counter()
for d1,d2 in pairs: add(mul(d1,Q), mul(d2,phiQ))
t_split = time.perf_counter()-t0
print(f"full 256-bit scalar mult x{TR}: {t_full:.2f}s")
print(f"GLV-style two 128-bit muls + add x{TR}: {t_split:.2f}s")
print(f"ratio full/split: {t_full/t_split:.2f}  (ideal ~2.0 for pure doubling count; overhead from extra point addition)")
# correctness spot check already in s25 (3/3)