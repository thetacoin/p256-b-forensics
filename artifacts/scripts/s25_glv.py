# s25: secp256k1 simplification surface — GLV endomorphism acting on the N-point; Aut-order contrast with P-256
from sympy.ntheory.residue_ntheory import sqrt_mod
from ecdsa.curves import SECP256k1, NIST256p
import random

p2 = 2**256 - 2**32 - 977
n2 = int(SECP256k1.order)
N = 41058363725152142129326129780047268409114441015993725554835256314039467401291

# point (N, y') on secp256k1 (recompute y')
rhs = (pow(N, 3, p2) + 7) % p2
y = pow(rhs, (p2 + 1)//4, p2)
assert y*y % p2 == rhs
Q = (N, y)
print("Q = (N, y) on secp256k1: verified above (s18) — reasserted here")

# lambda: cube root of unity mod n2, via sqrt(-3)
s_n = sqrt_mod(-3 % n2, n2)
print("-3 is a square mod n2?", s_n is not None)
inv2 = pow(2, n2 - 2, n2)
lams = [((s_n - 1) * inv2) % n2, ((-s_n - 1) * inv2) % n2]
for lam in lams:
    print("candidate lambda:", lam, " lambda^3 == 1?", pow(lam, 3, n2) == 1, " lambda != 1?", lam != 1)
lam = next(l for l in lams if pow(l, 3, n2) == 1 and l != 1)

# beta: cube root of unity mod p2
s_p = sqrt_mod(-3 % p2, p2)
inv2p = pow(2, p2 - 2, p2)
betas = [((s_p - 1) * inv2p) % p2, ((-s_p - 1) * inv2p) % p2]
beta = next(b for b in betas if pow(b, 3, p2) == 1 and b != 1)
print("beta chosen: beta^3 == 1 mod p2?", pow(beta, 3, p2) == 1, "beta != 1?", beta != 1)

# group law mod p2
def inv(x): return pow(x, p2 - 2, p2)
def add(P, Qq):
    if P is None: return Qq
    if Qq is None: return P
    if P[0] == Qq[0] and (P[1] + Qq[1]) % p2 == 0: return None
    if P == Qq: l = 3*P[0]*P[0] % p2 * inv(2*P[1]) % p2
    else: l = (Qq[1]-P[1]) % p2 * inv((Qq[0]-P[0]) % p2) % p2
    x = (l*l - P[0] - Qq[0]) % p2
    return (x, (l*(P[0]-x) - P[1]) % p2)
def mul(k, P):
    R = None
    while k:
        if k & 1: R = add(R, P)
        P = add(P, P); k >>= 1
    return R

phiQ = ((beta * Q[0]) % p2, Q[1])
print("phi(Q) = (beta*x, y) on curve?", (phiQ[1]*phiQ[1] - pow(phiQ[0],3,p2) - 7) % p2 == 0)
print("phi(Q) == lambda * Q ?", phiQ == mul(lam, Q))

# composition identity: d*Q == d1*Q + d2*phi(Q)  with d = d1 + lam*d2 mod n2  (128-bit halves -> full scalar)
random.seed(3)
for t in range(3):
    d1 = random.randrange(1, 1 << 128)
    d2 = random.randrange(1, 1 << 128)
    d = (d1 + lam * d2) % n2
    lhs = mul(d, Q)
    rhs2 = add(mul(d1, Q), mul(d2, phiQ))
    print(f"trial {t}: (d1+lam*d2)*Q == d1*Q + d2*phi(Q) ? {lhs == rhs2}")

# automorphism-order contrast (computed earlier): secp256k1 j=0, p2 = 1 mod 3 -> Aut order 6; P-256 j not 0/1728 -> Aut order 2
c1 = NIST256p.curve
p1 = int(c1.p()); a1 = int(c1.a()); b1 = int(c1.b())
disc = (4*pow(a1,3,p1) + 27*pow(b1,2,p1)) % p1
j1 = (1728 * 4 * pow(a1,3,p1) * pow(disc, p1-2, p1)) % p1
print("P-256: j == 0?", j1 == 0, "| j == 1728?", j1 == 1728 % p1, "-> automorphism group order 2 (no GLV-style endomorphism)")
print("secp256k1: j = 0, p2 mod 3 =", p2 % 3, "-> automorphism group order 6 (GLV endomorphism exists)")