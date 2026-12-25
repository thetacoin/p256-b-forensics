# s27: Jacobian-coordinate GLV vs Jacobian full scalar mult (a = 0)
import random, time
from sympy.ntheory.residue_ntheory import sqrt_mod
from ecdsa.curves import SECP256k1
p2 = 2**256 - 2**32 - 977
n2 = int(SECP256k1.order)
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291
rhs = (pow(N,3,p2)+7) % p2
y = pow(rhs,(p2+1)//4,p2)
s_n = sqrt_mod(-3 % n2, n2); inv2 = pow(2, n2-2, n2)
lam = ((s_n - 1) * inv2) % n2
s_p = sqrt_mod(-3 % p2, p2); inv2p = pow(2, p2-2, p2)
beta = ((s_p - 1) * inv2p) % p2

QJ  = (N, y, 1)
PQJ = ((beta*N) % p2, y, 1)

def jdbl(P):
    if P is None: return None
    X,Y,Z = P
    XX = X*X % p2; YY = Y*Y % p2; YYYY = YY*YY % p2
    S = 2*((X+YY)*(X+YY) - XX - YYYY) % p2
    M = 3*XX % p2                      # a = 0
    X3 = (M*M - 2*S) % p2
    Y3 = (M*(S - X3) - 8*YYYY) % p2
    Z3 = 2*Y*Z % p2
    return (X3,Y3,Z3)

def jadd(P,Qp):
    if P is None: return Qp
    if Qp is None: return P
    X1,Y1,Z1 = P; X2,Y2,Z2 = Qp
    Z1Z2 = Z1*Z2 % p2
    U1 = X1*Z2*Z2 % p2; U2 = X2*Z1*Z1 % p2
    S1 = Y1*Z2*Z2*Z2 % p2; S2 = Y2*Z1*Z1*Z1 % p2
    R = (U2-U1) % p2; T = (S2-S1) % p2
    if R == 0:
        return jdbl(P) if T == 0 else None
    RR = R*R % p2; R3 = RR*R % p2
    U1RR = U1*RR % p2
    X3 = (T*T - R3 - 2*U1RR) % p2
    Y3 = (T*(U1RR - X3) - S1*R3) % p2
    Z3 = Z1Z2*R % p2
    return (X3,Y3,Z3)

def affine(P):
    if P is None: return None
    X,Y,Z = P
    zi = pow(Z, p2-2, p2)
    return (X*zi*zi % p2, Y*zi*zi*zi % p2)

def mul_full(k, PJ):
    R = None
    while k:
        if k & 1: R = jadd(R, PJ)
        PJ = jdbl(PJ); k >>= 1
    return R

def mul_glv(d1, d2):
    R = None
    for i in range(127, -1, -1):
        R = jdbl(R)
        if (d1 >> i) & 1: R = jadd(R, QJ)
        if (d2 >> i) & 1: R = jadd(R, PQJ)
    return R

# correctness against affine reference (recomputed)
def inv(x): return pow(x, p2-2, p2)
def aadd(P,Qq):
    if P is None: return Qq
    if Qq is None: return P
    if P[0]==Qq[0] and (P[1]+Qq[1])%p2==0: return None
    if P==Qq: l = 3*P[0]*P[0]%p2*inv(2*P[1])%p2
    else: l = (Qq[1]-P[1])%p2*inv((Qq[0]-P[0])%p2)%p2
    x=(l*l-P[0]-Qq[0])%p2
    return (x,(l*(P[0]-x)-P[1])%p2)
def amul(k,P):
    R=None
    while k:
        if k&1: R=aadd(R,P)
        P=aadd(P,P); k>>=1
    return R
phiQa = ((beta*N)%p2, y)
random.seed(11)
pairs=[(random.randrange(1,1<<128), random.randrange(1,1<<128)) for _ in range(30)]
d_list=[(d1 + lam*d2) % n2 for d1,d2 in pairs]
okc = all(affine(mul_glv(d1,d2)) == aadd(amul(d1,(N,y)), amul(d2,phiQa)) for d1,d2 in pairs)
okf = all(affine(mul_full(d,QJ)) == amul(d,(N,y)) for d in d_list)
print("Jacobian GLV == affine reference on 30 pairs:", okc)
print("Jacobian full == affine reference on 30 scalars:", okf)
TR=30
t0=time.perf_counter()
for d in d_list: mul_full(d,QJ)
t_full=time.perf_counter()-t0
t0=time.perf_counter()
for d1,d2 in pairs: mul_glv(d1,d2)
t_glv=time.perf_counter()-t0
print(f"Jacobian full 256-bit scalar mult x{TR}: {t_full:.2f}s")
print(f"Jacobian interleaved GLV x{TR}: {t_glv:.2f}s")
print(f"speedup full/Glv: {t_full/t_glv:.2f}  (affine baseline was 1.41x in s26b)")